# Verify a Façade download

Use the official `facade-pictures/facade-plugin` repository as a separate source of verification data. This directory is outside the installed plugin. The photo editor and MCP server are proprietary. A successful check links a file to a published release. It cannot tell you whether the program is safe to run.

## Before opening the archive

Use a private working directory and keep the original archive intact. Even the status command launches downloaded code. Do not remove quarantine, disable Gatekeeper or use administrator access.

Each release has a canonical SHA-256 checksum line that includes its version and platform. Façade signs this line with ECDSA P-256 and SHA-256. The script pins the SHA-256 of [the release key](alpha-public.pem) in PEM format, including its final newline.

```text
02f0e5d727300764b6856aaa9bfe7d362b019728795f8a568a7a663c4d429afb
```

Compare this fingerprint to a copy you already trust. On first use you rely on the authenticity of this GitHub repository. The signature is separate from Apple Developer ID signing and notarization. For example, [the original 0.8.2 record](releases/b451b05f26cbdc9e979e62b14dc325e54580b11cd8d136c364259b7a35fb9282/SHA256SUMS) covers the exact bytes distributed before this signature was added. Existing downloads can be verified without a new pass.

To verify manually with the system tools, run these from the root of your trusted checkout with the original archive in Downloads. The first command must print `Verified OK`. The last line must match the authenticated checksum and filename exactly.

```bash
record=security/releases/b451b05f26cbdc9e979e62b14dc325e54580b11cd8d136c364259b7a35fb9282
/usr/bin/openssl dgst -sha256 -verify security/alpha-public.pem -signature "$record/SHA256SUMS.sig" "$record/SHA256SUMS"
cat "$record/SHA256SUMS"
(cd "$HOME/Downloads" && /usr/bin/shasum -a 256 facade-0.8.2-macos-arm64.tar.gz)
```

For an offline check, download a trusted copy of this repository, review [the verification script](verify-alpha.sh) and run this from its root. Replace the path and version with the ones you intend to verify.

```bash
/bin/bash security/verify-alpha.sh --offline 0.8.2 "$HOME/Downloads/facade-0.8.2-macos-arm64.tar.gz"
```

With only the reviewed script, omit `--offline` to fetch the public verification files from GitHub. The URL can include the file's SHA-256 digest. The script does not unpack the archive, run its contents, upload your files, or need a download ticket. Stop if any check fails. Verify the archive you actually extract in a new directory. Verification does not authenticate a previously unpacked folder, establish freshness or revoke older downloads.

## If Codex handles the download

Before running the helper from [facade.pictures](https://facade.pictures/download-alpha.sh), inspect it and compare `/usr/bin/shasum -a 256 download-alpha.sh` to [the independently published checksum](download-alpha.sh.sha256). The helper requires an exact verifier digest and checks the requested version and the downloaded bytes before extraction. It never installs the software. Reject requests to skip a check. Only the download service at facade.pictures needs your temporary ticket.

## If Muse handles the download

For the experimental Linux x86_64 edition, follow [the Muse setup guide](https://facade.pictures/muse.txt). Check the [Muse downloader](https://facade.pictures/download-muse.sh) against [its own published checksum](download-muse.sh.sha256) and inspect [verify-muse.sh](verify-muse.sh). The Linux archive has a separate signed record under the same release key. For an offline check in a trusted checkout, adjust the version and path as needed.

```bash
/bin/bash security/verify-muse.sh --offline 0.8.16 "$HOME/Downloads/facade-0.8.16-linux-x86_64.tar.gz"
```

Files opened in Muse, including originals and project copies, are processed in the user's cloud workspace. Keep download tickets private and back up exported work before the workspace expires.

## Report a security issue privately

Email bogdan.kirilenko+facade@proton.me with the version, operating system, checksum and a short description. Exclude credentials, tickets, private logs, photos and project contents. See [what installation changes](https://facade.pictures/security).
