# Toolchain groups

Match a job to a group, then inspect one card with `toolchain show <name>`.
Do not load every card into context.

## Terminal Layout

Keep persistent terminal sessions.

- `cmux` — Use the cmux terminal app for persistent sessions.
- `tmux` — Keep a persistent terminal session that can be reattached.
- `zsh` — Run a command in zsh.
- `ghostty` — Open the Ghostty terminal.
- `iterm2@nightly` — Open the nightly iTerm app.
- `warp@preview` — Open the Warp preview terminal.

## Machine setup

Inspect packages, default apps, and machine bootstrap tools.

- `mas` — List, install, and upgrade Mac App Store apps from the shell.
- `brew-new-formulae` — Find Homebrew formulae that are new or not yet installed.
- `wailbrew` — Manage Homebrew packages in the WailBrew GUI.
- `pomotodo` — Track Pomodoro sessions in Pomotodo.
- `dosbox` — Run DOS programs in DOSBox.
- `suspicious-package` — Inspect a macOS installer package before opening it.
- `platypus` — Wrap a script as a macOS app with Platypus.
- `timeular` — Track time in Timeular.
- `stow` — Symlink a package tree into a target directory.

## Git

Inspect history, host pull requests, and review diffs.

- `subversion` — Work with a Subversion checkout.
- `gh` — Work with GitHub pull requests, issues, checks, and releases.
- `git` — Inspect and change a Git repository.
- `reattach-to-user-namespace` — Reach the macOS pasteboard from a tmux session.
- `hub` — Older GitHub CLI that wraps git.
- `git-lfs` — Fetch and store Git LFS objects.
- `legit` — Run a small set of Git workflow commands.
- `git-delta` — Render a Git diff with syntax highlighting.
- `bfg` — Remove large or private files from Git history with BFG.
- `lucky-commit` — Find a Git commit hash with a chosen prefix.
- `diff-so-fancy` — Render a diff with friendlier hunks.
- `libgit2` — Inspect a Git repository with the git2 CLI.

## Window and input

Move windows and remap keys or keyboards.

- `wacom-inkspace` — Open Wacom Inkspace for tablet notes and settings.
- `synergy` — Share one keyboard and mouse across computers with Synergy.
- `rectangle` — Move and resize windows with Rectangle.
- `karabiner-elements` — Remap keys with Karabiner-Elements.
- `kiibohd-configurator` — Configure a Kiibohd keyboard.
- `mos` — Smooth or reverse mouse scrolling with Mos.

## auth

Handle keys, OTP, VPN, and local firewall prompts.

- `lulu` — Inspect the LuLu outbound firewall.
- `vault` — Read and write secrets in HashiCorp Vault.
- `oath-toolkit` — Generate or check OATH OTP codes.
- `pinentry-mac` — Prompt for a GPG passphrase in a macOS dialog.
- `gpg-suite` — Manage GPG keys in GPG Keychain.
- `git-secret` — Encrypt files in a Git repo with git-secret.
- `openvpn-connect` — Connect an OpenVPN profile with OpenVPN Connect.
- `gnupg` — Encrypt, sign, and inspect OpenPGP keys.
- `bitwarden` — Open the Bitwarden password manager.
- `bitwarden-cli` — Read the Bitwarden vault from the shell.
- `tunnelbear` — Open TunnelBear VPN.
- `foks` — Manage FOKS keys and groups.
- `mcrypt` — Encrypt or decrypt a file with mcrypt.

## Language runtimes

Install and switch language versions, then run those languages.

- `asdf` — Switch language runtimes from the versions in `.tool-versions`.
- `deno` — Run JavaScript and TypeScript with Deno.
- `crystal` — Compile and run Crystal programs.
- `ruby-install` — Install a Ruby version outside rbenv.
- `rbenv` — Switch the Ruby version for a project.
- `rbenv-gemset` — Isolate gem sets under rbenv.
- `ruby-build` — Install a Ruby version for rbenv.
- `scala` — Run the Scala REPL or compiler.
- `sbt` — Build a Scala project with sbt.
- `yarn` — Install and run JavaScript packages with Yarn.
- `elixir` — Run Elixir code.
- `node` — Run JavaScript with Node.
- `python@3.12` — Run Python 3.12 from Homebrew.
- `pipx` — Install Python CLI tools in isolated environments.
- `poetry` — Manage a Python project with Poetry.
- `uv` — Install and run Python packages quickly with uv.
- `anaconda` — Use the Anaconda Python distribution.
- `cask` — Manage Emacs Lisp packages with Cask.
- `openjdk` — Run Java tools from the Homebrew JDK.
- `visualvm` — Profile a running JVM with VisualVM.
- `r-app` — Run R from the R.app GUI or its R binary.
- `racket` — Run Racket.
- `protege` — Edit an ontology in Protege.
- `stanford-corenlp` — Run Stanford CoreNLP.

