# selber_bauen.ps1 - Baut den Nordlandtrilogie-Starter (NORDLANDTRILOGIE.EXE)
# direkt aus dem C/C++-Quelltext in src\, komplett OHNE Python.
#
# Angelehnt an Nativ\selber_bauen.ps1 aus dem Repository schicksalsklinge, die
# Compiler-Schalter entsprechen bauen_starter.py. Aufruf ueber SELBER_BAUEN.bat.
# Laedt nichts herunter: Fehlt der Compiler, steht am Ende, woher man ihn bekommt.

param(
    [string]$Compiler = "",   # optional: bin-Ordner des MinGW-Compilers
    [switch]$OhnePause
)

$ErrorActionPreference = "Stop"
$StarterDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

function Beenden([int]$Code) {
    if (-not $OhnePause) {
        Write-Host ""
        Read-Host "Eingabetaste zum Schliessen" | Out-Null
    }
    exit $Code
}

# Baut zur Probe ein winziges 32-Bit-Programm. "gcc -m32 -dumpmachine" reicht
# nicht: Das gelingt auch mit Compilern, denen die 32-Bit-Bibliotheken fehlen.
function Test-Mingw32([string]$BinDir) {
    if (-not $BinDir) { return $false }
    foreach ($exe in "gcc.exe", "g++.exe", "windres.exe") {
        if (-not (Test-Path -LiteralPath "$BinDir\$exe")) { return $false }
    }
    $AlterPath = $env:PATH
    $ErrorActionPreference = "Continue"
    try {
        $env:PATH = "$BinDir;$env:PATH"
        & "$BinDir\g++.exe" -m32 -static build/obj/probe.cpp -o build/obj/probe.exe 2>&1 | Out-Null
        return ($LASTEXITCODE -eq 0)
    } catch {
        return $false
    } finally {
        $env:PATH = $AlterPath
    }
}

function Invoke-Schritt([string]$Was, [string]$Programm, [string[]]$Argumente) {
    Write-Host "  $Was"
    & $Programm $Argumente
    if ($LASTEXITCODE -ne 0) { throw "$Was ist fehlgeschlagen (Meldungen siehe oben)." }
}

try {
    Write-Host "Nordlandtrilogie-Starter selber bauen" -ForegroundColor Cyan
    Write-Host ""

    # Ab hier nur relative Pfade, damit Leerzeichen und Umlaute im Ordnernamen nicht stoeren
    Set-Location -LiteralPath $StarterDir
    New-Item -ItemType Directory -Force -Path "build\obj" | Out-Null
    Set-Content -Path "build\obj\probe.cpp" -Encoding Ascii -Value "#include <string>", "int main() { return (int)std::string().size(); }"

    # 1. 32-Bit-faehigen MinGW-Compiler suchen
    if ($Compiler) {
        $Kandidaten = @($Compiler)
    } else {
        $Kandidaten = @($env:STARTER_MINGW_BIN)
        $Kandidaten += @(Get-Command gcc.exe -All -ErrorAction SilentlyContinue | ForEach-Object { Split-Path -Parent $_.Path })
        $Kandidaten += @(
            "$StarterDir\Compiler\w64devkit\bin",
            "C:\w64devkit\bin",
            "C:\msys64\mingw32\bin",
            "C:\mingw32\bin",
            "C:\TDM-GCC-32\bin",
            "C:\TDM-GCC-64\bin",
            "C:\Program Files (x86)\Embarcadero\Dev-Cpp\TDM-GCC-64\bin",
            "C:\Program Files\Embarcadero\Dev-Cpp\TDM-GCC-64\bin"
        )
    }
    $MingwBin = $Kandidaten | Where-Object { Test-Mingw32 $_ } | Select-Object -First 1

    if (-not $MingwBin) {
        Write-Host "Es fehlt noch ein C++-Compiler, der 32-Bit-Programme bauen kann (MinGW)." -ForegroundColor Yellow
        Write-Host ""
        Write-Host "So bekommst du einen (kostenlos, ohne Installation):"
        Write-Host "  1. https://github.com/skeeto/w64devkit/releases oeffnen und die Datei"
        Write-Host "     w64devkit-x86-...exe herunterladen."
        Write-Host "  2. Datei starten und in diesen Ordner entpacken:"
        Write-Host "     $StarterDir\Compiler"
        Write-Host "     Danach muss es dort w64devkit\bin\g++.exe geben."
        Write-Host "  3. SELBER_BAUEN.bat noch einmal starten."
        Write-Host ""
        Write-Host "Dev-C++ (TDM-GCC) und MSYS2 (mingw32) gehen auch. Liegt der Compiler woanders:"
        Write-Host "  SELBER_BAUEN.bat -Compiler ""D:\Ordner\bin"""
        Beenden 1
    }
    Write-Host "Compiler: $MingwBin" -ForegroundColor Green
    $env:PATH = "$MingwBin;$env:PATH"

    # 2. Uebersetzen und linken (Schalter wie in bauen_starter.py, dazu -static,
    #    damit die EXE bei keinem der Compiler zusaetzliche DLLs braucht)
    Invoke-Schritt "SDL2-Provider uebersetzen" "$MingwBin\gcc.exe" @(
        "-m32", "-std=gnu99", "-O2", "-fno-ident", "-Isrc",
        "-c", "src/sdl2_win32_provider.c", "-o", "build/obj/sdl2_win32_provider.o")
    Invoke-Schritt "Starter-Hauptprogramm uebersetzen" "$MingwBin\g++.exe" @(
        "-m32", "-std=gnu++11", "-O2", "-fno-ident", "-Isrc",
        "-c", "src/starter_main.cpp", "-o", "build/obj/starter_main.o")
    Invoke-Schritt "Symbol uebersetzen" "cmd.exe" @(
        "/c", "windres.exe",   # ohne Ordner: windres vertraegt keine Leerzeichen im eigenen Pfad
        "-F", "pe-i386", "-Isrc", "src/starter_icon.rc", "-O", "coff", "-o", "build/obj/starter_icon.res")
    Invoke-Schritt "NORDLANDTRILOGIE.EXE linken" "$MingwBin\g++.exe" @(
        "-m32", "-mwindows", "-static", "-O2", "-s", "-fno-ident", "-o", "build/obj/NORDLANDTRILOGIE.EXE",
        "build/obj/starter_main.o", "build/obj/sdl2_win32_provider.o", "build/obj/starter_icon.res",
        "-lgdi32", "-luser32", "-lshell32", "-lole32", "-lwinmm", "-lcomdlg32")

    try {
        Copy-Item "build\obj\NORDLANDTRILOGIE.EXE" "build\NORDLANDTRILOGIE.EXE" -Force
    } catch {
        throw "build\NORDLANDTRILOGIE.EXE laesst sich nicht ersetzen. Laeuft der Starter noch?"
    }

    Write-Host ""
    Write-Host "Fertig: $StarterDir\build\NORDLANDTRILOGIE.EXE" -ForegroundColor Green
    Write-Host "Das ist das Startfenster. Die drei Spiele sind eigene Programme und im fertigen Gesamtpaket enthalten:"
    Write-Host "https://github.com/MeowMuhMuhCow/nordlandtrilogie/releases"
} catch {
    Write-Host ""
    Write-Host "FEHLER: $($_.Exception.Message)" -ForegroundColor Red
    Beenden 1
}
Beenden 0
