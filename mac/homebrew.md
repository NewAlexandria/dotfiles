# Homebrew dictionary

Why a Homebrew package is kept, and the job it is for.

`Brewfile` is the install manifest. This file is a separate record. Add an entry only when a package is named. An installed package gets an entry when there is something to say about it. A package that is not installed gets an entry when it is part of a curated set for a later job.

## Entry fields

- **token** — formula or cask name, as `brew` spells it
- **kind** — `brew` or `cask`
- **status** — `installed` or `curated`
- **job** — the task it was added for
- **homepage**
- **brew summary** — the one-line description from `brew info`, with the date it was read

`installed` means the package is on this machine. `curated` means it is not installed. Leave a curated set uninstalled until a later request asks to install it and do the job.

## Installed

No entries yet.

## Curated

### Print-ready small layouts

Print-ready layouts of small booklets, and of pieces in the same family: slides, index-card sets, and pamphlets.

`layout-department` prepares the layout. `spectrolite` produces the tri-tone and multitone risograph plates.

Both are casks. On 2026-11-28, `brew info --cask` reported each as not installed. Install them only when asked to do this job:

```sh
brew install --cask layout-department spectrolite
```

#### layout-department

- **token:** `layout-department`
- **kind:** cask
- **app:** Layout Department
- **status:** curated
- **homepage:** https://layoutdepartment.com/
- **brew summary (2026-11-28):** Imposition software for laying out books, zines and booklets from PDFs
- **job:** Prepare the print-ready layout
- **requires:** macOS 12 or later

Made by ANEMONE, who also make Spectrolite. The download on the site is a free community edition, with a paid upgrade for more features. A layout can be opened in Spectrolite in one click. Printer's marks included in the layout are placed on the matching color layers.

#### spectrolite

- **token:** `spectrolite`
- **kind:** cask
- **app:** Spectrolite
- **status:** curated
- **homepage:** https://spectrolite.app/
- **brew summary (2026-11-28):** App for making risograph prints
- **job:** Produce the tri-tone and multitone print plates
- **requires:** macOS 10.13 or later

Free app by ANEMONE. Color separation writes one greyscale file per ink. The risograph uses each file as the stencil for that color. That is the plate for a tri-tone or multitone print.