## Cloud

Talk to cloud APIs and infrastructure from the shell.

- `awscli` — Call AWS APIs from the shell.
- `aws-sam-cli` — Build and invoke AWS SAM applications locally.
- `aws-vault` — Run AWS commands with credentials from aws-vault.
- `azure-cli` — Call Azure APIs from the shell.
- `gcloud-cli` — Call Google Cloud APIs from the shell.
- `terraform` — Plan and apply infrastructure with Terraform.
- `terraform-ls` — Run the Terraform language server.

## hardware

Write disk images to removable media.

- `etcher` — Write a disk image to a USB drive with Etcher.
- `gdisk` — Inspect or edit GPT partition tables with gdisk.
- `flashrom` — Read or write flash chips with flashrom.
- `bluetility` — Inspect Bluetooth devices in Bluetility.
- `usbtree` — Show the live USB device tree.

## Virtualization

Run containers, VMs, and Kubernetes.

- `devspace` — Develop against a Kubernetes cluster with DevSpace.
- `temporal` — Manage Temporal workflows with the Temporal CLI.
- `docker` — Build and run containers with Docker.
- `docker-compose` — Start a multi-container app from compose.yaml or docker-compose.yml.
- `docker-machine` — Manage legacy docker-machine VMs.
- `orbstack` — Run containers and Linux VMs with OrbStack.
- `virtualbox` — Run a VirtualBox VM.
- `qemu` — Run or inspect virtual machines with QEMU.
- `captain` — Manage containers in Captain.
- `minikube` — Run a local Kubernetes cluster.
- `kubernetes-cli` — Same kubectl binary as the kubectl formula.
- `kubectl` — Inspect and change a Kubernetes cluster.
- `k9s` — Browse a Kubernetes cluster in a terminal UI.
- `eksctl` — Create and inspect Amazon EKS clusters.
- `kubevious` — Inspect Kubernetes configs with Kubevious.
- `kustomizer` — Build Kubernetes delivery workflows with Kustomizer.
- `lens` — Inspect a Kubernetes cluster in Lens.
- `argo` — Submit and inspect Argo Workflows.
- `avro-tools` — Read or convert Avro files.
- `kafka` — Inspect Kafka topics and brokers.
- `rabbitmq` — Inspect the local RabbitMQ broker.
- `redis` — Query the local Redis service.

## Text and search

Search code, transform text, and compare files.

- `shellcheck` — Lint a shell script with ShellCheck.
- `figlet` — Render ASCII banner text with figlet.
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
- `ripgrep` — Search file contents quickly with ripgrep.
- `libiconv` — Convert text encodings with GNU iconv.

## Agents

Run local or hosted coding agents and local models.

- `claude-code` — Run Claude Code from the terminal.
- `claude` — Open the Claude desktop app.
- `vibe-notch` — Vibe Notch companion UI.
- `claudebar` — Claude menu-bar companion.
- `claude-devtools` — Open Claude DevTools.
- `cursor` — Open a folder or file in Cursor.
- `gemini-cli` — Run Gemini CLI from the terminal.
- `chatgpt` — Open the ChatGPT desktop app.
- `ollama` — Run local models through Ollama.
- `ollama-app` — Ollama menu-bar app for local models.
- `ollamac` — Open the Ollamac GUI for local models.
- `gptline` — Send a prompt through the gptline CLI.
- `hermes-agent` — Run the Hermes agent CLI.
- `letta-code` — Talk to Letta agents with the letta CLI.
- `aoe` — Manage coding-agent terminal sessions with aoe.
- `gastown` — Manage multi-agent workspaces with Gas Town.
- `beads` — Track issues and dependencies with beads.
- `beads_viewer` — Browse beads issues with bv.
- `antigravity` — Open the Antigravity app.
- `hyperwhisper` — Dictate with HyperWhisper.

