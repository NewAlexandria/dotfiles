# Toolchain groups

Match a job to a group, then inspect one card with `toolchain show <name>`.
Do not load every card into context.

## Terminal Layout

Keep persistent terminal sessions.

- `cmux` — Use the cmux terminal app for persistent sessions.
- `tmux` — Keep a persistent terminal session that can be reattached.

## Machine setup

Inspect packages, default apps, and machine bootstrap tools.

- `mas` — List, install, and upgrade Mac App Store apps from the shell.
- `brew-new-formulae` — Find Homebrew formulae that are new or not yet installed.
- `xquartz` — Run X11 apps on macOS through XQuartz.
- `suspicious-package` — Inspect a macOS installer package before opening it.
- `stow` — Symlink a package tree into a target directory.

## Git

Inspect history, host pull requests, and review diffs.

- `svn` — Work with a Subversion checkout.
- `gh` — Work with GitHub pull requests, issues, checks, and releases.
- `reattach-to-user-namespace` — Reach the macOS pasteboard from a tmux session.
- `hub` — Older GitHub CLI that wraps git.
- `git-lfs` — Fetch and store Git LFS objects.
- `legit` — Run a small set of Git workflow commands.
- `git-delta` — Render a Git diff with syntax highlighting.
- `diff-so-fancy` — Render a diff with friendlier hunks.

## auth

Handle keys, OTP, VPN, and local firewall prompts.

- `lulu` — Inspect the LuLu outbound firewall.
- `oath-toolkit` — Generate or check OATH OTP codes.
- `pinentry-mac` — Prompt for a GPG passphrase in a macOS dialog.
- `gpg-suite` — Manage GPG keys in GPG Keychain.
- `git-secret` — Encrypt files in a Git repo with git-secret.
- `openvpn-connect` — Connect an OpenVPN profile with OpenVPN Connect.
- `gnupg` — Encrypt, sign, and inspect OpenPGP keys.

## Window and input

Move windows and remap keys or keyboards.

- `rectangle` — Move and resize windows with Rectangle.
- `karabiner-elements` — Remap keys with Karabiner-Elements.
- `kiibohd-configurator` — Configure a Kiibohd keyboard.

## Language runtimes

Install and switch language versions, then run those languages.

- `asdf` — Switch language runtimes from the versions in `.tool-versions`.
- `ruby-install` — Install a Ruby version outside rbenv.
- `rbenv` — Switch the Ruby version for a project.
- `rbenv-gemset` — Isolate gem sets under rbenv.
- `ruby-build` — Install a Ruby version for rbenv.
- `rust` — Compile and run Rust with rustc and cargo.
- `scala` — Run the Scala REPL or compiler.
- `yarn` — Install and run JavaScript packages with Yarn.
- `openjdk` — Run Java tools from the Homebrew JDK.
- `visualvm` — Profile a running JVM with VisualVM.
- `miniconda` — Use the Miniconda Python distribution.
- `r-app` — Run R from the R.app GUI or its R binary.
- `racket` — Run Racket.
- `protege` — Edit an ontology in Protege.

## Cloud

Talk to AWS from the shell.

- `awscli` — Call AWS APIs from the shell.
- `aws-sam-cli` — Build and invoke AWS SAM applications locally.

## hardware

Write disk images to removable media.

- `balenaetcher` — Write a disk image to a USB drive with Etcher.

## Virtualization

Run containers, VMs, and Kubernetes.

- `devspace` — Develop against a Kubernetes cluster with DevSpace.
- `docker-compose` — Start a multi-container app from compose.yaml or docker-compose.yml.
- `docker-machine` — Manage legacy docker-machine VMs.
- `orbstack` — Run containers and Linux VMs with OrbStack.
- `virtualbox` — Run a VirtualBox VM.
- `minikube` — Run a local Kubernetes cluster.
- `kubernetes-cli` — Same kubectl binary as the kubectl formula.
- `kubectl` — Inspect and change a Kubernetes cluster.
- `k9s` — Browse a Kubernetes cluster in a terminal UI.
- `argo` — Submit and inspect Argo Workflows.
- `avro-tools` — Read or convert Avro files.
- `kafka` — Inspect Kafka topics and brokers.
- `rabbitmq` — Inspect the local RabbitMQ broker.
- `redis` — Query the local Redis service.

## Agents

Run local or hosted coding agents and local models.

- `claude-code` — Run Claude Code from the terminal.
- `claude` — Open the Claude desktop app.
- `claude-island` — Claude Island companion UI.
- `claudebar` — Claude menu-bar companion.
- `cursor` — Open a folder or file in Cursor.
- `gemini-cli` — Run Gemini CLI from the terminal.
- `chatgpt` — Open the ChatGPT desktop app.
- `ollama` — Run local models through Ollama.
- `ollama-app` — Ollama menu-bar app for local models.

## Editors

Edit code and notebooks.

- `vim` — Edit a file in Vim when a GUI editor is the wrong tool.
- `visual-studio-code` — Open a folder or file in Visual Studio Code.
- `jupyterlab` — Open or run Jupyter notebooks.

## database

Query and inspect databases.

- `datagrip` — Open a database in DataGrip.
- `db-browser-for-sqlite` — Open a SQLite file in DB Browser.
- `sqlite` — Query a SQLite database file.
- `freetds` — Query Microsoft SQL Server or Sybase with tsql.
- `mysql` — Query the local MySQL service.
- `nginx` — Run or check the local nginx service.
- `postgresql` — Query PostgreSQL with psql.
- `mongocli` — Manage MongoDB Atlas or Cloud Manager from the shell.

