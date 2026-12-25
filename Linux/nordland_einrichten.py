#!/usr/bin/env python3
# von Obi-Wahn (Crystals-DSA-Forum), GPL 3
"""Richtet die Nordlandtrilogie fuer die nativen Linux-Ports von MeowMuhMuhCow ein.

Gedacht fuer alle, die statt der GOG-Fassung noch die alten CDs bzw. CD-Abbilder (CUE/BIN) haben. Das Skript
  - prueft, ob die Programmdatei die passende Version hat,
  - kopiert die installierten Spiele in einen neuen Ordner (z. B. auf eine SD-Karte fuers Steam Deck),
  - wandelt die CD-Daten von Teil 2 und 3 so um, dass die Ports sie lesen koennen,
  - wandelt die CD-Musik in OGG um,
  - laedt auf Wunsch die Linux-Pakete der Ports von GitHub und entpackt sie dazu.

Die Originale werden nur gelesen. Ein zweiter Lauf ist ungefaehrlich: Vorhandene Spieldateien und Spielstaende
im Ziel bleiben unveraendert, nur die Dateien der Ports werden erneuert.

EINFACHSTER AUFRUF (fragt alles ab):
  python3 nordland_einrichten.py

MIT SUCHE (schlaegt gefundene Spiele und Abbilder vor):
  python3 nordland_einrichten.py --suche /pfad/zu/meinen/spielen

ALLES VORGEBEN: per Option oder Umgebungsvariable (Option geht vor)
  Option        Variable            Bedeutung
  --suche       NORDLAND_SUCHE      Ordner, in dem gesucht werden soll
  --ziel        NORDLAND_ZIEL       Zielordner
  --pakete      NORDLAND_PAKETE     Ordner mit den Linux-Paketen (DSA1_*.tar.gz usw.) oder das Wort "laden":
                                    die aktuellen Pakete von GitHub holen
  --spiel1      NORDLAND_SPIEL1     Schicksalsklinge: Ordner mit SCHICKM.EXE
  --cue1        NORDLAND_CUE1       Schicksalsklinge: CUE-Datei
  --spiel2      NORDLAND_SPIEL2     Sternenschweif: Ordner mit SCHWEIF.EXE
  --cue2        NORDLAND_CUE2       Sternenschweif: CUE-Datei (bei zwei CDs die von CD 1)
  --cue2b       NORDLAND_CUE2B      Sternenschweif: CUE-Datei von CD 2, falls vorhanden
  --spiel3      NORDLAND_SPIEL3     Schatten ueber Riva: Ordner mit RIVA.EXE
  --cue3        NORDLAND_CUE3       Schatten ueber Riva: CUE-Datei
  --qualitaet   NORDLAND_QUALITAET  OGG-Qualitaet 0 bis 10 (Vorgabe 6)
  --ja                              nichts fragen, jeweils den ersten Vorschlag nehmen, Fehlendes auslassen
  --neu                             Musik und CD-Abbilder im Ziel neu erzeugen (z. B. nach falscher CUE-Datei)
Ein "-" als Wert laesst das Spiel, die CUE-Datei oder die Pakete aus.

Ins Internet geht das Skript nur mit "laden", und zwar nur zu GitHub. Geladene Pakete liegen danach unter
~/.cache/nordland_einrichten und werden nur neu geholt, wenn es eine andere Fassung gibt.

Voraussetzungen: Linux, Python 3.9 oder neuer, ffmpeg mit libvorbis. Das Ziel braucht ein Linux-Dateisystem
(z. B. ext4). Ohne Gewaehr.
"""
import argparse
import fnmatch
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tarfile
import urllib.error
import urllib.request
from pathlib import Path

