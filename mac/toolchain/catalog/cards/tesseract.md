# tesseract

Group: Documents and images
Command: `tesseract`

## Job

OCR an image or scanned page.

## When to use

- Reach for it when text must be read from an image.
- Use pdftotext first when the PDF already has a text layer.

## Features that matter

- `tesseract image.png stdout` prints the text.
- `-l` selects the language.

## Related tools

Read in this order: `tesseract`, then `poppler`, then `imagemagick`.

## Live help

`tesseract --help`
