#!/usr/bin/env bash
# ps5-nexus-loader — Versioned Build Script
#
# Usage:
#   ./build_release.sh              # download pre-built pldmgr.elf (default)
#   ./build_release.sh -d           # same as above
#   ./build_release.sh --download-deps
#   ./build_release.sh -b           # build pldmgr from source (uses pldmgr's own Docker)
#   MANAGER_SOURCE_DIR=/path/to/PS5-Nexus-Manager ./build_release.sh --build-deps
set -euo pipefail
cd "$(dirname "$0")"

# -----------------------------------------------------------------------
# Parse flags
# -----------------------------------------------------------------------
DEP_ACTION="download"  # default

while [[ "$#" -gt 0 ]]; do
    case "$1" in
        --build-deps|-b)    DEP_ACTION="build" ;;
        --download-deps|-d) DEP_ACTION="download" ;;
        *) echo "Unknown parameter: $1"; exit 1 ;;
    esac
    shift
done

# -----------------------------------------------------------------------
# Extract version from include/autoloader.h
# -----------------------------------------------------------------------
VERSION=$(grep '#define AUTOLOADER_VERSION' include/autoloader.h \
    | awk '{print $3}' | tr -d '"' | tr -d '\r')

if [ -z "$VERSION" ]; then
    echo "Error: Could not find AUTOLOADER_VERSION in include/autoloader.h"
    exit 1
fi

# -----------------------------------------------------------------------
# Compute short commit hash (or DEV_<timestamp> if working tree is dirty)
# -----------------------------------------------------------------------
if git diff --quiet 2>/dev/null && git diff --cached --quiet 2>/dev/null; then
    SHORT_HASH=$(git rev-parse --short HEAD 2>/dev/null || echo "unknown")
else
    SHORT_HASH="DEV_$(date -u +"%Y%m%d_%H%M%S")"
fi

OUTPUT_ELF="ps5-nexus-loader-v${VERSION}.elf"
IMAGE_NAME="ps5-nexus-loader-sdk"

echo "=== PS5 Nexus Loader v${VERSION} (${SHORT_HASH}) ==="

# -----------------------------------------------------------------------
# Step 1: Obtain pldmgr.elf
# -----------------------------------------------------------------------
# Both build paths target the same explicit Manager version.
MANAGER_VERSION="1.0.0"
if [ "$DEP_ACTION" = "build" ]; then
    SOURCE_DIR="${MANAGER_SOURCE_DIR:-}"
    if [ -z "$SOURCE_DIR" ] || [ ! -f "$SOURCE_DIR/build_release.sh" ]; then
        echo "Set MANAGER_SOURCE_DIR to a checkout of PS5-Nexus-Manager v${MANAGER_VERSION}."
        exit 1
    fi
    SOURCE_DIR="$(cd "$SOURCE_DIR" && pwd)"
    SOURCE_VERSION=$(sed -n 's/^#define MENU_VERSION "\([^"]*\)"/\1/p' "$SOURCE_DIR/include/pldmgr.h")
    if [ "$SOURCE_VERSION" != "$MANAGER_VERSION" ]; then
        echo "Expected Manager $MANAGER_VERSION, found $SOURCE_VERSION"; exit 1
    fi
    (cd "$SOURCE_DIR" && bash ./build_release.sh)
    python3 tools/fetch_manager.py --local "$SOURCE_DIR/ps5-nexus-manager-v${MANAGER_VERSION}.elf"
else
    python3 tools/fetch_manager.py
fi

# -----------------------------------------------------------------------
# Step 2: Build / verify the Docker image
# -----------------------------------------------------------------------
echo "[2/3] Checking Docker image (${IMAGE_NAME})..."

if [[ "$(docker images -q "$IMAGE_NAME" 2>/dev/null)" == "" ]]; then
    echo "      Image not found. Building (this may take a few minutes)..."
    docker build -t "$IMAGE_NAME" -f Dockerfile.sdk .
    echo "      Docker image built."
else
    echo "      Docker image already present."
fi

# -----------------------------------------------------------------------
# Step 3: Build autoloader.elf inside Docker
# -----------------------------------------------------------------------
echo "[3/3] Building autoloader.elf via Docker..."
docker run --rm -v "$(pwd)":/src -w /src "$IMAGE_NAME" make clean all

# -----------------------------------------------------------------------
# Rename to versioned output
# -----------------------------------------------------------------------
if [ ! -f "autoloader.elf" ]; then
    echo "Error: autoloader.elf not found after build."
    exit 1
fi

mv autoloader.elf "$OUTPUT_ELF"
echo ""
echo "=== Build complete! ==="
echo "    Output: $OUTPUT_ELF"