SEKTOR = 2352
RELEASES = "https://api.github.com/repos/MeowMuhMuhCow/nordlandtrilogie/releases?per_page=100"
DOWNLOADS = "https://github.com/MeowMuhMuhCow/"
SPIELE = [
    dict(nr=1, name="Die Schicksalsklinge", ordner="Schicksalsklinge", exe="SCHICKM.EXE",
         md5="4ce035f95ead01a8b2553b4487544e5d", abbild=None, paket="DSA1_*.tar.gz", port="release",
         titel=15, hinweis=r"dsa.?1|schick|blade"),
    dict(nr=2, name="Sternenschweif", ordner="Sternenschweif", exe="SCHWEIF.EXE",
         md5="da3b59ce86a82e4b8bb14d36ed37d4d0", abbild="gamea.gog", paket="DSA2_*.tar.gz", port="release",
         titel=22, hinweis=r"dsa.?2|schweif|trail"),
    dict(nr=3, name="Schatten ueber Riva", ordner="Riva", exe="RIVA.EXE",
         md5="fb8f5fc3ba5454c7344c17aaf362de35", abbild="game.gog", paket="DSA3_*.tar.gz", port="port",
         titel=13, hinweis=r"dsa.?3|riva"),
]
CD2 = r"(cd|dis[ck]).{0,2}(2|b)(?!\d)"  # Dateiname der zweiten Sternenschweif-CD
hinweise = []


def abbruch(text):
    sys.exit(f"\nFEHLER: {text}")


def hinweis(text):
    print(f"  ! {text}")
    hinweise.append(text)


def pfad(text):
    """Pfad aus einer Eingabe; Anfuehrungszeichen (Ziehen und Ablegen) und ~ sind erlaubt."""
    return Path(text.strip().strip("'\"")).expanduser().resolve()


def finde(ordner, name):
    """Datei oder Ordner ohne Ruecksicht auf Gross- und Kleinschreibung."""
    if ordner.is_dir():
        for p in ordner.iterdir():
            if p.name.lower() == name.lower():
                return p
    return None


def hat_version(ordner, spiel):
    exe = finde(ordner, spiel["exe"])
    return bool(exe and exe.is_file() and hashlib.md5(exe.read_bytes()).hexdigest() == spiel["md5"])


def suche(basis):
    """Sucht passende Spielordner und CUE-Dateien."""
    ordner, cues = {1: [], 2: [], 3: []}, []
    for wurzel, _, dateien in os.walk(basis):
        namen = {d.lower() for d in dateien}
        for spiel in SPIELE:
            if spiel["exe"].lower() in namen and hat_version(Path(wurzel), spiel):
                ordner[spiel["nr"]].append(Path(wurzel))
        cues += [Path(wurzel) / d for d in dateien if d.lower().endswith(".cue")]
    return ordner, sorted(cues)


def letzter_titel(cue):
    """Nummer des letzten Titels; verraet, ob es die vollstaendige Original-CD ist."""
    nummern = re.findall(r"^\s*TRACK\s+(\d+)", cue.read_text(encoding="latin-1"), re.I | re.M)
    return int(nummern[-1]) if nummern else 0


def lies_cue(cue):
    """Liefert (BIN-Datei, [(Nummer, Typ, Startsektor)])."""
    dateien, titel, nr, typ = [], [], None, None
    for zeile in cue.read_text(encoding="latin-1").splitlines():
        if m := re.match(r'\s*FILE\s+(?:"([^"]+)"|(\S+))\s+(\S+)', zeile, re.I):
            dateien.append(m[1] or m[2])
            if m[3].upper() != "BINARY":
                abbruch(f"{cue.name}: Nur BIN-Abbilder werden unterstuetzt, nicht {m[3]}.")
        elif m := re.match(r"\s*TRACK\s+(\d+)\s+(\S+)", zeile, re.I):
            nr, typ = int(m[1]), m[2].upper()
        elif (m := re.match(r"\s*INDEX\s+01\s+(\d+):(\d+):(\d+)", zeile, re.I)) and nr:
            titel.append((nr, typ, (int(m[1]) * 60 + int(m[2])) * 75 + int(m[3])))
    if len(dateien) != 1:
        abbruch(f"{cue.name}: Es wird genau eine BIN-Datei erwartet, gefunden: {len(dateien)}.")
    if not titel or titel[0][1] not in ("MODE1/2352", "MODE2/2352") or any(t[1] != "AUDIO" for t in titel[1:]):
        abbruch(f"{cue.name}: Erwartet wird eine Datenspur (MODE1/2352 oder MODE2/2352), danach nur Musik.")
    bin_datei = finde(cue.parent, Path(dateien[0].replace("\\", "/")).name)
    if not bin_datei:
        abbruch(f"{cue.name}: Die Datei {dateien[0]} liegt nicht neben der CUE-Datei.")
    if bin_datei.stat().st_size % SEKTOR:
        abbruch(f"{bin_datei.name}: Die Groesse passt nicht zu 2352 Bytes je Sektor.")
    return bin_datei, titel


