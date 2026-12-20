#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."

# Download Whisper model weights into the host cache (not into the image).
CACHE="${WHISPER_CACHE:-$HOME/.cache/ctf-hunter-mcp/whisper}"
mkdir -p "$CACHE"
docker run --rm -v "$CACHE:/opt/whisper" ctf-hunter-solver:audio \
    fetch-whisper-models --dest /opt/whisper "$@"
