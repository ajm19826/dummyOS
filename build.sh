#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v lb >/dev/null 2>&1; then
  echo "live-build is not installed. Install with: sudo apt-get update && sudo apt-get install live-build"
  exit 1
fi

# Ensure the custom source tree is included in the live image
rm -rf config/includes.chroot/usr/local/share/dummyos
mkdir -p config/includes.chroot/usr/local/share/dummyos
cp -a src/* config/includes.chroot/usr/local/share/dummyos/
chmod +x config/includes.chroot/usr/local/share/dummyos/*.py
chmod +x config/includes.chroot/usr/local/bin/*

# Configure a Ubuntu-based live ISO for a diagnostic environment.
# The config directory contains package-lists and filesystem overlays.

sudo lb clean --purge
sudo lb config \
  --mode ubuntu \
  --distribution noble \
  --architectures amd64 \
  --binary-images iso-hybrid \
  --archive-areas "main universe multiverse" \
  --bootappend-live "boot=live components quiet splash" \
  --apt-indices true \
  --apt-recommends false \
  --mirror-bootstrap "http://archive.ubuntu.com/ubuntu/" \
  --mirror-chroot "http://archive.ubuntu.com/ubuntu/" \
  --mirror-binary "http://archive.ubuntu.com/ubuntu/"

sudo lb build