def kopiere_baum(von, nach):
    neu = 0
    for ordner, _, dateien in os.walk(von):
        ziel = nach / Path(ordner).relative_to(von)
        ziel.mkdir(parents=True, exist_ok=True)
        vorhanden = {p.name.lower() for p in ziel.iterdir()}
        for name in dateien:
            if name.lower() not in vorhanden:
                kopiere_datei(Path(ordner) / name, ziel / name)
                neu += 1
    return neu


def kopiere_datei(von, nach):
    teil = nach.with_name(nach.name + ".teil")
    shutil.copyfile(von, teil)
    st = von.stat()
    os.utime(teil, (st.st_atime, st.st_mtime))
    os.replace(teil, nach)


def lies_verzeichnis(f, versatz, lba, groesse):
    """Liefert die Rohsaetze eines ISO9660-Verzeichnisses als [(Name, Satz)]."""
    saetze = []
    for s in range((groesse + 2047) // 2048):
        f.seek((lba + s) * SEKTOR + versatz)
        daten, p = f.read(2048), 0
        while p < len(daten) and daten[p]:
            satz = daten[p:p + daten[p]]
            saetze.append((satz[33:33 + satz[32]], satz))
            p += daten[p]
    return saetze


def ort(satz):
    """Startsektor und Groesse aus einem Verzeichnissatz."""
    return struct.unpack_from("<I", satz, 2)[0], struct.unpack_from("<I", satz, 10)[0]


def ist_ordner(satz):
    return bool(satz[25] & 2)


def zaehle_dateien(f, versatz, lba, groesse, tiefe=0):
    anzahl = 0
    for name, satz in lies_verzeichnis(f, versatz, lba, groesse):
        if name in (b"\0", b"\1"):
            continue
        if not ist_ordner(satz):
            anzahl += 1
        elif tiefe < 8:
            anzahl += zaehle_dateien(f, versatz, *ort(satz), tiefe + 1)
    return anzahl


def schreibe_abbild(bin_datei, titel, ziel):
    """Schreibt die Datenspur so, dass die Ports sie lesen (Nutzdaten ab Byte 24 je 2352er-Sektor).

    Bei MODE1 stehen die Nutzdaten ab Byte 16.
    """
    kopf = 16 if titel[0][1].startswith("MODE1") else 24
    sektoren = titel[1][2] if len(titel) > 1 else bin_datei.stat().st_size // SEKTOR
    with open(bin_datei, "rb") as f:
        f.seek(16 * SEKTOR + kopf)
        pvd = f.read(2048)
        if pvd[1:6] != b"CD001":
            abbruch(f"{bin_datei}: kein CD-Dateisystem gefunden.")
        wurzel = ort(pvd[156:190])
        anzahl = zaehle_dateien(f, kopf, *wurzel)
        print(f"  CD-Abbild: {anzahl} Dateien")
        if ziel.name == "gamea.gog" and not any(n.upper() == b"DATA" for n, _ in lies_verzeichnis(f, kopf, *wurzel)):
            hinweis("Auf der CD gibt es keinen Ordner DATA. Ist es die richtige CD?")
        if ziel.exists() and ziel.stat().st_size == sektoren * SEKTOR:
            print(f"  {ziel.name} ist schon da")
        else:
            teil = ziel.with_name(ziel.name + ".teil")
            f.seek(0)
            with open(teil, "wb") as aus:
                rest = sektoren
                while rest:
                    n = min(rest, 4096)
                    block = f.read(n * SEKTOR)
                    if len(block) != n * SEKTOR:
                        abbruch(f"{bin_datei} ist kuerzer als in der CUE-Datei angegeben.")
                    neu = bytearray(len(block))
                    for o in range(0, len(block), SEKTOR):
                        neu[o:o + 15] = block[o:o + 15]
                        neu[o + 15] = 2
                        neu[o + 24:o + 2072] = block[o + kopf:o + kopf + 2048]
                    aus.write(neu)
                    rest -= n
            os.replace(teil, ziel)
            print(f"  {ziel.name} geschrieben")


def wandle_musik(bin_datei, titel, ziel, qualitaet):
    ziel.mkdir(parents=True, exist_ok=True)
    gesamt = bin_datei.stat().st_size // SEKTOR
    vorhanden = {p.name.lower() for p in ziel.iterdir()}
    for i, (nr, _, start) in enumerate(titel[1:], 1):
        ende = titel[i + 1][2] if i + 1 < len(titel) else gesamt
        name = f"Track{nr:02d}.ogg"
        if name.lower() in vorhanden:
            continue
        print(f"  Musik: {name} ({(ende - start) // 4500}:{(ende - start) // 75 % 60:02d})", flush=True)
        teil = ziel / (name + ".teil")
        prozess = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "44100", "-ac", "2", "-i", "pipe:0",
             "-c:a", "libvorbis", "-q:a", str(qualitaet), "-f", "ogg", str(teil)], stdin=subprocess.PIPE)
        try:
            with open(bin_datei, "rb") as f:
                f.seek(start * SEKTOR)
                rest = (ende - start) * SEKTOR
                while rest > 0 and (block := f.read(min(rest, 1 << 20))):
                    prozess.stdin.write(block)
                    rest -= len(block)
            prozess.stdin.close()
        except BrokenPipeError:
            pass
        if prozess.wait() != 0:
            abbruch(f"ffmpeg konnte {name} nicht erzeugen.")
        os.replace(teil, ziel / name)


