"""CardPress: turn structured Markdown flashcards into duplex Letter PDFs."""
import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys
from collections import defaultdict
from xml.sax.saxutils import escape

import yaml
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, Color
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

W, H = 612, 792
CW, CH = 360, 216

@dataclass
class Card:
    id: str
    category: str
    subcategory: str
    revision: str
    question: str
    alternatives: list[str]
    answer: list[str]
    @property
    def prefix(self):
        return self.id.rsplit('-', 1)[0]

@dataclass(frozen=True)
class Slot:
    x: float
    y: float
    w: float
    h: float
    angle: int = 0
    def back(self):
        return Slot(W-self.x-self.w, self.y, self.w, self.h, -self.angle)


def load_categories(path):
    if not path.is_file():
        raise ValueError(f'Category configuration not found: {path}\nCopy categories.example.yaml to categories.yaml, customize it, then retry (or specify --categories PATH).')
    data = yaml.safe_load(path.read_text(encoding='utf-8-sig'))
    cats = data.get('categories') if isinstance(data, dict) else None
    if not isinstance(cats, dict) or not cats:
        raise ValueError('Configuration must contain a nonempty categories mapping.')
    for key, val in cats.items():
        if not re.fullmatch(r'[A-Z][A-Z0-9]*', str(key)) or not isinstance(val, dict) or not isinstance(val.get('name'), str) or not val['name'].strip() or not re.fullmatch(r'#[0-9a-fA-F]{6}', str(val.get('color', ''))):
            raise ValueError(f'Invalid category {key}: use an uppercase prefix, name and #RRGGBB color.')
    return cats


def parse_deck(path, cats):
    text = path.read_text(encoding='utf-8-sig')
    headings = list(re.finditer(r'^# ([A-Z][A-Z0-9]*-\d+)\s*$', text, re.M))
    if not headings or text[:headings[0].start()].strip():
        raise ValueError(f'{path}: expected a # PREFIX-001 heading at the start.')
    result = []
    seen = set()
    for i, m in enumerate(headings):
        ident = m[1]
        if ident in seen: raise ValueError(f'Duplicate card ID: {ident}')
        seen.add(ident)
        body = text[m.end():headings[i+1].start() if i+1 < len(headings) else len(text)]
        body = re.sub(r'(?m)^\s*---\s*$', '', body).strip()
        parts = re.split(r'(?m)^## (Question|Alternatives|Answer)\s*$', body)
        if len(parts) < 5: raise ValueError(f'{ident}: Question and Answer sections required.')
        meta = {}
        for line in parts[0].splitlines():
            if not line.strip(): continue
            match = re.fullmatch(r'(Category|Subcategory|Revision):\s*(.+)', line.strip())
            if not match or match[1] in meta: raise ValueError(f'{ident}: invalid or duplicate metadata: {line}')
            meta[match[1]] = match[2].strip()
        sections = {}
        for key, value in zip(parts[1::2],parts[2::2]):
            if key in sections: raise ValueError(f'{ident}: duplicate section {key}')
            sections[key] = value.strip()
        def bullets(key):
            lines = [s.strip() for s in sections.get(key,'').splitlines() if s.strip()]
            if any(not re.fullmatch(r'[-*] .+', s) for s in lines): raise ValueError(f'{ident}: {key} requires one bullet per line.')
            return [s[2:].strip() for s in lines]
        prefix=ident.rsplit('-',1)[0]
        if prefix not in cats: raise ValueError(f'{ident}: unknown category prefix {prefix}')
        if meta.get('Category',cats[prefix]['name']) != cats[prefix]['name']: raise ValueError(f'{ident}: category name does not match configuration.')
        question = sections.get('Question','')
        answer = bullets('Answer')
        if not question or not answer: raise ValueError(f'{ident}: empty Question or Answer.')
        if any(line.startswith('#') for line in question.splitlines()): raise ValueError(f'{ident}: unexpected heading in Question.')
        result.append(Card(ident,cats[prefix]['name'],meta.get('Subcategory',''),meta.get('Revision','1'),question,bullets('Alternatives'),answer))
    return result


