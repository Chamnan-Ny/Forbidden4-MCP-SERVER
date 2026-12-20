#!/usr/bin/env bash
# Fetch a small matrix of glibc builds for cross-version pwn testing.
#
# Usage:
#   scripts/fetch_libc_matrix.sh [--dest DIR] [--label NAME]...
#
# Without --label, the default set is fetched. Each output directory contains
# libc.so.6 and ld-linux-x86-64.so.2, ready for:
#   pwn_libc_matrix(challenge_id=..., code=...)
set -euo pipefail

DEST="${HOME}/.local/share/ctf-hunter-mcp/libc-matrix"
LABELS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --dest) DEST="$2"; shift 2 ;;
    --label) LABELS+=("$2"); shift 2 ;;
    -h|--help) sed -n '1,20p' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

mkdir -p "$DEST"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

fetch_ubuntu() {
  local label="$1" url="$2"
  local out="$DEST/$label"
  if [[ -f "$out/libc.so.6" && -f "$out/ld-linux-x86-64.so.2" ]]; then
    echo "[=] $label already present"
    return 0
  fi
  echo "[+] $label <- $url"
  mkdir -p "$out" "$TMP/$label"
  if ! curl -fSL --retry 3 --connect-timeout 20 -o "$TMP/$label/libc.deb" "$url"; then
    echo "[!] download failed for $label" >&2
    return 1
  fi
  dpkg-deb -x "$TMP/$label/libc.deb" "$TMP/$label/root"
  local libc ld
  libc="$(find "$TMP/$label/root" -path '*/libc.so.6' | head -1)"
  ld="$(find "$TMP/$label/root" -name 'ld-linux-x86-64.so.2' | head -1)"
  if [[ -z "$libc" || -z "$ld" ]]; then
    echo "[!] missing libc/ld in package for $label" >&2
    return 1
  fi
  cp -f "$libc" "$out/libc.so.6"
  cp -f "$ld" "$out/ld-linux-x86-64.so.2"
  chmod +x "$out/libc.so.6" "$out/ld-linux-x86-64.so.2"
  echo "[+] $label ready"
}

fetch_debian_from_docker() {
  local label="debian12-glibc236"
  local out="$DEST/$label"
  if [[ -f "$out/libc.so.6" && -f "$out/ld-linux-x86-64.so.2" ]]; then
    echo "[=] $label already present"
    return 0
  fi
  if ! command -v docker >/dev/null 2>&1; then
    echo "[!] docker unavailable; skipping $label" >&2
    return 0
  fi
  local image="ctf-hunter-solver:latest"
  if ! docker image inspect "$image" >/dev/null 2>&1; then
    echo "[!] $image not built; skipping $label" >&2
    return 0
  fi
  echo "[+] $label <- $image"
  mkdir -p "$out"
  local cid
  cid="$(docker create "$image")"
  docker cp "$cid:/lib/x86_64-linux-gnu/libc.so.6" "$out/libc.so.6" >/dev/null
  docker cp "$cid:/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2" "$out/ld-linux-x86-64.so.2" >/dev/null
  docker rm -f "$cid" >/dev/null
  chmod +x "$out/libc.so.6" "$out/ld-linux-x86-64.so.2"
  echo "[+] $label ready"
}

declare -A URLS=(
  ["ubuntu24.04-glibc239"]="https://launchpad.net/ubuntu/+archive/primary/+files/libc6_2.39-0ubuntu8.9_amd64.deb"
  ["ubuntu25.04-glibc241"]="https://launchpad.net/ubuntu/+archive/primary/+files/libc6_2.41-6ubuntu1.2_amd64.deb"
  ["ubuntu25.10-glibc242"]="https://launchpad.net/ubuntu/+archive/primary/+files/libc6_2.42-0ubuntu3.1_amd64.deb"
  ["ubuntu26.04-glibc243"]="https://launchpad.net/ubuntu/+archive/primary/+files/libc6_2.43-2ubuntu2.7_amd64.deb"
)

if [[ ${#LABELS[@]} -eq 0 ]]; then
  LABELS=(ubuntu24.04-glibc239 ubuntu25.04-glibc241 ubuntu25.10-glibc242 ubuntu26.04-glibc243 debian12-glibc236)
fi

status=0
for label in "${LABELS[@]}"; do
  if [[ "$label" == "debian12-glibc236" || "$label" == "debian12" ]]; then
    fetch_debian_from_docker || status=1
  elif [[ -n "${URLS[$label]:-}" ]]; then
    fetch_ubuntu "$label" "${URLS[$label]}" || status=1
  else
    echo "[!] unknown label: $label" >&2
    status=1
  fi
done
echo "[*] matrix: $DEST"
exit "$status"