## Editors

Edit code and notebooks.

- `vim` — Edit a file in Vim when a GUI editor is the wrong tool.
- `visual-studio-code` — Open a folder or file in Visual Studio Code.
- `intellij-idea-ce` — Open a project in IntelliJ IDEA CE.
- `zed` — Open a file or project in Zed.
- `jupyterlab` — Open or run Jupyter notebooks.

## database

Query and inspect databases.

- `datagrip` — Open a database in DataGrip.
- `db-browser-for-sqlite` — Open a SQLite file in DB Browser.
- `sqlite` — Query a SQLite database file.
- `freetds` — Query Microsoft SQL Server or Sybase with tsql.
- `mysql` — Query the local MySQL service.
- `nginx` — Run or check the local nginx service.
- `postgresql@15` — Query PostgreSQL with psql.
- `postgresql@16` — Query PostgreSQL with psql.
- `postgresql@17` — Query PostgreSQL with psql.
- `postgresql@18` — Query PostgreSQL with psql.
- `mongocli` — Manage MongoDB Atlas or Cloud Manager from the shell.
- `vi-sql` — Query a SQL database in the vi-sql TUI.
- `parquet-cli` — Inspect Parquet files with parquet-cli.
- `sqlworkbenchj` — Open a database in SQL Workbench/J.
- `sequel-pro-nightly` — Open a MySQL database in Sequel Pro.
- `hdfview` — Inspect HDF files in HDFView.
- `libpq` — Query PostgreSQL with the libpq psql client.

## Terminal Utils

View, search, fetch, and reshape files from the shell.

- `starship` — Render or inspect the Starship shell prompt.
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
- `direnv` — Load and unload a directory environment with direnv.
- `asitop` — Watch Apple Silicon CPU and GPU usage with asitop.
- `btop` — Watch processes and resources with btop.
- `mactop` — Watch Mac CPU, GPU, and power usage with mactop.
- `aria2` — Download files with aria2.
- `dtrx` — Extract an archive with dtrx.
- `fracturedjson` — Pretty-print JSON with FracturedJson.
- `headson` — Preview JSON or YAML with headson.
- `hexd` — Dump a file as hex with hexd.
- `pixd` — Preview an image in the terminal with pixd.
- `lazyrsync` — Drive rsync from the lazyrsync TUI.
- `leaves` — Find leftover project files with leaves.
- `lynx` — Fetch or browse a page in the Lynx text browser.
- `mdless` — Read Markdown in the terminal with mdless.
- `mmv` — Rename many files by wildcard with mmv.
- `mq` — Filter Markdown with mq.
- `ttyrec` — Record a terminal session with ttyrec.
- `sshpass` — Supply an SSH password non-interactively with sshpass.
- `cardinal-search` — Search files in Cardinal.
- `progress` — Show progress of a running coreutils copy or similar command.

## Transfer

Move files over BitTorrent, I2P, or IPFS.

- `transmission` — Download a torrent with Transmission.
- `i2p` — Start the I2P router.
- `ipfs-desktop` — Open IPFS Desktop to add and fetch files on IPFS.
- `gtk-gnutella` — Share files on Gnutella with gtk-gnutella.
- `eiskaltdcpp` — Share files on Direct Connect with EiskaltDC++.
- `syncthing` — Sync folders with the syncthing daemon.
- `syncthing-app` — Open the Syncthing app.
- `dropbox` — Open Dropbox.
- `b2-tools` — List and transfer Backblaze B2 files.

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
- `finicky` — Route URLs to browsers with Finicky.

## Chat

Read or send chat from a terminal or desktop app.

- `irssi` — Chat on IRC from the terminal.
- `notion` — Open Notion.
- `skype` — Open Skype.
- `zoom` — Open Zoom.
- `discord` — Open Discord.
- `halloy` — Open the Halloy IRC client.
- `cocoapods` — Install iOS dependencies with CocoaPods.
- `duti` — Set the default macOS app for a file type or URL scheme.
- `ios-deploy` — Install and debug an iOS app on a connected device.
- `ideviceinstaller` — Install or list apps on a connected iOS device.

