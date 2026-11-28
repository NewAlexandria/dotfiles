# Homebrew dictionary

Use this file to choose a Homebrew package for a job and to carry the job out.

Match the job to a group heading. The heading names the job and which entries to read, in order. Read each of those entries. The entry is where to learn why the package was added, what to use it for, and how to use the features that matter for the job. Follow the entry.

Add a package only when it is named, and write the entry by hand. A curated package is not installed. Install it when asked to do its job.

## Print-ready small layouts

For a print-ready small booklet, or for a slide set, an index-card set, or a pamphlet. Read `layout-department` to impose the piece onto the sheet. Read `spectrolite` when that imposed file is for risograph and needs one plate per ink.

### layout-department

Curated cask `layout-department`. [Layout Department](https://layoutdepartment.com/).

Added to prepare the print-ready layout. Use it to impose a PDF of pages in order onto the sheet the printer takes, for a small booklet or for a piece in that family: slides, index cards, or a pamphlet.

Start from that PDF. The page size can already be the final print size. Set Sheet Size to the paper that goes into the printer. Assembly type follows the printer you named (desktop printer, copier, or risograph); change it when that guess is wrong. Export the imposed PDF. For a simple booklet, print it double-sided, fold it in half, and bind it.

When more than two pages sit on a side of the sheet, set that count from the final trim size, and resize the content in each page's space. Move the binding from the side to the top, or turn the piece from portrait to landscape, when the piece wants that. Switch the format among Booklet, Perfect Bound, and Magic Zine. Make a separate Cover layout when the cover prints on different paper.

Turn on printer's marks when the sheet will be cut, or when ink layers are registered by hand. Trim marks show the cut to the final trim size, and bleed marks sit with them. Center marks show the middle of the sheet: fold the sheet in half twice to check that the print is centered, and use them to register two or more inks. A plus is the center where four pages meet; two dashes are the center of a 2-up sheet. Page numbers and sheet labels print in the slug, outside the trim, and are cut off later. A sheet label reads "Sheet 1: front" or "Sheet 1: back", which keeps the back on the matching sheet and the lead edge feeding the right way. Skip center marks, page numbers, and sheet labels when the printer duplexes and collates on its own.

For risograph color, keep the marks in the export. On a Mac, the Spectrolite button at the top left, near Export, opens Spectrolite and sends the layout. Exporting the PDF and loading it there does the same handoff. Spectrolite places marks from this app on the matching color layers. Continue in `spectrolite`.

### spectrolite

Curated cask `spectrolite`. [Spectrolite](https://spectrolite.app/).

Added to produce the tri-tone and multitone risograph plates for a layout from `layout-department`. Use it for color separation: one greyscale plate per ink. The risograph makes the stencil for that color from the plate.

On the Inks page, add only the inks the machine or the shop actually has. Make a palette of those inks and put them in print order, the first ink on the paper first. Three inks is the tri-tone. More inks is the multitone.

Load the imposed PDF, from the Spectrolite button in Layout Department or by dropping the file in. Select that palette. Click RISO-ify. Spectrolite matches each color in the art to the inks in the palette and writes one greyscale file per ink. That file is the plate.

On a PDF, PDF mode is the usual path: images are separated apart from text and vectors, so those parts can use different palettes or styles. Turn PDF mode off to rasterize the whole page as one image.

Adjust a plate before export. Opacity lightens it. Halftone turns it into dots, and dithering turns it into small black-and-white patterns; use either to bring down heavy ink coverage when three or four inks overlap. A common aim is total area coverage under about 180–240. The Inspector shows coverage per ink and the total after RISO-ify. Posterize makes flat blocks of color. Trapping helps adjacent blocks of color survive imperfect registration.

When the separation needs a closer match, export the greyscale plates or a PSD and edit levels or curves. Printer's marks that came from Layout Department are placed on the appropriate color layer.
