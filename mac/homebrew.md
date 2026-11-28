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

## Open-source FPGA bitstreams

Compile for a Gowin, Lattice, or AMD 7-series board without the vendor IDE. Synthesis is the `yosys` formula. The row names the bitstream project and the nextpnr place-and-route build. Read that entry. None of these are installed.

The nightly bundle of this toolchain, and the wider open-source digital design set, is [oss-cad-suite-build](https://github.com/YosysHQ/oss-cad-suite-build). It is not a Homebrew formula.

| Family | Read | Place and route |
| --- | --- | --- |
| Gowin Little Bee, Arora | `apicula` | `nextpnr-himbaechel` |
| Lattice iCE40 (LP, HX, UltraPlus) | `icestorm` | `nextpnr-ice40` |
| Lattice ECP5, MachXO2 | `prjtrellis` | nextpnr-ecp5 |
| Lattice Nexus (CrossLink-NX, Certus-NX) | `prjoxide` | nextpnr-nexus |
| AMD 7-series (Artix-7, Kintex-7, Spartan-7, Zynq-7000) | `openxc7` | nextpnr-xilinx or VTR |

`yosys`, `apicula`, `nextpnr-himbaechel`, `icestorm`, `nextpnr-ice40`, and `prjtrellis` are formulae. `prjoxide`, Project X-Ray, and openXC7 are source trees. `nextpnr-ecp5`, `nextpnr-nexus`, and `nextpnr-xilinx` are source builds of nextpnr.

### apicula

Curated formula. https://github.com/YosysHQ/apicula

Added to compile for Gowin boards. It documents the bitstream and provides `gowin_pack`.

- `yosys` runs `synth_gowin` to JSON. `nextpnr-himbaechel` places and routes it (`--device` and `--vopt cst=<board>.cst`). `gowin_pack -d <family> -o design.fs` writes the bitstream.
- Parts whose id has a C date code need `--vopt family=` and that family name as `gowin_pack -d`. GW2A synthesis needs `synth_gowin -family gw2a`.
- Install `yosys` and `nextpnr-himbaechel` with it. `nextpnr-himbaechel` is built against Apicula. Load the `.fs` with openFPGALoader.

### icestorm

Curated formula. https://github.com/YosysHQ/icestorm

Added for Lattice iCE40 (LP, HX, UltraPlus). `icepack` writes a bitstream, `iceunpack` reads one, `iceprog` programs the chip.

- `synth_ice40`, then `nextpnr-ice40` with the package and a `.pcf`, writing an `.asc`. `icepack design.asc design.bin`, then `iceprog`.
- `nextpnr-ice40` is its own formula and depends on IceStorm.

### prjtrellis

Curated formula. https://github.com/YosysHQ/prjtrellis

Added for Lattice ECP5, with experimental MachXO2. `libtrellis` plus `ecppack` and `ecpunpack`.

- `synth_ecp5`, then nextpnr-ecp5 writes a text config. `ecppack` turns that into a `.bit`.
- Homebrew has this database and the packer. Build nextpnr with `-DARCH=ecp5` against it for place and route.

### prjoxide

Not a Homebrew formula. https://github.com/gatecat/prjoxide

Added for Lattice Nexus: CrossLink-NX, Certus-NX, and early Certus-Pro NX. The `prjoxide` tool packs and unpacks bitstreams.

- Clone with the database. `cargo install --path prjoxide` from `libprjoxide`. Build nextpnr with `-DARCH=nexus` and `-DOXIDE_INSTALL_PREFIX` pointed at that install.
- Use that nextpnr flow. The examples are the CrossLink-NX EVN and VIP boards. Most testing is LIFCL-40, with some LIFCL-17.

### prjxray

Not a Homebrew formula. https://github.com/f4pga/prjxray

Added to document the Xilinx 7-series bitstream (Artix-7, Kintex-7, Spartan-7, Zynq-7000) and assemble one from FASM without Vivado.

- Fuzzing the database uses Vivado. The open path is nextpnr-xilinx or VTR, then FASM into a bitstream.
- New work on this database lives in `openxc7`.

### openxc7

Not a Homebrew formula. https://github.com/openXC7

Added as the maintained 7-series toolchain: the live Project X-Ray database plus nextpnr.

- Database: https://github.com/openXC7/prjxray. Place and route: https://github.com/openXC7/nextpnr. The older `nextpnr-xilinx` repo is archived.
- Same families as `prjxray`, plus a Virtex-7 branch. VTR is the other place-and-route path. Install from those repos when asked.

## SBOM headers for audits

Assemble an SBOM and fill its document header so a later audit has a complete record. Read `sbomasm`.

### sbomasm

Curated formula. https://github.com/interlynk-io/sbomasm#why-sbomasm

Added to keep SBOMs compliant for audits. It merges SBOMs from several sources and edits the document metadata those audits expect. SPDX 2.3, SPDX 3.0 JSON-LD, and CycloneDX.

- `sbomasm assemble` merges several SBOMs into one. Pass a primary when that SBOM should stay the root and the others nest under it.
- `sbomasm edit --subject document` fills the header: supplier, author, tool, and timestamp. `--missing` writes a field only when it is absent.
- `sbomasm rm` strips a sensitive field or component before the SBOM is shared. `sbomasm enrich` fills missing licenses from ClearlyDefined.
