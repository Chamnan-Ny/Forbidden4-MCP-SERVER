#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
exec docker build -t ctf-hunter-browser:latest docker/browser
