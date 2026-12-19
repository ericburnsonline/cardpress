# CardPress Printer Calibration Guide

## Purpose

Printer calibration helps ensure that CardPress produces
accurately sized physical flashcards with properly aligned
questions and answers.

Different printers, paper types, printer drivers, and PDF
viewers may produce different results even when printing
the same document.

Calibration helps determine:

- Minimum printable margins.
- Physical printing accuracy.
- Front and back alignment.
- Duplex orientation.
- Crop mark visibility.
- Compatible card layouts.
- Required alignment corrections.

Calibration is particularly important when using the
five-card layout because of its narrow margins.

## Downloadable Calibration Documents

Calibration PDFs are available without installing CardPress.

| Paper size | Calibration document | Sample cards |
|---|---|---|
| US Letter | [Calibration PDF](../examples/printer-calibration-letter.pdf) | [Sample PDF](../examples/sample-cards.pdf) |
| A4 | [Calibration PDF](../examples/printer-calibration-a4.pdf) | [Sample PDF](../examples/sample-cards-a4.pdf) |

Always download the document matching your physical paper.

Each calibration document contains two pages intended
to be printed on opposite sides of the same sheet.

The documents include:

- Printable margin reference rectangles.
- Five-inch measurement reference bar.
- Three-inch measurement reference bar.
- Four labeled alignment targets.
- Mirrored back-page alignment targets.
- Recommended printer settings.
- Back-page correction parameter references.

The A4 document includes additional metric margin
references appropriate for its narrower page width.

## When to Calibrate

Calibration is recommended when:

- Using CardPress for the first time.
- Using a different printer.
- Changing paper sizes.
- Changing cardstock weights.
- Changing paper trays or feed methods.
- Updating printer drivers.
- Changing operating systems.
- Changing PDF viewers.
- Experiencing unexpected printing results.

A previously successful calibration may not remain valid
after significant changes to the printing environment.

## Required Materials

Recommended materials include:

- Ordinary printer paper.
- The intended cardstock.
- A ruler with millimeter or fractional-inch markings.
- A suitable paper cutter.
- A window, lightbox, or other light source.
- A pen or pencil for recording measurements.

A digital caliper may optionally be used to measure
finished cards.

Begin with ordinary paper to avoid wasting cardstock.

## Step 1 - Configure the Printer

Open the appropriate calibration PDF.

Use the following printer settings:

| Setting | Recommended value |
|---|---|
| Paper size | Match the calibration document |
| Orientation | Portrait |
| Scaling | Actual size / 100% |
| Pages per sheet | One |
| Double-sided printing | Enabled |
| Duplex orientation | Flip on long edge |
| Paper type | Match the physical paper |
| Print quality | Normal or high |

Disable:

- Fit to page.
- Shrink oversized pages.
- Scale to printable area.
- Automatic enlargement.
- Borderless enlargement.
- Booklet printing.
- Multiple pages per sheet.

Printer drivers and PDF viewers may use different names
for these settings.

Print both calibration pages on a single physical sheet.

If automatic duplex printing is unavailable, use the
printer's supported manual duplex procedure.

See [PRINTING.md](PRINTING.md) for additional information.

## Step 2 - Identify Printable Margins

Most printers cannot print completely to every paper edge.

The calibration document contains nested rectangles
positioned at known distances from the physical edges
of the paper.

Identify the smallest fully visible margin reference
on each edge.

Measure each edge independently.

Do not assume the printer has identical margins on all
four sides.

### US Letter Margin References

The US Letter calibration document includes the following
reference distances:

| Inches | Millimeters |
|---|---|
| 0.125 | 3.175 |
| 0.250 | 6.350 |
| 0.375 | 9.525 |
| 0.500 | 12.700 |
| 0.625 | 15.875 |

These reference rectangles provide measurements in
one-eighth-inch increments.

### A4 Margin References

The A4 calibration document includes:

| Millimeters | Approximate inches |
|---|---|
| 2.000 | 0.079 |
| 3.400 | 0.134 |
| 5.000 | 0.197 |
| 6.350 | 0.250 |
| 9.525 | 0.375 |
| 12.700 | 0.500 |
| 15.875 | 0.625 |

Different line styles identify the margin references.

Use the printed legend to identify each rectangle.

The 3.4 mm reference is particularly important when
evaluating the five-card A4 layout.

### Recording Printable Margins

Record measurements using a table similar to the following:

| Edge | Front | Back |
|---|---|---|
| Left | | |
| Right | | |
| Top | | |
| Bottom | | |

The recorded measurements represent observed usable
margin references rather than exact mechanical limits
of the printer.

