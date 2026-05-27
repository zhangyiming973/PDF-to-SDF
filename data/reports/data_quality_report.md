# Data Quality Report

- Dataset version: `sdf_meridian_v0.1`
- Total PDFs processed: `150`
- Passed: `150`
- Failed: `0`

## Failure Reason Counts

- None

## Top Failed Samples

- None

## Random Review Set

- `sample_012`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_012.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_012.png)
- `sample_001`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_001.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_001.png)
- `sample_094`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_094.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_094.png)
- `sample_135`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_135.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_135.png)
- `sample_003`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_003.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_003.png)
- `sample_013`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_013.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_013.png)
- `sample_006`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_006.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_006.png)
- `sample_025`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_025.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_025.png)
- `sample_018`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_018.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_018.png)
- `sample_041`: [pdf overlay](D:/sdfdata/data/reports/figures/pdf_contour_overlay/sample_041.png), [r-z contour](D:/sdfdata/data/reports/figures/rz_contour/sample_041.png)

## Notes

- PDF contours are extracted from decompressed vector path commands.
- `r` is fitted from contour PDF y-bounds to `r_bore_mm`/`r_outer_mm`.
- `z` uses the same scale and is centered on the contour PDF x-bounds.
- SDF convention is inside negative, outside positive.
- Physics labels are low-fidelity smoke-test proxies, not validated stress analysis.