def slots(layout):
    if layout == 5:
        return [Slot(18, 504-i*216,360,216) for i in range(3)] + [Slot(378,396-i*360+0,216,360,90) for i in range(2)]
    return [Slot(90+216*(i%2),396-360*(i//2),216,360,90) for i in range(4)]


def batches(cards, cats, layout, group):
    if group:
        groups = defaultdict(list)
        for card in cards: groups[card.prefix].append(card)
        for prefix in cats:
            vals = sorted(groups[prefix], key=lambda c: (c.subcategory.casefold(),int(c.id.rsplit('-',1)[1])))
            for i in range(0,len(vals),layout): yield vals[i:i+layout]
    else:
        for i in range(0,len(cards),layout): yield cards[i:i+layout]


def para(text, size, leading, color=black, bold=False, align=0):
    # Markdown subset: plain text and **bold** / *italic* inline spans.
    t = escape(text)
    t = re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',t)
    return Paragraph(t, ParagraphStyle('card',fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,leading=leading,textColor=color,alignment=align,splitLongWords=1))


def card_content(c, card, cat, side, indicator):
    # Logical landscape coordinates; all sizes in PDF points.
    ink = HexColor('#222222'); muted=HexColor('#505050'); accent=HexColor(cat['color']) if indicator=='color' else HexColor('#777777')
    x=16; right=344; top=200
    if indicator!='none':
        c.setFillColor(accent); c.circle(x+4,top-4,4,fill=1,stroke=0)
        label_x=x+13
    else: label_x=x
    c.setFillColor(ink); c.setFont('Helvetica-Bold',9); c.drawString(label_x,top-7,card.id)
    header=card.category if side=='front' else (card.subcategory or card.category)
    p=para(header,9,10,muted,align=2); _,ph=p.wrap(235,40)
    if ph>20: raise ValueError(f'{card.id}: header too long')
    p.drawOn(c,right-235,top-ph)
    rule=top-max(10,ph)-6
    c.setStrokeColor(HexColor('#b3b3b3')); c.setLineWidth(.45); c.line(x,rule,right,rule)
    if side=='front':
        alts=[para(a,9.5,12,muted,align=1) for a in card.alternatives]
        ah=sum(p.wrap(328,500)[1]+2 for p in alts)
        bottom=18; alt_top=bottom+ah
        q_bottom=alt_top+(10 if alts else 0)
        q_top=rule-10
        for size in (22,20,18):
            q=para(card.question,size,size*1.17,ink,True,1); _,qh=q.wrap(328,500)
            if qh<=q_top-q_bottom: break
        else: raise ValueError(f'{card.id}: question/alternatives overflow; shorten content.')
        q.drawOn(c,x,(q_bottom+q_top-qh)/2)
        y=alt_top
        for p in alts:
            _,h=p.wrap(328,500); y-=h; p.drawOn(c,x,y); y-=2
    else:
        bottom=25; available=rule-8-bottom
        # Keep at least 10.5 pt type; fail rather than making unreadable cards.
        for size in (12,11,10.5):
            leading=size*1.15; gap=1.7 if size>=11 else 1.2
            ps=[para(a,size,leading,ink) for a in card.answer]
            heights=[p.wrap(316,500)[1] for p in ps]
            if sum(heights)+gap*(len(ps)-1)<=available: break
        else: raise ValueError(f'{card.id}: answer overflow; shorten or split the card.')
        y=rule-8
        for p,h in zip(ps,heights):
            c.setFillColor(ink); c.circle(x+3,y-size*.62,1.5,fill=1,stroke=0)
            y-=h; p.drawOn(c,x+12,y); y-=gap
        c.setFillColor(muted); c.setFont('Helvetica',7.5); c.drawRightString(right,12,f'Rev. {card.revision}')


def draw_card(c, slot, card, cat, side, indicator, dx=0,dy=0):
    c.saveState()
    c.translate(slot.x+slot.w/2+dx,slot.y+slot.h/2+dy)
    c.rotate(slot.angle); c.translate(-CW/2,-CH/2)
    card_content(c,card,cat,side,indicator)
    c.restoreState()


def crop_marks(c, used, mode):
    # Shared edges have no gutter. Ticks are placed ON cut lines rather than through card text.
    c.setStrokeColor(HexColor('#777777')); c.setLineWidth(.35)
    for s in used:
        x,y,w,h=s.x,s.y,s.w,s.h
        if mode=='lines':
            c.rect(x,y,w,h,stroke=1,fill=0)
        elif mode=='ticks':
            for a in (x,x+w):
                for b in (y,y+h):
                    c.line(a-4,b,a+7,b); c.line(a,b-4,a,b+7)
    # Extra guide ticks in top/bottom waste for vertical strip cuts.
    if mode!='none':
        for x in sorted({s.x for s in used}|{s.x+s.w for s in used}):
            c.line(x,22,x,32); c.line(x,H-32,x,H-22)


def make_pdf(out, cards, cats, args):
    from io import BytesIO
    buf=BytesIO(); c=canvas.Canvas(buf,pagesize=(W,H)); c.setTitle('CardPress flashcards')
    count=0
    for batch in batches(cards,cats,args.layout,args.group_by_category):
        front=slots(args.layout)[:len(batch)]
        crop_marks(c,front,args.crop_marks)
        for s,card in zip(front,batch): draw_card(c,s,card,cats[card.prefix],'front',args.indicator)
        c.showPage()
        for s,card in zip(front,batch): draw_card(c,s.back(),card,cats[card.prefix],'back',args.indicator,args.back_x*72,args.back_y*72)
        c.showPage(); count+=1
    c.save()
    out.parent.mkdir(parents=True,exist_ok=True); out.write_bytes(buf.getvalue())
    return count


def calibrate(out):
    out.parent.mkdir(parents=True,exist_ok=True); c=canvas.Canvas(str(out),pagesize=(W,H)); c.setTitle('CardPress printer calibration')
    targets=[(70,695,'A'),(530,650,'B'),(110,120,'C'),(500,165,'D')]
    for back in (False,True):
        c.setFont('Helvetica-Bold',20); c.drawCentredString(W/2,570,'CardPress printer calibration')
        c.setFont('Helvetica-Bold',13); c.drawCentredString(W/2,545,'BACK - mirrored targets' if back else 'FRONT - measure this side')
        for i,txt in enumerate(['US Letter | Actual size / 100% | Portrait','Duplex: flip on long edge; use plain paper first.','Check which margin rectangles print completely.','Measure both bars; check A-D against light after duplexing.','Then print the sample cards and verify each cut card.']):
            c.setFont('Helvetica',11); c.drawCentredString(W/2,520-i*17,txt)
        for n,dist in enumerate((9,18,27,36,45)):
            c.setStrokeColor(Color(.35,.35,.35)); c.setLineWidth(.5); c.setDash(n+1,2); c.rect(dist,dist,W-2*dist,H-2*dist,fill=0,stroke=1); c.setDash()
            c.setFont('Helvetica',7); c.drawCentredString(W/2,H-dist+1,f'{dist/72:.3f} in inset')
            c.drawCentredString(W/2,dist+1,f'{dist/72:.3f} in inset')
        c.setStrokeColor(black); c.setLineWidth(.8)
        for x,y,label in targets:
            if back: x=W-x
            c.line(x-15,y,x+15,y); c.line(x,y-15,x,y+15); c.circle(x,y,9,stroke=1,fill=0)
            c.setFont('Helvetica-Bold',9); c.drawString(x+17,y+10,label)
        x=126;y=340
        c.line(x,y,x+360,y); c.line(x,y-6,x,y+6); c.line(x+360,y-6,x+360,y+6)
        c.setFont('Helvetica',10); c.drawCentredString(W/2,y+10,'5 inch reference (127 mm)')
        x=198;y=300
        c.line(x,y,x+216,y); c.line(x,y-6,x,y+6); c.line(x+216,y-6,x+216,y+6); c.drawCentredString(W/2,y+10,'3 inch reference (76.2 mm)')
        c.setFont('Helvetica',9); c.drawCentredString(W/2,240,'Back offset controls: --back-x INCHES --back-y INCHES')
        c.showPage()
    c.save()


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('deck',type=Path,nargs='?'); p.add_argument('--categories',type=Path,default=Path('categories.yaml'))
    p.add_argument('-o','--output',type=Path,default=Path('cards.pdf')); p.add_argument('--layout',type=int,choices=(4,5),default=5)
    p.add_argument('--group-by-category',action='store_true'); p.add_argument('--category',action='append',help='Category prefix; repeatable')
    p.add_argument('--cards',nargs='+',help='Select card IDs'); p.add_argument('--indicator',choices=('color','mono','none'),default='color')
    p.add_argument('--crop-marks',choices=('ticks','lines','none'),default='ticks'); p.add_argument('--back-x',type=float,default=0); p.add_argument('--back-y',type=float,default=0)
    p.add_argument('--calibrate',action='store_true'); p.add_argument('--validate',action='store_true')
    a=p.parse_args(argv)
    try:
        if a.calibrate: calibrate(a.output); print(f'Calibration PDF: {a.output}'); return 0
        if not a.deck: p.error('supply a Markdown deck or --calibrate')
        cats=load_categories(a.categories); cards=parse_deck(a.deck,cats)
        if a.category:
            unknown=set(a.category)-set(cats)
            if unknown: raise ValueError(f'Unknown categories: {sorted(unknown)}')
            cards=[c for c in cards if c.prefix in a.category]
        if a.cards:
            unknown=set(a.cards)-{c.id for c in cards}
            if unknown: raise ValueError(f'Unknown or filtered card IDs: {sorted(unknown)}')
            cards=[c for c in cards if c.id in a.cards]
        if not cards: raise ValueError('No cards selected.')
        if a.validate:
            from tempfile import TemporaryDirectory
            with TemporaryDirectory() as tmp: make_pdf(Path(tmp)/'validate.pdf',cards,cats,a)
            print(f'Validated {len(cards)} cards. No PDF saved.'); return 0
        count=make_pdf(a.output,cards,cats,a); print(f'{len(cards)} cards, {count} sheets, {count*2} PDF pages: {a.output}'); return 0
    except (ValueError,OSError,yaml.YAMLError) as e: print(f'Error: {e}',file=sys.stderr); return 2

if __name__=='__main__': sys.exit(main())