## Games

Play a local game.

- `brogue` — Play Brogue.
- `angband-app` — Play Angband.

## Network

Inspect DNS, hosts, tunnels, and packets.

- `postman` — Open Postman to inspect an HTTP API.
- `bruno` — Send API requests in Bruno.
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
- `iperf` — Measure network throughput with iperf.
- `zmap` — Scan a network range with ZMap.
- `caddy` — Serve HTTP with Caddy.
- `mkcert` — Make a local development TLS certificate with mkcert.

## Documents and images

Read, convert, OCR, and compare documents and images.

- `poppler` — Extract text or metadata from a PDF.
- `potrace` — Trace a bitmap into a vector outline.
- `aview` — Show an image as ASCII art in the terminal.
- `docutils` — Convert reStructuredText with Docutils.
- `markdown` — Convert Markdown to HTML.
- `sphinx-doc` — Build Sphinx documentation.
- `tesseract` — OCR an image or scanned page.
- `imagemagick` — Convert, resize, or inspect images.
- `djvu2pdf` — Convert a DjVu file to PDF.
- `djvulibre` — Read or convert DjVu documents.
- `pdf-diff` — Compare two PDFs visually or by content.
- `calibre` — Convert or manage ebooks with calibre.
- `pdf-squeezer` — Compress a PDF with PDF Squeezer.
- `moodle-dl` — Download Moodle course files with moodle-dl.
- `dezoomify-cli` — Download a zoomable image with dezoomify-cli.
- `sitefetch` — Fetch a site with sitefetch.
- `pdfcrack` — Recover a PDF password with pdfcrack.
- `libxml2` — Validate or query XML with xmllint.
- `tidy-html5` — Clean and pretty-print HTML.
- `libheif` — Convert HEIF or HEIC images.
- `dash` — Look up API docs in Dash.
- `mactex` — Compile TeX documents with MacTeX.
- `latexit` — Render a LaTeX equation with LaTeXiT.
- `macdown` — Preview Markdown in MacDown.

## Build

Configure and compile projects.

- `intltool` — Merge translations with intltool.
- `automake` — Generate Makefile.in files from Makefile.am.
- `cmake` — Configure and build a CMake project.
- `gradle` — Build a Gradle project.
- `maven` — Build a Maven project.
- `llvm` — Compile with the Homebrew LLVM toolchain.
- `gcc` — Compile C or C++ with gcc.
- `go-task` — Run Taskfile tasks.
- `cargo-make` — Run Makefile.toml tasks with cargo-make.
- `pkgconf` — Read compiler and linker flags from pkgconf.
- `gsl` — Generate sample numbers with GSL tools.
- `glib` — Generate GLib enum types with glib-mkenums.

## Archives

Pack and unpack archives.

- `p7zip` — Create or extract 7z and other archives.
- `xz` — Compress or decompress xz files.
- `libzip` — Inspect or edit a zip archive with ziptool.

## Graphics

Draw diagrams and edit images or 3D scenes.

- `blender` — Open or script Blender.
- `graphviz` — Render a Graphviz graph to SVG, PNG, or PDF.
- `plantuml` — Render a PlantUML diagram.
- `inkscape` — Edit or export an SVG with Inkscape.
- `gimp` — Edit a raster image in GIMP.
- `omnigraffle` — Draw diagrams in OmniGraffle.
- `sketch` — Open a Sketch design file.
- `drawio` — Open or export a draw.io diagram.
- `rive` — Open a Rive animation.
- `d2` — Render a d2 diagram.

## Media

Download, convert, and play audio and video.

- `vlc` — Play or transcode media with VLC.
- `ffmpeg` — Convert, trim, or inspect audio and video.
- `yt-dlp` — Download audio or video from a URL.
- `gallery-dl` — Download image galleries from a URL.
- `podcast-dl` — Download podcast episodes with podcast-dl.

## iOS devices

Install and inspect iOS apps and devices.

- `libimobiledevice` — Talk to a connected iOS device: list devices, read info, take screenshots.
- `libusbmuxd` — Forward an iOS device port with iproxy.
