#!/usr/bin/env bash
# Startet den Starter der Nordlandtrilogie mit den mitgelieferten Bibliotheken.
# NORDLAND_SYSTEM_GLIBC=1 nimmt stattdessen die C-Bibliothek des Systems (mindestens glibc 2.43).
set -euo pipefail
ORDNER="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"
LIB="$ORDNER/_starter/lib"
LADER="$LIB/glibc/ld-linux-x86-64.so.2"
export SDL_VIDEO_X11_WMCLASS="Nordlandtrilogie" SDL_VIDEO_WAYLAND_WMCLASS="Nordlandtrilogie"
if [[ "${NORDLAND_SYSTEM_GLIBC:-0}" != 1 && -f "$LADER" ]]; then
    [[ -x "$LADER" ]] || chmod +x "$LADER" 2>/dev/null || true
    exec "$LADER" --library-path "$LIB/glibc:$LIB" "$ORDNER/NORDLANDTRILOGIE" "$@"
fi
export LD_LIBRARY_PATH="$LIB${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec "$ORDNER/NORDLANDTRILOGIE" "$@"