## Terminal Utils

View, search, fetch, and reshape files from the shell.

- `bat` — Read a file with highlighting and line numbers.
- `curl` — Fetch a URL or call an HTTP API.
- `eza` — List directory contents with more structure than ls.
- `fzf` — Fuzzy-filter a list on stdin.
- `ijq` — Explore a JSON document interactively with jq filters.
- `jq` — Parse, filter, and rewrite JSON.
- `lsd` — List directory contents with icons and color.
- `mosh` — Open a roaming SSH session that survives sleep and IP changes.
- `python-yq` — Parse YAML, XML, or TOML with a jq-like syntax.
- `socat` — Relay two sockets, files, or commands.
- `tree` — Print a directory tree.
- `wget` — Download a file or mirror a site.
- `progress` — Show progress of a running coreutils copy or similar command.

## Transfer

Move files over BitTorrent, I2P, or IPFS.

- `transmission` — Download a torrent with Transmission.
- `i2p` — Start the I2P router.

## Browsers

Open pages and drive a browser from tests.

- `google-chrome` — Open a URL in Google Chrome.
- `chromedriver` — Drive Chrome from a browser automation script.
- `firefox@nightly` — Open a URL in Firefox Nightly.
- `firefox` — Open a URL in Firefox.
- `safari-technology-preview` — Open a URL in Safari Technology Preview.
- `tor-browser` — Open a URL in Tor Browser.
- `opera` — Open a URL in Opera.
- `brave-browser@nightly` — Open a URL in Brave Nightly.

## Chat

Read or send chat from a terminal or desktop app.

- `irssi` — Chat on IRC from the terminal.
- `zoom` — Open Zoom.
- `discord` — Open Discord.
- `cocoapods` — Install iOS dependencies with CocoaPods.
- `duti` — Set the default macOS app for a file type or URL scheme.
- `ios-deploy` — Install and debug an iOS app on a connected device.
- `ideviceinstaller` — Install or list apps on a connected iOS device.

## Network

Inspect DNS, hosts, tunnels, and packets.

- `postman` — Open Postman to inspect an HTTP API.
- `ngrok` — Expose a local port through an ngrok tunnel.
- `dnsmasq` — Run a local DNS or DHCP helper.
- `dnsviz` — Analyze DNSSEC and DNS delegation.
- `doggo` — Look up DNS records from the shell.
- `ettercap` — Run Ettercap for network MITM analysis.
- `ncdu` — Find what is using disk space.
- `nmap` — Scan hosts and ports on a network the user controls.
- `nzbvortex` — Download NZB files with NZBVortex.
- `wireshark-app` — Capture or read packets with Wireshark.
- `tailscale` — Inspect or use the Tailscale network.

## Text and search

Search code, transform text, and compare files.

- `aspell` — Spell-check text.
- `pcre2` — Search files with PCRE2 regular expressions.
- `colordiff` — Color a unified diff.
- `cscope` — Find C symbols, callers, and includes.
- `ctags` — Build a symbol index for a codebase.
- `the_silver_searcher` — Search code quickly while respecting ignore files.
- `ack` — Search code with ack.
- `gawk` — Run GNU awk for text processing.
- `awk` — Run awk for field-oriented text processing.
- `parallel` — Run a command over many inputs in parallel.

## Documents and images

Read, convert, OCR, and compare documents and images.

- `poppler` — Extract text or metadata from a PDF.
- `potrace` — Trace a bitmap into a vector outline.
- `aview` — Show an image as ASCII art in the terminal.
- `markdown` — Convert Markdown to HTML.
- `tesseract` — OCR an image or scanned page.
- `imagemagick` — Convert, resize, or inspect images.
- `djvu2pdf` — Convert a DjVu file to PDF.
- `djvulibre` — Read or convert DjVu documents.
- `pdf-diff` — Compare two PDFs visually or by content.
- `libxml2` — Validate or query XML with xmllint.
- `tidy-html5` — Clean and pretty-print HTML.
- `libheif` — Convert HEIF or HEIC images.
- `mactex` — Compile TeX documents with MacTeX.
- `latexit` — Render a LaTeX equation with LaTeXiT.
- `macdown` — Preview Markdown in MacDown.

## Archives

Pack and unpack archives.

- `p7zip` — Create or extract 7z and other archives.
- `xz` — Compress or decompress xz files.

## Build

Configure and compile projects.

- `automake` — Generate Makefile.in files from Makefile.am.
- `cmake` — Configure and build a CMake project.
- `gradle` — Build a Gradle project.
- `maven` — Build a Maven project.
- `llvm` — Compile with the Homebrew LLVM toolchain.

## Graphics

Draw diagrams and edit images or 3D scenes.

- `blender` — Open or script Blender.
- `graphviz` — Render a Graphviz graph to SVG, PNG, or PDF.
- `plantuml` — Render a PlantUML diagram.
- `inkscape` — Edit or export an SVG with Inkscape.
- `gimp` — Edit a raster image in GIMP.
- `sketch` — Open a Sketch design file.
- `drawio` — Open or export a draw.io diagram.
- `d2` — Render a d2 diagram.

## Media

Download, convert, and play audio and video.

- `vlc` — Play or transcode media with VLC.
- `ffmpeg` — Convert, trim, or inspect audio and video.
- `yt-dlp` — Download audio or video from a URL.
- `gallery-dl` — Download image galleries from a URL.

## iOS devices

Install and inspect iOS apps and devices.

- `libimobiledevice` — Talk to a connected iOS device: list devices, read info, take screenshots.
