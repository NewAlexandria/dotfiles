# poppler

Group: Documents and images
Command: `pdftotext`

## Job

Extract text or metadata from a PDF.

## When to use

- Reach for pdftotext when a PDF must become text.
- Use tesseract when the PDF is a scan with no text layer.

## Features that matter

- `pdftotext -layout` keeps columns.
- `pdfinfo` reads page count and metadata.

## Related tools

Read in this order: `poppler`, then `tesseract`, then `pdf-diff`.

## Live help

`pdftotext --help`
