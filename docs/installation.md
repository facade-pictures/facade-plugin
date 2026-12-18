# Installation

For the time-limited Codex alpha on Apple Silicon, check
[availability and instructions](https://facade.pictures/install). When open,
the separate download includes the editor and generates the local Codex plugin
with its MCP connection. Use the published checksum and the included installer.
The alpha has a shared editing deadline. Viewing and exporting existing projects
remain available afterward. The alpha archive is separate from any future
signed desktop release.

Downloads, installation and connection changes need the user's authorization.
This plugin contains no downloader, installer, background service or lifecycle
hook. It must not bypass macOS security checks or overwrite working host settings.

If an exact installed executable is known from the application's support
information, its existing `doctor` command reports the version and dependency
health without downloads. Run that executable directly, with `doctor` as an
argument. Do not assume that a command named `facade` on PATH is the same CLI.

Successful `doctor` output proves neither a host connection nor that previews
are visible to the user. A plugin on disk, a runtime on disk and an active MCP
connection are three separate states. If tools remain unavailable, use the
application's Help/support context and [compatibility](compatibility.md).