For example, if the 3.175 mm reference is clipped but
the 6.35 mm reference prints completely, the printable
boundary is somewhere between those distances, assuming
the page is printed without significant displacement.

For conservative layout selection, record 6.35 mm as
the verified usable inset.

If none of the reference lines print completely on
a particular edge, record that condition separately.

Allow additional clearance when printer registration
varies between sheets.

## Step 3 - Verify Physical Scaling

The calibration documents include two measurement bars.

| Reference | Expected length |
|---|---|
| Five-inch bar | 5 inches / 127 mm |
| Three-inch bar | 3 inches / 76.2 mm |

Measure between the endpoints of each reference bar.

Both reference bars are horizontal in the current
calibration documents.

They therefore verify horizontal scaling but do not
independently establish vertical scaling accuracy.

Vertical scaling should be verified using the sample
flashcard sheet and its physical cutting dimensions.

### Calculating Scaling Accuracy

Use the following calculation:

    Scaling percentage = measured length / expected length x 100

Example:

    Expected length: 127 mm
    Measured length: 125 mm

    125 / 127 x 100 = 98.43%

This indicates that the printed document is approximately
1.57 percent smaller than intended.

### Correcting Scaling Problems

If measurements are incorrect:

1. Verify the physical paper size.
2. Verify that the PDF matches the paper size.
3. Select actual-size printing.
4. Disable fit-to-page settings.
5. Disable automatic enlargement.
6. Review printer driver settings.
7. Try a different PDF viewer if necessary.
8. Repeat the calibration test.

Do not compensate for clipped crop marks by reducing
the overall print scale.

The intended flashcard dimensions must remain exactly
3x5 inches in the generated PDF.

## Step 4 - Verify Duplex Orientation

The calibration documents contain four alignment
targets labeled A, B, C, and D.

The targets are positioned asymmetrically so that
incorrect duplex orientation can be detected.

The back-page targets are horizontally mirrored for
portrait long-edge duplex printing.

Hold the printed sheet against a light source.

Verify that:

- Front target A corresponds to back target A.
- Front target B corresponds to back target B.
- Front target C corresponds to back target C.
- Front target D corresponds to back target D.

If the letters do not correspond, review the duplex
settings before attempting alignment corrections.

Common causes include:

- Short-edge flipping.
- Incorrect manual paper reinsertion.
- Incorrect page ordering.
- Automatic page rotation.

Alignment corrections cannot resolve an incorrect
duplex orientation.

## Step 5 - Measure Front and Back Alignment

Even when duplex orientation is correct, the front
and back images may be slightly displaced.

Hold the sheet against a light source with the
printed back side facing you.

Compare the center of each back-page crosshair with
the corresponding front-page crosshair visible
through the paper.

Use the following coordinate convention:

- Positive X: right.
- Negative X: left.
- Positive Y: up.
- Negative Y: down.

All directions are measured while viewing the printed
back side in its normal reading orientation.

Record the displacement of the back target relative
to the corresponding front target.

Example measurement table:

| Target | Horizontal displacement | Vertical displacement |
|---|---|---|
| A | | |
| B | | |
| C | | |
| D | | |

Use consistent measurement units.

Millimeters are recommended for small displacements,
even when printing on US Letter paper.

### Consistent Displacement

If all four targets show approximately the same
horizontal and vertical displacement, a translation
correction may improve alignment.

Example:

| Target | Horizontal | Vertical |
|---|---|---|
| A | +1.5 mm | -0.8 mm |
| B | +1.6 mm | -0.9 mm |
| C | +1.5 mm | -0.7 mm |
| D | +1.4 mm | -0.8 mm |

Average displacement:

    Horizontal: +1.5 mm
    Vertical:   -0.8 mm

The back content is approximately 1.5 mm too far
right and 0.8 mm too far down.

The required correction is in the opposite direction.

    Horizontal correction: -1.5 mm
    Vertical correction:   +0.8 mm

### Inconsistent Displacement

If the alignment targets show substantially different
displacements, possible causes include:

- Paper skew.
- Paper rotation.
- Uneven scaling.
- Inconsistent paper feeding.
- Duplex mechanism tolerances.
- Paper movement during printing.

A single horizontal and vertical correction cannot
fully compensate for these conditions.

Try another supported paper feed method or media
type and repeat the test.

## Step 6 - Apply Duplex Corrections

The initial CardPress Python prototype supports
horizontal and vertical back-page corrections.

The command-line parameters are:

    --back-x INCHES
    --back-y INCHES

Positive horizontal values move the back content right.

Positive vertical values move the back content up.

Negative values move the content in the opposite
direction.

Directions are relative to the printed back page.

Corrections are applied to the back-page card content
without intentionally changing its dimensions.

### Converting Millimeters to Inches

