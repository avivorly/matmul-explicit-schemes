# Corrections: 38 rows posted in catalogue issues 33 to 52

In issues 33 to 52 of the matrix multiplication catalogue's issue tracker, we posted counts for many matrix multiplication formats. After posting, on 2026-12-11, we found that for the 38 formats listed in `corrections.tsv` a lower count follows from public schemes by a plain derivation.

Each posted scheme was correct and stays correct. Its count, however, is not below every public count. It should not be read as an improvement over the public schemes.

## What a plain derivation is

The format a x b x c is cut into blocks along each side, following the layout of a base scheme. Each block is filled with a public scheme for its own format. No product is removed or merged, so the count is the sum of the cell counts.

In three rows, a public scheme for a larger cell is cut down to its part. A few of its products then have a zero factor and are left out. The `count_sum` column says so where it happens.

The lower counts are therefore not new results of ours. The credit belongs to the authors of the public files named in the `base` and `cells` columns:
- the matrix multiplication catalogue at commit 703a136, with each file's own author tag;
- in one row (13x17x19), Perminov's FastMatrixMultiplication repository at commit 17eeaf7 (MIT licence).

Catalogue files tagged `derived` were derived by the catalogue itself.

## Columns of corrections.tsv

| column | meaning |
|---|---|
| issue | the catalogue issue in which the row was posted |
| format | the format a x b x c |
| posted_count, posted_fields | the count we posted and the fields it holds over |
| lower_count, lower_fields | the count of the plain derivation and the fields it holds over |
| lower_count_not_over | fields of the posted count over which the derivation does not hold; over those fields this derivation does not lower the posted count (10 rows) |
| current_row_here | the row of this repository's releases 12 to 19 for the format, if there is one |
| base, allocation, cells, count_sum | how the derivation is built: base scheme and its layout, block sizes along each side, cell schemes with their counts and numbers, and the sum |
| catalogue_commits | the catalogue commit of the files used |
| certificate, sha256 | the explicit scheme in `certificates/` and its sha256 |

Fields: F2 and F3 are the fields with 2 and 3 elements, Z the integers, Q the rationals, R the reals and C the complex numbers. A scheme with rational coefficients holds over a field when its denominators can be inverted there.

In 37 of the 38 formats, a row in releases 12 to 19 of this repository is below the lower count. The one exception is 13x16x29: posted at 3560 in issue 36, lower count 3552, and no later row here.

## Certificates and checks

Each certificate is a JSON file `{"shape": [a, b, c], "rank": m, "terms": [[d, U, V, W], ...]}`. U, V and W are lists of [index, integer] pairs:
- U indexes A (a x b) row-major;
- V indexes B (b x c) row-major;
- W indexes C = A B (a x c) row-major.

Each term adds (U A)(V B) W / d to C.

`check_certificate.py` checks every Brent equation exactly, in integer arithmetic, using the Python standard library only:

    python3 check_certificate.py certificates/*.json

On 2026-12-13 three independent exact checks were run on every certificate in this folder: two separate exact tensor checkers, and `check_certificate.py`. Their results are in `CHECKS.tsv`.

`SHA256SUMS` covers every other file of this folder.
