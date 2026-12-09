# Dataset Documentation

## Expected dataset
The notebook expects an aligned spreadsheet with columns `English`, `Bato`, and `Caramoran`.

Current filename setting: `Flood_Control_Chavez_Tusi(3)(20261120-114352).xlsx`. Change `DATA_FILE` if the actual workbook has a different filename.

## Cleaning
The notebook checks required columns, applies Unicode NFC normalization, removes HTML tags, decodes HTML entities, replaces tabs and line breaks with spaces, collapses repeated whitespace, removes rows with empty cells, and removes duplicate aligned rows.

## Splitting
Unique normalized English source groups are assigned to train, validation, and test using a 70/15/15 split and random seed 42. Bato and Caramoran share the same source-group assignments.

## Leakage checks
The notebook checks normalized English-source overlap and aligned-pair overlap across splits and verifies matching source assignments for both dialects.

## Limitations and checks still needed
- Record actual row counts and split counts from a successful notebook run; they are not assumed in this document.
- The notebook checklist says an external Central Bikol or Tagalog reference corpus is still needed for external vocabulary-overlap analysis.
- Confirm with the adviser how the project's dialect labels relate to the categories named in the project brief.
- Verify data source, permissions, and attribution before publishing the corpus.
