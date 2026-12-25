# Nordlandtrilogie unter Linux

Es gibt zwei Wege. Beide brauchen die eigenen deutschen Spiele, Spieldaten liegen nirgends bei.

## 1. Startfenster für alle drei Spiele

`Nordlandtrilogie_Linux.tar.gz` unter [Releases](https://github.com/MeowMuhMuhCow/nordlandtrilogie/releases) herunterladen und entpacken, dann `Nordlandtrilogie_starten.sh` starten. Es muss nichts installiert werden. Näheres steht in der `LIESMICH.txt` im Paket.

Wer nur ein Spiel möchte, nimmt das einzelne Paket (`DSA1_…`, `DSA2_…` oder `DSA3_….tar.gz`) am selben Ort.

## 2. Einrichten mit eigenen CDs

`nordland_einrichten.py` stammt von Obi-Wahn aus dem Crystals-DSA-Forum und ist für alle, die statt der GOG-Fassung die alten CDs oder CD-Abbilder (CUE/BIN) haben. Vielen Dank dafür!

```
python3 nordland_einrichten.py
```

Das Skript fragt nach den Ordnern. Schneller geht es, wenn man ihm sagt, wo es suchen soll:

```
python3 nordland_einrichten.py --suche /pfad/zu/meinen/spielen
```

Es prüft die Versionen, kopiert die Spiele in einen neuen Ordner, wandelt CD-Daten und Musik um und holt auf Wunsch die Linux-Pakete von hier. Die Originale werden nur gelesen, und bei einem zweiten Lauf bleiben Spielstände erhalten.

**Das brauchst du:** Python 3.9 oder neuer, `ffmpeg` mit libvorbis und ein Ziel mit Linux-Dateisystem (zum Beispiel ext4). Alle Optionen zeigt `python3 nordland_einrichten.py --hilfe`.

Sternenschweif hat zwei CDs. Die Titel der zweiten liegen nach dem Einrichten in `MUSIC/CD2`.

**Ohne Umwandeln** geht es bei der Musik auch: Alle drei Linux-Fassungen lesen sie mit `--cue="/pfad/Spiel.cue"` direkt aus dem Abbild.