The prototype accepts corrections in inches.

Use the following conversion:

    Inches = millimeters / 25.4

Common correction distances:

| Millimeters | Inches |
|---|---|
| 0.25 | 0.00984 |
| 0.50 | 0.01969 |
| 0.75 | 0.02953 |
| 1.00 | 0.03937 |
| 1.50 | 0.05906 |
| 2.00 | 0.07874 |
| 3.00 | 0.11811 |

### Example Correction

Using the previous measurement example:

    Horizontal correction: -1.5 mm
    Vertical correction:   +0.8 mm

Converted to inches:

    Horizontal correction: -0.0591
    Vertical correction:   +0.0315

Example command:

```sh
python cardpress.py examples/sample.md --categories categories.example.yaml --back-x -0.0591 --back-y 0.0315 -o output/calibrated-sample.pdf
```

This command requires the Python prototype and its
dependencies to be installed.

The initial prototype generates US Letter PDFs.

Native A4 generation and metric correction input
are planned enhancements.

### Correction Limitations

The back-page correction parameters do not:

- Change the physical paper size.
- Change card dimensions.
- Correct scaling errors.
- Correct paper rotation.
- Correct inconsistent sheet feeding.
- Correct an incorrect duplex flip direction.
- Modify the standalone calibration PDF.

In the initial prototype, corrections affect generated
flashcard content rather than the calibration targets.

Verify the correction by printing a newly generated
sample card sheet.

Large corrections may cause content to approach or
cross physical card boundaries or printable margins.

Always inspect the corrected output before printing
a large collection.

## Step 7 - Determine Compatible Card Layouts

CardPress initially provides four-card and five-card
layouts for standard 3x5-inch cards.

### Five-Card Layout

The five-card layout occupies eight inches of
horizontal page space.

| Paper | Page width | Centered side margins |
|---|---|---|
| US Letter | 215.9 mm | 6.35 mm |
| A4 | 210 mm | 3.4 mm |

The narrower A4 margins make printer compatibility
particularly important.

These measurements describe the geometric card
boundaries, not necessarily the outermost crop marks.

Some crop marks extend beyond the card boundaries
and may require additional printable clearance.

### Four-Card Layout

The four-card layout uses four rotated cards
arranged in a two-by-two grid.

The combined card area measures:

    Width: 6 inches / 152.4 mm
    Height: 10 inches / 254 mm

Approximate centered layout margins:

| Paper | Side margins | Top and bottom margins |
|---|---|---|
| US Letter | 31.75 mm | 12.7 mm |
| A4 | 28.8 mm | 21.5 mm |

The four-card layout provides substantially greater
horizontal clearance.

However, it does not guarantee that every crop mark
will be visible on every printer.

### Layout Selection Guidelines

Consider using the five-card layout when:

- Both sides have sufficient printable margins.
- Required crop marks are visible.
- Duplex registration is consistent.
- Card content remains readable and correctly aligned.

Consider using the four-card layout when:

- Horizontal printable margins are restrictive.
- Outer crop marks are clipped.
- Simpler cutting is preferred.
- Printer compatibility is uncertain.

If only the outer crop marks are clipped, the
five-card layout may still be usable with accurate
paper cutter measurements.

Do not reduce the PDF scale to accommodate printer
margins.

## Step 8 - Print and Measure Sample Cards

After evaluating the calibration document, print
the sample flashcard PDF.

Use a newly generated sample if duplex corrections
are required.

Verify:

- Questions correspond to their answers.
- Questions and answers have the intended orientation.
- Landscape and rotated cards are correctly positioned.
- Text remains inside physical card boundaries.
- Crop marks are visible or cutting positions are known.
- Category indicators are readable.

Cut at least one card from each orientation.

Measure the finished cards:

| Dimension | Expected measurement |
|---|---|
| Long edge | 5 inches / 127 mm |
| Short edge | 3 inches / 76.2 mm |

Checking both orientations helps identify horizontal
and vertical scaling problems.

Where practical, distinguish printing inaccuracies
from cutting inaccuracies by measuring the printed
card boundaries before cutting.

## Step 9 - Repeat with Cardstock

Successful printing on ordinary paper does not
guarantee identical results on cardstock.

Cardstock may behave differently because of:

- Increased thickness.
- Increased stiffness.
- Paper feed resistance.
- Different tray requirements.
- Different duplex registration.
- Different printer media settings.

Repeat the calibration and sample printing process
using the intended cardstock.

Consult the printer manufacturer's supported media
specifications.

Some printers support heavier cardstock through
manual feeding but not through automatic duplexing.

## Step 10 - Record Printer Configuration

Record successful settings for future use.

The following template may be copied for each
printer, paper size, and media combination.

