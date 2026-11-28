# Homebrew dictionary

Match a job to a group heading, then read the entries it names, in order. Each entry says why the package was added, what to use it for, and how its features are used. Follow the entry.

Add a package only when it is named. A curated package stays uninstalled until you ask for its job.

## Print-ready small layouts

Small booklets, slides, index-card sets, and pamphlets. Read `layout-department` to impose the sheet, then `spectrolite` for one risograph plate per ink.

### layout-department

Curated cask. https://layoutdepartment.com/

Added to lay those pieces out for print. Impose the page PDF onto the printer's sheet.

- Sheet Size is the paper in the printer. Assembly follows desktop, copier, or risograph. Export, print double-sided, fold, and bind.
- Pages per side follow the trim size. Binding is side or top. Portrait or landscape. Formats: Booklet, Perfect Bound, Magic Zine. A separate cover layout when the cover stock differs.
- Trim and bleed marks show the cut. Center marks register the sheet and extra inks. Page numbers and "Sheet N: front/back" sit in the slug and are trimmed off. Use those for hand collation; a duplexing printer can do without them.
- For risograph, keep the marks and send the file to Spectrolite (button near Export, or open the PDF). Marks land on the matching ink layer.

### spectrolite

Curated cask. https://spectrolite.app/

Added to make the tri-tone and multitone plates for a `layout-department` file. One greyscale file per ink; that file is the stencil.

- Add only inks the shop has. Palette order is print order. Three inks is a tri-tone; more is a multitone.
- Load the imposed PDF, pick the palette, RISO-ify.
- PDF mode splits images from text and vectors. Turn it off to rasterize the whole page.
- Opacity lightens a plate. Halftone or dithering cuts heavy coverage (aim about 180–240 total for 3–4 inks). Posterize flattens color. Trapping helps adjacent colors.
- Export greyscales or a PSD to edit levels or curves. Layout Department marks stay on the matching ink layer.

## Touchpad feedback for GUI actions

Design a profile that maps a feel to a GUI action. Read `tactile`.

### tactile

Curated cask. https://github.com/Mason363/Tactile

Added to design those profiles. A menu-bar app that ticks a Force Touch trackpad when the cursor enters a control, in any app.

- Give each kind of control its own waveform: a preset, one you tap out, or one you draw. Close and Delete warn. A checked box or the selected tab adds a pulse.
- Also tick screen edges, window borders, leaving a control, and keys or shortcuts you record.
- Save a profile, switch it from the menu bar, and share it as JSON. The Playground tries it on sample controls.
- Grant Accessibility. macOS 14.6 or later. The optional Chrome extension catches web buttons the system tree misses.

## Network device history

Devices that appear on this Mac, including ones that do not answer a scan, and the history of those appearances. Read `lan-orangutan`.

### lan-orangutan

Curated formula. https://github.com/291-Group/LAN-Orangutan

Added to keep that record. nmap finds hosts. This Mac's ARP table also records a device that never answers the scan.

- `brew services start lan-orangutan`, or `orangutan serve`. Dashboard at `http://localhost:291`; set a password on first open. Use sudo when you want MAC addresses and vendors.
- Each device stores first seen and last seen. `orangutan list --offline` lists devices quiet for an hour. `orangutan snapshot save` and `snapshot compare` show what arrived or left.
- Mark the devices you expect. A new appearance, or an expected device gone missing, can notify a JSON webhook (Telegram, Discord, Slack, ntfy, Home Assistant).
- Labels, groups, and your own hostnames stick across scans. On macOS, run the formula. Docker Desktop cannot see the LAN.
