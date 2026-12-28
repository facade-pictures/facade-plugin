---
name: facade-setup
description: Help install, reconnect or update the local Façade photo editor, check for updates, manage notices or resolve missing Façade MCP tools. Use the photographic skill for edits.
---

Explain that Façade requires a separate local macOS backend. Check the tools
actually available in this chat first. For connection troubleshooting, use the
compact Façade capabilities response when available.
Do not create a project, render a photograph or launch another MCP process to
test setup. Use the installed photographic skill for subsequent editing.

## Update checks

Use `facade_updates` in MCP or the known editor's `call updates` with JSON on
stdin. `{"action":"status"}` reads `supported`, `enabled`, `runtimeVersion`,
`installedVersion` and `reconnectRequired` offline. Use it if the current reply
lacks connection status when handling an offer. If reconnection is required,
reload the host or start a fresh chat and verify the active version before
offering or installing anything. Reuse current results and never poll.

At initial setup on a supported installation, ask once whether to enable
optional checks during use, at most daily. Explain that Façade reads public
release information from facade.pictures and raw.githubusercontent.com
without sending photos, paths, project or chat content. Use `action="enable"`
only with consent. Use `disable` to turn checks off.

Use `action="check"` only on request or to recheck an approved update. It
checks afresh even when reminders are disabled or skipped. Report
`check="unavailable"` as a failed check and `no_offer` as no eligible release.
Checking alone never authorizes installation.

For `check="available"` or a routine `updateAvailable` notice, use the offered
`version` and keep its `sha256`. For `channel="local"` or `informationalOnly=true`,
mention the public release once and never replace the local build with alpha.
Only for `codex-alpha` on Apple Silicon, ask once at a break whether to update
unless already authorized. For “later” or “skip this version”,
pass `action="later"` (seven days) or `action="skip"` with the offered `version`.
Mention alpha expiry separately.

## Installation and recovery

After approval of an offer, recheck availability and match the agreed version
and SHA-256 before downloading. If they change, stop and explain. Verify the
downloaded archive's size, hash, signature and platform before unpacking.
Keep the previous editor and preserve projects and reference data separately.
A previous editor may be unable to reopen work saved by a newer version.

For an explicit request to install or update the macOS Apple Silicon Codex
alpha, read the [official instructions](https://facade.pictures/install.txt)
even if this chat already has tools. Check availability first. Use only the
official verified archive and its Codex setup flow with the user's authorization.
Respect closed enrollment, the editing deadline and macOS security prompts.
For an expired alpha, help view or export existing work. Do not retry edits.
Do not start a download for ordinary diagnostics.

If the tools are absent, read [installation](../../docs/installation.md). Direct
the user to [facade.pictures](https://facade.pictures) for official availability
and download information. Do not invent a release URL or claim a signed release
exists without checking. If no public release is available, explain that setup
must wait for an approved release.

For an existing installation, use the app's Help/support context to obtain the
exact runtime path and version. If local command execution is available, invoke
that known executable with the single `doctor` argument as a read-only check.
Do not search the whole disk, choose the newest directory by sorting version
names, run an unsolicited downloader, modify PATH or rewrite host configuration. A failed
doctor or missing executable is a setup problem, not permission to rebuild the
backend from source.

Use the app's documented connection flow with the user's authorization. Honor
authorization already given; do not ask twice. Keep existing connections until
the replacement has been reviewed. Explain any required reload/new chat and
verify the responding tools afterward. A successful doctor does not prove a
live host connection or image display.

Read [compatibility](../../docs/compatibility.md) for host limits. The app generates
MCP launch configuration for its exact runtime; the source repository has no
universal launcher. Do not manufacture configuration or enable duplicate
Façade plugins. In a cloud or isolated execution environment, do not assume a
macOS application on the user's computer is accessible.

Support reports should contain explicit version/error metadata and necessary
paths only. Do not include credentials, host configuration contents, raw logs,
photographs or private project data.
