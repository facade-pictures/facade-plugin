#!/bin/bash
# Verify a Façade alpha without unpacking or executing it. No administrator access.
set -euo pipefail
export PATH=/usr/bin:/bin:/usr/sbin:/sbin
export LC_ALL=C
umask 077
key_sha='02f0e5d727300764b6856aaa9bfe7d362b019728795f8a568a7a663c4d429afb'
origin='https://raw.githubusercontent.com/facade-pictures/facade-plugin/main/security'
fail() { echo "Verification failed. $1" >&2; exit 1; }
sha256() {
  if command -v sha256sum >/dev/null; then
    sha256sum < "$1" | cut -d' ' -f1
  else
    shasum -a 256 < "$1" | cut -d' ' -f1
  fi
}
mode=archive
case "${1:-}" in
  --offline|--metadata-only) mode=$1; shift ;;
esac
[[ $# == 2 ]] || fail 'Usage: /bin/bash verify-muse.sh [--offline] VERSION ARCHIVE'
version=$1
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || fail 'Expected a version like 0.8.2.'
if [[ "$mode" == --metadata-only ]]; then
  # Release operators check availability of a published signature before switching R2.
  hash=$2
else
  [[ -f "$2" && ! -L "$2" ]] || fail 'Expected a regular local archive.'
  hash=$(sha256 "$2")
fi
[[ "$hash" =~ ^[a-f0-9]{64}$ ]] || fail 'Invalid SHA-256.'
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
get() {
  if [[ "$mode" == --offline ]]; then
    cp "$(dirname "$0")/$1" "$work/$2"
  else
    curl -q --proto '=https' --fail --show-error --silent --max-filesize 4096 \
      --connect-timeout 15 --max-time 45 -o "$work/$2" "$origin/$1"
  fi
}
get "releases/$hash/SHA256SUMS" manifest
# Validate every byte, including the version, platform, filename and final LF.
printf '%s  facade-%s-linux-x86_64.tar.gz\n' "$hash" "$version" > "$work/expected"
cmp -s "$work/expected" "$work/manifest" || fail 'Wrong release or modified archive.'
get alpha-public.pem public.pem
[[ "$(sha256 "$work/public.pem")" == "$key_sha" ]] || fail 'Unexpected release key.'
get "releases/$hash/SHA256SUMS.sig" signature
openssl dgst -sha256 -verify "$work/public.pem" -signature "$work/signature" "$work/manifest" \
  || fail 'Invalid release signature.'
if [[ "$mode" == --metadata-only ]]; then
  echo 'Published checksum signature verified. Archive not read.'
else
  printf 'Verified Façade %s for Linux x86_64\nSHA-256 %s\n' "$version" "$hash"
fi