### Printer Calibration Record

    Profile name:
    Calibration date:

    Printer manufacturer:
    Printer model:
    Printer driver:
    Operating system:
    PDF viewer:

    Paper size:
    Paper manufacturer:
    Paper type:
    Paper weight (gsm):
    Paper tray or feed method:

    Duplex method:
    Duplex orientation:
    Scaling setting:

    Front printable margins:
      Left:
      Right:
      Top:
      Bottom:

    Back printable margins:
      Left:
      Right:
      Top:
      Bottom:

    Measured five-inch reference:
    Measured three-inch reference:

    Average horizontal displacement:
    Average vertical displacement:

    Horizontal correction:
    Vertical correction:
    Correction units:

    Four-card layout tested:
    Five-card layout tested:
    Preferred layout:
    Preferred crop mark style:

    Measured finished card dimensions:
    Duplex alignment verified:
    Cardstock feed verified:

    Additional observations:

Separate records may be appropriate for different:

- Printers.
- Paper sizes.
- Cardstock weights.
- Paper feed methods.
- Printer drivers.
- Operating systems.
- PDF viewers.

Printer calibration settings should remain independent
of educational card collections.

## Regenerating the Calibration PDF

The initial Python prototype can generate a US Letter
calibration document using:

```sh
python cardpress.py --calibrate -o output/calibration.pdf
```

This operation does not require a flashcard collection.

The standalone A4 calibration document is available
in the examples directory.

Application-generated A4 calibration documents are
planned for future releases.

## Troubleshooting

| Symptom | Recommended investigation |
|---|---|
| Outer margin lines missing | Printable area or page displacement |
| Reference bars too short | Automatic scaling |
| Reference bars too long | Enlargement or borderless scaling |
| Alignment letters do not match | Duplex orientation |
| All targets similarly displaced | Back-page translation correction |
| Target displacement varies | Skew, rotation, or inconsistent feeding |
| Crop marks clipped | Printer margins or layout selection |
| Card dimensions incorrect | Scaling or cutting accuracy |
| Cardstock jams | Media compatibility or feed method |
| Alignment varies between sheets | Printer registration consistency |

Resolve scaling and orientation problems before
applying duplex position corrections.

## Physical Calibration Checklist

- [ ] Correct calibration document selected.
- [ ] Correct physical paper size selected.
- [ ] Actual-size printing enabled.
- [ ] Portrait orientation selected.
- [ ] Long-edge duplex selected.
- [ ] Front printable margins recorded.
- [ ] Back printable margins recorded.
- [ ] Five-inch reference measured.
- [ ] Three-inch reference measured.
- [ ] Alignment targets A-D compared.
- [ ] Duplex orientation verified.
- [ ] Horizontal displacement measured.
- [ ] Vertical displacement measured.
- [ ] Corrections calculated if necessary.
- [ ] Corrected sample generated if necessary.
- [ ] Sample cards printed.
- [ ] Landscape and rotated cards inspected.
- [ ] Finished card dimensions verified.
- [ ] Intended cardstock tested.
- [ ] Preferred layout selected.
- [ ] Successful printer settings recorded.

## Future Printer Profile Management

Future CardPress releases are intended to simplify
printer calibration through interactive menus and
persistent printer profiles.

Potential capabilities include:

- Guided calibration workflow.
- Saved printer profiles.
- Multiple profiles for a single printer.
- Metric and imperial measurement input.
- Automatic correction calculations.
- Layout compatibility checks.
- Crop mark visibility warnings.
- Paper-specific calibration settings.
- Horizontal and vertical scaling references.
- Calibration history.
- Printer profile import and export.
- Optional corrected calibration test documents.

The application should use measured printer capabilities
to recommend suitable card layouts.

Users should retain the ability to override recommended
settings when appropriate.

## Contributing Printer Compatibility Results

Physical printer testing is valuable to the CardPress
project.

Users are encouraged to report successful and unsuccessful
printing configurations through GitHub Issues.

Useful information includes:

- Printer manufacturer and model.
- Operating system and PDF viewer.
- Paper size and media weight.
- Measured printable margins.
- Duplex displacement.
- Successful correction values.
- Compatible card layouts.
- Observed limitations.

Do not include private flashcard content, printer network
addresses, serial numbers, or other sensitive information.

Printer compatibility reports represent observations
for specific configurations rather than guarantees
for every printer of the same model.

## Related Documentation

- [Project overview](../README.md)
- [Printing guide](PRINTING.md)
- [Architecture and design](DESIGN.md)
- [Markdown content format](MARKDOWN_FORMAT.md)
- [Development roadmap](../ROADMAP.md)
- [Contribution guidelines](../CONTRIBUTING.md)