def entpacke(paket, ziel, ordner):
    """DSA1/DSA2 bringen release/ mit, Riva hat keinen Oberordner."""
    with tarfile.open(paket) as tar:
        wurzel = {n.name.removeprefix("./").split("/")[0] for n in tar} - {"", "."}
        nach = ziel if wurzel == {ordner} else ziel / ordner
        nach.mkdir(exist_ok=True)
        if hasattr(tarfile, "data_filter"):
            tar.extractall(nach, filter="data")
        else:
            tar.extractall(nach)
    print(f"  {paket.name} nach {ziel.name}/{ordner} entpackt")


def oeffne(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nordland_einrichten"}),
                                  timeout=30)


def finde_downloads(spiele):
    """Fragt GitHub nach dem neuesten Linux-Paket je Spiel: {Nummer: Angaben zur Datei}."""
    print("\nFrage GitHub nach den aktuellen Paketen ...")
    try:
        with oeffne(RELEASES) as antwort:
            releases = json.load(antwort)
        dateien = [d for rel in releases if not rel.get("draft") for d in rel["assets"]]
        gefunden = {}
        for spiel in spiele:
            passend = [d for d in dateien if fnmatch.fnmatch(d["name"], spiel["paket"]) and "linux" in d["name"].lower()
                       and d["browser_download_url"].startswith(DOWNLOADS) and "/" not in d["name"]]
            if not passend:
                abbruch(f"{spiel['name']}: Auf GitHub gibt es gerade kein Linux-Paket.")
            gefunden[spiel["nr"]] = max(passend, key=lambda d: d["updated_at"])
        return gefunden
    except (urllib.error.URLError, OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        abbruch(f"GitHub ist nicht erreichbar oder antwortet unerwartet ({e}).\n"
                "Du kannst die Pakete auch selbst herunterladen und ihren Ordner mit --pakete angeben.")


def ist_vollstaendig(datei, angaben):
    if not datei.is_file() or datei.stat().st_size != angaben["size"]:
        return False
    art, _, soll = (angaben.get("digest") or "").partition(":")
    return art != "sha256" or hashlib.sha256(datei.read_bytes()).hexdigest() == soll


def lade(angaben):
    """Laedt ein Paket und prueft Groesse und Pruefsumme."""
    ablage = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "nordland_einrichten"
    ablage.mkdir(parents=True, exist_ok=True)
    datei = ablage / angaben["name"]
    if ist_vollstaendig(datei, angaben):
        print(f"  {datei.name} ist schon aktuell")
        return datei
    print(f"  Lade {datei.name} ({angaben['size'] / 1e6:.0f} MB) ...", flush=True)
    teil = datei.with_name(datei.name + ".teil")
    try:
        with oeffne(angaben["browser_download_url"]) as quelle, open(teil, "wb") as aus:
            shutil.copyfileobj(quelle, aus)
    except (urllib.error.URLError, OSError) as e:
        teil.unlink(missing_ok=True)
        abbruch(f"{datei.name} liess sich nicht herunterladen ({e}).")
    if not ist_vollstaendig(teil, angaben):
        teil.unlink()
        abbruch(f"{datei.name} kam beschaedigt an (Groesse oder Pruefsumme falsch). Bitte noch einmal versuchen.")
    os.replace(teil, datei)
    return datei


class Eingabe:
    """Holt jeden Wert aus Option, Variable, Suche oder Abfrage."""

    def __init__(self, optionen):
        self.opt = optionen
        self.fragen = not optionen.ja and sys.stdin.isatty()

    def hole(self, name, frage, vorschlaege=(), pruefe=None, info=None, woerter=()):
        fest = getattr(self.opt, name) or os.environ.get("NORDLAND_" + name.upper())
        if fest:
            if fest.strip() == "-":
                return None
            if fest.strip().lower() in woerter:
                return fest.strip().lower()
            wert = pfad(fest)
            if pruefe and (fehler := pruefe(wert)):
                abbruch(f"--{name}: {fehler}")
            return wert
        if not self.fragen:
            if len(vorschlaege) > 1:
                print(f"--{name}: {len(vorschlaege)} Treffer, nehme {vorschlaege[0]}")
            return vorschlaege[0] if vorschlaege else None
        print(f"\n{frage}")
        for i, v in enumerate(vorschlaege, 1):
            print(f"  [{i}] {v}" + (f"  ({info(v)})" if info else ""))
        while True:
            zusatz = "Enter = 1, Nummer oder Pfad, - = auslassen" if vorschlaege else "Pfad, Enter = auslassen"
            try:
                antwort = input(f"  ({zusatz}): ").strip()
            except EOFError:
                abbruch("Eingabe beendet.")
            if not antwort:
                return vorschlaege[0] if vorschlaege else None
            if antwort == "-":
                return None
            if antwort.isdigit() and 1 <= int(antwort) <= len(vorschlaege):
                return vorschlaege[int(antwort) - 1]
            if antwort.lower() in woerter:
                return antwort.lower()
            wert = pfad(antwort)
            fehler = pruefe(wert) if pruefe else None
            if not fehler:
                return wert
            print(f"  {fehler}")


def ist_ordner_da(p):
    return None if p.is_dir() else f"Der Ordner {p} existiert nicht."


def ist_datei_da(p):
    return None if p.is_file() else f"Die Datei {p} existiert nicht."


def pruefe_spiel(spiel):
    def pruefe(p):
        if not finde(p, spiel["exe"]):
            return f"In {p} liegt keine {spiel['exe']}."
        if not hat_version(p, spiel):
            return f"{spiel['exe']} hat eine andere Version, als der Port braucht (MD5 {spiel['md5']})."
        return None
    return pruefe


def pruefe_ffmpeg():
    if not shutil.which("ffmpeg"):
        abbruch("ffmpeg fehlt. Bitte ueber die Paketverwaltung installieren.")
    kodierer = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
    if "libvorbis" not in kodierer:
        abbruch("Dieses ffmpeg kann kein Ogg Vorbis (libvorbis) schreiben.")


def plane(ein):
    """Sammelt alle Angaben, bevor etwas geschrieben wird."""
    basis = ein.hole("suche", "In welchem Ordner soll nach Spielen und CUE-Dateien gesucht werden?",
                     pruefe=ist_ordner_da)
    ordner, cues = {1: [], 2: [], 3: []}, []
    if basis:
        print(f"\nSuche in {basis} ...")
        ordner, cues = suche(basis)
    auftraege = []
    for spiel in SPIELE:
        nr = spiel["nr"]
        von = ein.hole(f"spiel{nr}", f"{spiel['name']}: Ordner mit {spiel['exe']}?", ordner[nr], pruefe_spiel(spiel))
        if not von:
            continue
        passend = [c for c in cues if re.search(spiel["hinweis"], c.name, re.I)]
        zweite = [c for c in passend if nr == 2 and re.search(CD2, c.name, re.I)]
        # Vollstaendige CDs zuerst vorschlagen
        passend = sorted((c for c in passend if c not in zweite), key=lambda c: letzter_titel(c) != spiel["titel"])
        frage = f"{spiel['name']}: CUE-Datei der CD? Vollstaendig sind {spiel['titel']} Spuren."
        cue = ein.hole(f"cue{nr}", frage, passend, ist_datei_da, lambda c: f"{letzter_titel(c)} Spuren")
        bin_datei, titel = lies_cue(cue) if cue else (None, [])
        cue_b, bin_b, titel_b = None, None, []
        if nr == 2 and cue:
            cue_b = ein.hole("cue2b", f"{spiel['name']}: CUE-Datei von CD 2, falls vorhanden?", zweite, ist_datei_da)
            if cue_b:
                bin_b, titel_b = lies_cue(cue_b)
        auftraege.append(dict(spiel=spiel, von=von, cue=cue, bin=bin_datei, titel=titel, paket=None, download=None,
                              cue_b=cue_b, bin_b=bin_b, titel_b=titel_b))
    if not auftraege:
        abbruch("Kein Spiel angegeben oder gefunden.")

    ziel = ein.hole("ziel", "In welchen Ordner sollen die fertigen Spiele?")
    if not ziel:
        abbruch("Es fehlt ein Zielordner (--ziel).")
    for a in auftraege:
        a["nach"] = ziel / a["spiel"]["ordner"]
        if a["von"] == a["nach"] or a["von"] in a["nach"].parents or a["nach"] in a["von"].parents:
            abbruch(f"Ziel {a['nach']} und Quelle {a['von']} duerfen nicht ineinander liegen.")

    pakete = ein.hole("pakete", 'Linux-Pakete der Ports: "laden" holt sie von GitHub. Oder den Ordner angeben, in dem '
                      "sie liegen.", pruefe=ist_ordner_da, woerter=("laden",))
    if pakete == "laden":
        downloads = finde_downloads([a["spiel"] for a in auftraege])
        for a in auftraege:
            a["download"] = downloads[a["spiel"]["nr"]]
    elif pakete:
        for a in auftraege:
            treffer = sorted(pakete.glob(a["spiel"]["paket"]), key=lambda p: p.stat().st_mtime)
            if not treffer:
                abbruch(f"Kein Paket {a['spiel']['paket']} in {pakete}.")
            a["paket"] = treffer[-1]
    return ziel, auftraege


def entferne_altes(nach, spiel):
    """Loescht nur Dateien, die dieses Skript selbst erzeugt."""
    musik = finde(nach, "MUSIC") or nach / "MUSIC"
    alt = [p for o in (musik, musik / "CD2") for p in o.glob("*") if re.fullmatch(r"Track\d\d\.ogg", p.name)]
    alt += [nach / n for n in ("gamea.gog", "gameb.gog", "game.gog") if spiel["abbild"] and (nach / n).is_file()]
    for p in alt:
        p.unlink()
    print(f"  {len(alt)} alte Musik- und Abbilddateien im Ziel geloescht")


def richte_ein(a, qualitaet, neu):
    spiel, nach = a["spiel"], a["nach"]
    print(f"\n== {spiel['name']}")
    if neu and a["cue"] and nach.is_dir():
        entferne_altes(nach, spiel)
    print(f"  {kopiere_baum(a['von'], nach)} Spieldateien kopiert")

    if spiel["abbild"] and not finde(a["von"], spiel["abbild"]):
        if a["cue"]:
            schreibe_abbild(a["bin"], a["titel"], nach / spiel["abbild"])
            if a["cue_b"]:
                schreibe_abbild(a["bin_b"], a["titel_b"], nach / "gameb.gog")
            cfg = finde(nach, "PATH.CFG")
            if spiel["nr"] == 2 and cfg and cfg.read_bytes()[:1].upper() in (b"A", b"B", b"C"):
                # Unter C: sucht der Port nur im Spielordner, nicht im CD-Abbild
                cfg.write_bytes(b"D" + cfg.read_bytes()[1:])
                print("  PATH.CFG (Kopie) auf CD-Laufwerk D gestellt")
        else:
            hinweis(f"{spiel['name']}: ohne CUE-Datei fehlen eventuell Daten von der CD.")
    if a["cue"] and a["titel"][-1][0] != spiel["titel"]:
        hinweis(f"{spiel['name']}: Die CD hat {a['titel'][-1][0]} statt {spiel['titel']} Spuren. Musik kann fehlen "
                "oder an der falschen Stelle spielen. Besser ist ein Abbild der Original-CD.")
    if len(a["titel"]) > 1:
        wandle_musik(a["bin"], a["titel"], finde(nach, "MUSIC") or nach / "MUSIC", qualitaet)
    if len(a["titel_b"]) > 1:
        # Gleiche Nummer ist auf CD 2 meist ein anderer Titel, der Port sucht ihn in MUSIC/CD2
        wandle_musik(a["bin_b"], a["titel_b"], (finde(nach, "MUSIC") or nach / "MUSIC") / "CD2", qualitaet)

    if a["paket"]:
        entpacke(a["paket"], nach, spiel["port"])
    if spiel["nr"] == 3 and (nach / spiel["port"]).is_dir():
        # Rivas Startskript sucht die Spieldaten in port/Original
        link = nach / spiel["port"] / "Original"
        if not link.is_symlink() and not link.exists():
            try:
                link.symlink_to("..")
            except OSError:
                hinweis("Das Ziel kann keine Links (FAT/exFAT?). Riva findet seine Spieldaten so nicht. "
                        "Bitte ein Linux-Dateisystem wie ext4 verwenden.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                 usage="%(prog)s [Optionen]", add_help=False)
    ap.add_argument("-h", "--help", "--hilfe", action="help", help=argparse.SUPPRESS)
    for name in ("suche", "ziel", "pakete", "spiel1", "cue1", "spiel2", "cue2", "cue2b", "spiel3", "cue3", "qualitaet"):
        ap.add_argument(f"--{name}", help=argparse.SUPPRESS)
    ap.add_argument("--ja", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--neu", action="store_true", help=argparse.SUPPRESS)
    optionen = ap.parse_args()
    try:
        qualitaet = float(optionen.qualitaet or os.environ.get("NORDLAND_QUALITAET") or 6)
    except ValueError:
        qualitaet = -1
    if not 0 <= qualitaet <= 10:
        abbruch("--qualitaet muss eine Zahl von 0 bis 10 sein.")

    ein = Eingabe(optionen)
    ziel, auftraege = plane(ein)
    if any(len(a["titel"]) > 1 for a in auftraege):
        pruefe_ffmpeg()

    print("\nZusammenfassung")
    for a in auftraege:
        port = a["paket"] or (f"{a['download']['browser_download_url']} ({a['download']['updated_at'][:10]})"
                              if a["download"] else "-")
        print(f"  {a['spiel']['name']}\n    Spiel: {a['von']}\n    CD:    {a['cue'] or '-'}"
              + (f"\n    CD 2:  {a['cue_b']}" if a["cue_b"] else "") +
              f"\n    Port:  {port}\n    Ziel:  {a['nach']}")
    if ein.fragen and input("\nSo ausfuehren? [j/N]: ").strip().lower() not in ("j", "ja"):
        sys.exit("Abgebrochen, es wurde nichts geschrieben.")

    try:
        ziel.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        abbruch(f"Der Zielordner {ziel} laesst sich nicht anlegen ({e.strerror}).\n"
                "Ist die SD-Karte bzw. das Laufwerk eingehaengt, und darfst du dort schreiben?")
    if not os.access(ziel, os.W_OK):
        abbruch(f"In {ziel} darfst du nicht schreiben.")
    if shutil.disk_usage(ziel).free < 700_000_000 * len(auftraege):
        hinweis("Auf dem Ziel ist wenig Platz frei, das kann knapp werden.")
    if any(a["download"] for a in auftraege):
        print("\n== Pakete")
        for a in auftraege:
            a["paket"] = lade(a["download"])
    for a in auftraege:
        richte_ein(a, qualitaet, optionen.neu)
    os.sync()
    print("\nFertig." + (" Bitte beachten:" if hinweise else ""))
    for h in hinweise:
        print(f"  - {h}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nAbgebrochen. Ein erneuter Lauf macht weiter.")
    except OSError as e:
        abbruch(f"{e.strerror}: {e.filename or ''}\nNach dem Beheben einfach noch einmal starten.")
