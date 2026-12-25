#!/usr/bin/env bash
# Baut den Starter für Linux aus dem Quelltext in src/. Ergebnis: build/NORDLANDTRILOGIE
# Nötig: g++ und SDL2 mit Entwicklerdateien, zum Beispiel
#   Fedora: sudo dnf install gcc-c++ SDL2-devel      Debian/Ubuntu: sudo apt install g++ libsdl2-dev
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
CXX="${CXX:-g++}"
command -v "$CXX" >/dev/null || { echo "Es fehlt der C++-Compiler (g++)." >&2; exit 1; }
if [[ -z "${SDL_SCHALTER:-}" ]]; then
    if command -v pkg-config >/dev/null && pkg-config --exists sdl2; then
        SDL_SCHALTER="$(pkg-config --cflags --libs sdl2)"
    elif command -v sdl2-config >/dev/null; then
        SDL_SCHALTER="$(sdl2-config --cflags --libs)"
    else
        echo "Es fehlen die Entwicklerdateien von SDL2 (libsdl2-dev oder SDL2-devel)." >&2; exit 1
    fi
fi
mkdir -p build
# shellcheck disable=SC2086
"$CXX" -std=gnu++11 -O2 -s -o build/NORDLANDTRILOGIE src/starter_main.cpp src/starter_system_linux.cpp $SDL_SCHALTER -ldl
echo "Fertig: $PWD/build/NORDLANDTRILOGIE"
