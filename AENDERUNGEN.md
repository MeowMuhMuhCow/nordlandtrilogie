# Nordlandtrilogie – Änderungen am Paket und am Starter

Hier steht, was sich am Gesamtpaket und am gemeinsamen Starter `NORDLANDTRILOGIE.EXE` geändert hat. Die Fehlerbehebungen der einzelnen Spiele stehen ausführlich in deren Änderungslisten:

- Die Schicksalsklinge: https://github.com/MeowMuhMuhCow/schicksalsklinge/blob/main/BUGFIXES.md
- Sternenschweif: https://github.com/MeowMuhMuhCow/sternenschweif/blob/main/BUGFIXES.md
- Schatten über Riva: https://github.com/MeowMuhMuhCow/riva/blob/main/BUGFIXES.md

Welche Fassung du gerade hast, zeigt der Starter oben neben dem Titel („Starter 1.7“) und auf jeder Spielkarte hinter dem Erscheinungsjahr („Fanpatch v1.5x“). Ein Klick auf „Fanpatch vX.Y“ öffnet den gesamten Verlauf und alle Fehlerkorrekturen direkt im Starter.

## 01.01.2027 – Sternenschweif 1.12, Windows 1.4, Linux 1.0.6

Beim Laden bleiben die Blickrichtung im Dungeon und die Rastdaten erhalten. Nach dem Ladebefehl im Reisekampf endet die alte Reise sofort. Auch die Antworten zur Mühle, die Pelzwände und das Portal der Zwergenbinge sind korrigiert. Nur in der DOS-Testfassung liegt die Schwelle für den Überfallwurf mit und ohne Wache bei 100. Esc beendet auch die zusätzlichen Filmszenen.

## 31.12.2026 – Aktualisierung aller drei Spiele

- Schicksalsklinge 1.5y, Windows 1.11, Linux 1.0.10
- Sternenschweif 1.11, Windows 1.3, Linux 1.0.5
- Riva 1.0, Windows 1.1, Linux 1.0.3
- Alle Pakete enthalten die GPL v3. Der Starter bleibt bei 1.7.

## 31.12.2026 – Sternenschweif 1.10 und Die Schicksalsklinge 1.5x

Danke an Andrean für die Hinweise und Tests und an gitrys für die Tippfehler.

- **Sternenschweif nativ 1.2, Linux 1.0.4 und Browser:** Diese Fassungen haben bisher falsch gewürfelt, in allen Stufen. Ein W20 zeigte zum Beispiel nie 3, 7, 11, 15 oder 19. Jetzt fällt jede Zahl wie unter DOS. Manche Dungeonkämpfe blieben deshalb beim Start stehen, auch das ist behoben. Die DOS-Fassung war nie betroffen, vorhandene Spielstände laden weiter.
- Sternenschweif, Fanpatch v1.10: 16 neue Korrekturen, zum Beispiel Zauber auf das hintere Feld großer Gegner, der Kobold in der Binge und Umkehren kurz vor dem Ziel. Der Probenlog nennt bei Dungeonkämpfen Dungeon, Feld und Gegner. 60 von 254 Korrekturen sind bestätigt, 105 nicht gezielt prüfbar, 89 offen.
- Die Schicksalsklinge, Fanpatch v1.5x, nativ 1.10 und Linux 1.0.9: 81 Tippfehler in den Spieltexten sind berichtigt. Im Endkampf führt „Verlassen / Laden“ in ALLES sofort zur Auswahl des Spielstands. 281 von 316 Korrekturen sind bestätigt, 30 nicht gezielt prüfbar, fünf offen.
- Der Starter und Schatten über Riva sind unverändert.

## 28.12.2026 – Sternenschweif, Fanpatch v1.9, nativ 1.1 und Linux 1.0.3

Danke an Andrean für die Hinweise und Tests.

- Sternenschweif: Beim Stufenanstieg wählt man ab WICHTIG nach einem gelungenen Nahkampftalent selbst zwischen Attacke und Parade. Im Original stieg immer nur die Attacke. Das automatische Steigern gleicht den niedrigeren Wert an.
- Der Probenlog zeigt beim Schlachtfeldfieber auch die Ansteckung nach dem Kampf, den Beginn der Wirkung und die Genesung.
- Andrean hat 48 von 237 Korrekturen bestätigt. 101 sind nicht gezielt prüfbar, 88 offen.
- Der Starter, Die Schicksalsklinge und Schatten über Riva sind unverändert.

## 27.12.2026 – Die Schicksalsklinge nativ 1.9, Linux 1.0.8 und Browser

Danke an kurisuke und gitrys für die Hinweise und an Henne und alle Mitwirkenden von Bright-Eyes für den Quelltext der Heldenerschaffung.

- Die Schicksalsklinge: Die Heldenerschaffung würfelt in der nativen Fassung und im Browser jetzt wie das Original. Bisher waren mit „Neue Werte“ gewürfelte Helden dort etwas zu gut, und jede Zaubersteigerung gelang. Die DOS-Fassung war nie betroffen. Vorhandene Helden und Spielstände laden weiter.
- Die Schicksalsklinge im Browser: Die Gruppe läuft jetzt auch mit W, A, S und D.
- Der Quelltext der Browserfassungen aller drei Spiele liegt jetzt in den Repositories im Ordner `Browser`.
- Die DOS-Fassung bleibt bei 1.5w. Der Starter, Sternenschweif und Schatten über Riva sind unverändert.

## 26.12.2026 – Starter 1.7.1 für Linux

Danke an Obi-Wahn: Er hat alle drei Spiele, den Starter und das Einrichtungsskript auf Fedora und auf dem Steam Deck getestet. Beides hier kommt von ihm.

- In der Übersicht gibt es jetzt den Knopf „Beenden (Esc)“. Im Spielmodus des Steam Decks hat das Fenster kein X.
- In den Einstellungen der Schicksalsklinge steht jetzt der richtige Ordner der Spielstände: `Schicksalsklinge/Nativ/Spielstaende`. An den Spielständen selbst hat sich nichts geändert.
- Der Starter für Windows bleibt bei 1.7, die Spiele sind unverändert.
- In `LIESMICH.md` und `README.md` stimmt jetzt die Übersicht, wo die Spielstände liegen.

## 25.12.2026 – Starter 1.7 für Linux, Die Schicksalsklinge 1.5w und nativ 1.8, Linux 1.0.7 und 1.0.2

Vielen Dank an Obi-Wahn für die genauen Berichte unter Linux, die Tests mit eigenen CDs und das Einrichtungsskript. Danke auch an gitrys für zwei Pull Requests zur Schicksalsklinge.

- Den Starter gibt es jetzt auch für Linux. Das Paket `Nordlandtrilogie_Linux.tar.gz` enthält ihn mit allen drei Spielen. Entpacken und `Nordlandtrilogie_starten.sh` starten, installieren muss man nichts. Unter Windows sieht der Starter aus wie bisher.
- Linux, alle drei Spiele: Geht das Bild über die Grafikkarte nicht, wechselt das Spiel selbst auf Software oder auf X11. Vorher blieb das Fenster schwarz oder das Spiel stürzte ab.
- Schatten über Riva: Unter Linux springt der Mauszeiger nicht mehr weg.
- Sternenschweif und Schatten über Riva spielen CD-Musik jetzt auch direkt aus dem eigenen CD-Image (`.cue` und `.bin` im Spielordner). Das gilt für Windows und Linux.
- Sternenschweif: Titel der zweiten CD kommen von der zweiten CD oder aus `MUSIC/CD2`. Bisher lief dort ein falscher Titel der ersten CD.
- Die Schicksalsklinge: neun Textfehler berichtigt. In der nativen Fassung bleibt das Spiel beim Musikwechsel nicht mehr stehen.
- Neu im Repo: `Linux/nordland_einrichten.py` von Obi-Wahn richtet alle drei Spiele aus eigenen CD-Images ein.
- `SELBER_BAUEN.bat` kommt jetzt mit einem Compiler zurecht, der in einem Ordner mit Leerzeichen liegt.
- Die Schicksalsklinge: 276 von 314 Korrekturen sind im Spiel bestätigt, 30 nicht gezielt prüfbar, acht offen.

## 24.12.2026 – Die Schicksalsklinge 1.5v, nativ 1.7, Linux 1.0.6 und Starter 1.6

- Schiffsmusik: Liegt `TRACK16.WAV` oder die unveränderte ZIP des Schiffsmusik-Patches von NRS neben dem Starter oder im Ordner des Spiels, läuft auf Schiffsreisen ab WICHTIG das eigene Stück. Das gilt für die Windows-Fassung, für DOSBox und beim Auswählen des Spielordners im Browser. Die Musik ist nicht im Paket.
- Gaukler und Zwerge haben in der nativen Heldenerschaffung wieder dieselben Mindestwerte wie unter DOS. Danke an kurisuke auf GitHub.
- Der Mauszeiger der nativen Fassung hält am Bildrand an und reagiert beim Umkehren sofort. Danke an dsrys (auf GitHub gitrys).
- 275 von 314 Korrekturen sind im Spiel bestätigt, 30 nicht gezielt prüfbar, neun offen.

## 24.12.2026 – Die Schicksalsklinge 1.5u, nativ 1.6 und Linux 1.0.5

- WICHTIG und ALLES wenden SCHICK.DAT.ndp jetzt automatisch an. ORIGINAL verwendet die eigene Datei unverändert.
- Nr. 3 und 333 sind offen für den Spieltest. Nr. 161 war ein Portierungsfehler. 275 von 313 bestätigt, 30 nicht gezielt prüfbar, acht offen.
- Das Starterprogramm bleibt bei 1.5.

## 22.12.2026 – Die Schicksalsklinge 1.5t, nativ 1.5 und Linux 1.0.4

- Ab WICHTIG stehen alle Helden auf eigenen Feldern und verbrauchte Kukriswaffen werden auch bei vollem Gepäck ersetzt.
- ALLES korrigiert die Lebensenergie des Lindwurms, den Kräuterplatz am Hjaldorval, Garzlokhs Kampfruf und den Speerwurf.
- In der nativen Fassung und im Browser hat der Bildschirmpuffer jetzt 65.536 Byte. Danke an Ralf1108 auf GitHub für fünf Pull Requests.
- 276 von 312 Korrekturen sind im Spiel bestätigt, 30 nicht gezielt prüfbar. Die sechs neuen sind offen. Der Starter bleibt bei 1.5.

## 22.12.2026 – Starter 1.5: scharfe Schrift in jeder Fenstergröße

- Der Starter zeichnet Schrift und Linien jetzt in der tatsächlichen Fenstergröße und bleibt beim Vergrößern scharf.
- Das Fenster behält beim Ziehen an Kanten und Ecken sein Seitenverhältnis. Nur im maximierten Fenster bleibt neben dem Inhalt Hintergrund frei.
- Die kleinste Fenstergröße ist 832×518 (80 %), weil die Schrift darunter zu klein zum Lesen wird.
- Ohne Eingabe zeichnet der Starter nur noch viermal statt bis zu 60 Mal pro Sekunde neu. Bei Maus, Tastatur und Ziehen am Fenster reagiert er weiterhin sofort.
- Der Starter lässt sich unter Windows jetzt per Doppelklick auf `SELBER_BAUEN.bat` aus dem Quelltext bauen.
- Beides stammt von gitrys (Pull Requests #1 und #2 auf GitHub). Vielen Dank!

## 21.12.2026 – Die Schicksalsklinge nativ 1.4, Starter 1.4 und Linux-Paket 1.0.3

- Unter „Nativ · Musik“ öffnet „CUE wählen …“ das eigene CD-Image. Für jedes Stück gilt die Reihenfolge OGG, CUE/BIN, Synth. Die Audiospuren 02 und 03 liefern den Ton zum Vorspann.
- General MIDI spielt mit eigenem 120-Hz-Takt. Der Synth hält die notierten Tonlängen ein und lässt das lange Haltepedal weg. Das verhindert den störenden Nachklang in Thorwal.
- Danke an Wetzer für den Hinweis im Forum. Die DOS-Fassung bleibt bei 1.5s.

## 21.12.2026 – Die Schicksalsklinge nativ 1.3, Starter 1.3 und Linux-Paket 1.0.2

- Fehlt die OGG-Musik, spielt der Synth die Musik aus den Spieldaten. F10 wechselt auch unter Windows während des Spiels die Musikquelle. Die Titelleiste zeigt die aktive Quelle.
- Über das Zahnrad der Schicksalsklinge lässt sich die Musik voreinstellen. Zur Wahl stehen CD-Audio / OGG, Synth / GM und Aus. Unter Linux öffnet `--optionen` dieselben Einstellungen im Terminal.
- Zusätzlich zu den Pfeiltasten gehen W und S vor und zurück. A und D drehen die Gruppe. Das gilt nur in Stadt und Dungeon. Der Haken „WSAD zum Bewegen“ schaltet die Tasten ab.
- Die Spiellogik bleibt auf Fanpatch v1.5s. Danke an Wetzer für den Test mit der CD-Fassung.

## 20.12.2026 – Sternenschweif, Fanpatch v1.8

- Speerwürfe verwenden in ALLES Wurfwaffen. Eigenschaften seid gelesen funktioniert ab WICHTIG auf beiden Feldern verbündeter Kreaturen.
- Der Probenlog zeigt die verteilten Kampf-AP. Nur TEST maximiert die gewürfelte Gegnerzahl bei Zufallskämpfen.
- Andrean hat 44 von 236 Korrekturen bestätigt. 100 sind nicht gezielt prüfbar, 92 offen, darunter der Teiltest zu Nr. 191.

## 19.12.2026 – Sternenschweif, Fanpatch v1.7

- Blitz dich find und Spurlos mit Probe in ALLES. Aufstieg nach Typwechsel nachgebessert.
- Das Probenlog zeigt Zufallswürfe auch ohne Treffer, feste Kampfnummern und die Wirkung von Gegnerzaubern. TEST erleichtert die Balsam-Prüfung.
- Sternenschweif hat 38 von 235 Bestätigungen, 93 nicht gezielt prüfbare und 104 offene Fälle. Schicksalsklinge v1.5s bleibt unverändert im Spiel. 276 bestätigt, 30 nicht gezielt prüfbar, keiner mehr offen.

## 16.12.2026 – Sternenschweif, Fanpatch v1.6

- Shurinknollengift bei erneuter Einnahme, Selbstziele und Blaue Keuche in ALLES. Warenauswahl und Gardianum nachgebessert.
- Das Probenlog zeigt Wegnummer, Dungeon oder Ebene und angeforderten Kampfklang. TEST erleichtert die Prüfung hoher Treffer.
- Sternenschweif hat 29 von 233 Bestätigungen. Bei Schicksalsklinge v1.5s sind es 275 von 306, bei 263 nur der Ablauf.

## 12.12.2026 – Die Schicksalsklinge, Fanpatch v1.5s

- **Lagerwachen mit ESC abbrechen:** die vorige Einteilung bleibt erhalten, auch nach einer oder zwei schon gewählten Wachen (Nr. 459, ALLES).
- **Harikas Geschenk:** bis zu drei eigene Schleichen-Steigerungsversuche je lebendem Gruppenheld, Ende nach einem Erfolg oder ab Wert 18 (Nr. 460, ALLES).
- **Teststand berichtigt:** 271 von 306 Korrekturen von Andrean bestätigt, 35 offen; 458, 45, 216 und 425 neu bestätigt, 196 zurückgenommen.
- **Linux-Pakete aller drei Spiele 1.0.1:** alle Bibliotheken dabei; Schicksalsklinge mit der neuen Spiellogik 1.5s.

## 12.12.2026 – Die Schicksalsklinge und Sternenschweif, Linux-Pakete 1.0.1

- **Linux ohne Zusatzpakete:** `DSA1_Schicksalsklinge_Linux_x86_64.tar.gz` und `DSA2_Sternenschweif_Linux_x86.tar.gz` bringen jetzt alle Bibliotheken mit (SDL2, X11, Wayland, PulseAudio, ALSA und eine eigene C-Bibliothek). Bisher startete das Sternenschweif-Paket auf keinem normalen Linux (es verwies auf einen Ordner des Bausystems), das Schicksalsklinge-Paket nur, wenn rund 18 Bibliotheken und eine C-Bibliothek ab glibc 2.38 installiert waren.
- **Frisch aus dem veröffentlichten Quelltext gebaut** (Repos schicksalsklinge und sternenschweif, Ordner `Nativ`, Anleitung `BAUEN_LINUX.md`); Spielinhalt, Fehlerbehebungen, Windows-Paket und Spielstände unverändert

## 12.12.2026 – Schatten über Riva, Linux-Paket 1.0.1

- **Linux ohne Zusatzpakete:** `DSA3_Riva_Linux_x86.tar.gz` bringt jetzt alle Bibliotheken mit (SDL2, X11, Wayland, PulseAudio, ALSA und eine eigene 32-Bit-C-Bibliothek); es müssen keine 32-Bit-Pakete installiert werden. Version 1.0 startete ohne rund 20 installierte 32-Bit-Pakete nicht.
- **Absturz in der Kanalisation behoben (nur Linux):** Beim Betreten der Kanalisation stürzte die Linux-Fassung in der 3D-Beleuchtung ab; Ursache war ein Fehler im Quelltext, den der Windows-Compiler zufällig überdeckt.
- **Frisch aus dem veröffentlichten Quelltext gebaut** (Repo riva, Ordner `Nativ/Linux`); Windows-Paket und Spielstände unverändert

## 11.12.2026 – Sternenschweif, Fanpatch v1.5

- **Prüfanleitungen:** „So prüfst du es“ bei jeder der 230 Korrekturen und ein Teststand (4 von Andrean im Spiel getestet, 119 prüfbar und offen, 107 nicht gezielt prüfbar) – für die Testrunde von Andrean im Crystals-Forum
- **Probenlog wie in der Schicksalsklinge:** zusätzlich Treffer mit Schaden, Zauberschaden mit Feuerbann und Gardianum, Gegnerzauber, Gegenschlag und Patzerfolge, Lager, Reisebegegnungen, Krankheiten, Regeneration, Göttergunst, Fallen und Stürze (würfelgleich mit dem Original)
- **Listen und Testfassung:** Talente, Zauber, Gegenstände und Kämpfe im Repo; Testfassung `SCHWEIF_TEST_CHANCEN` für seltene Ereignisse (nur DOS)
- **Neu behoben:** Spielmodus „Fortgeschritten“ geht beim Import einer Schicksalsklinge-Gruppe nicht mehr verloren (Nr. 379), Umschalttaste schluckt bei Namenseingaben keinen Buchstaben mehr (Nr. 380, Komfort), Pelz abfackeln in der Zwergenbinge (Nr. 381); berichtigt: 131, 165, 197, 120, 15

## 11.12.2026 – Die Schicksalsklinge, Fanpatch v1.5r

- **Abschluss der Testrunde:** Andrean hat die Schicksalsklinge mit der Bugfix-Fassung durchgespielt und 268 der 304 Korrekturen im Spiel getestet (vielen Dank!); die übrigen prüfbaren haben wir selbst nachgestellt, 29 sind im Spiel nicht gezielt prüfbar – der Endstand steht in der Änderungsliste
- **Verlassene Mine in Prem:** Die einsturzgefährdete Decke stürzt jetzt auch bei einem einzelnen Helden ein (Nr. 458, gemeldet von Andrean)
- **Testhilfen & Prüfhinweise:** Testtruhe mit langen Gegenstandsnamen in der Testfassung (Nr. 216, Vorschlag von Andrean), genauere „So prüfst du es“-Hinweise zu Nr. 9, 28, 45, 133 und 425

## 05.12.2026 – Die Schicksalsklinge, Fanpatch v1.5q

- **Probenlog:** zeigt jetzt jede Änderung der Göttergunst mit Gott, altem und neuem Wert und Anlass (Nr. 70 prüfbar), den täglichen Krankheitsverlauf (Schaden, Ansteckung, Verschlimmerung, Dauer, Genesung; Nr. 266) und den freien Gegenschlag nach einem Patzer (Nr. 31) (Wunsch von Andrean)
- **Blaue Keuche:** Der Dauerschaden am Genesungstag tötet nicht mehr kurz vor der Meldung „Krankheit überwunden“ (Nr. 456, gemeldet von Andrean)
- **Stufenanstieg:** Nicht magiebegabte Helden werden nach einem Typwechsel bei der Erschaffung nicht mehr nach Zaubersteigerungen gefragt (Nr. 457, gemeldet von Andrean)
- **Prüfhinweise:** berichtigt u. a. zu Nr. 64, 187 und 263

## 02.12.2026 – Die Schicksalsklinge, Fanpatch v1.5p

- **Erdrutsch Ottarje–Orvil:** Tote und versteinerte Helden zählen bei der Prüfung auf Seil und Strickleiter nicht mehr mit; das Probenlog nennt zusätzlich den Trägerplatz (Nr. 158, gemeldet von Andrean)
- **Zeitgeber beim Entlassen eines Helden:** Laufende Eigenschafts- und Talent-Zeitgeber werden beim Entlassen im Tempel oder beim Weggang eines NSCs sofort zurückgenommen, damit kein Abzug dauerhaft hängenbleibt (Nr. 453, gemeldet von Andrean)
- **Illusionswand:** Nach Öffnen des Inventars, Speichern oder Laden auf einer Illusionswand bleibt die 3D-Ansicht trotz Lichtquelle nicht mehr schwarz (Nr. 454, gemeldet von Andrean, auch im Fanpatch von NRS 2016)
- **Böser Blick im Kampf:** Ein verhexter Held kommt im Kampf wieder zum Zug (Nr. 455, gemeldet von Andrean)
- **Tollwut und Sanftmut:** Wählt man einen Helden ohne ausreichenden Sanftmut-Wert, erscheint die Spielmeldung und das Auswahlmenü bleibt offen statt sofortigem Tobsuchtsanfall (Nr. 212, gemeldet von Andrean)
- **Testhilfen & Prüfhinweise:** Zusätzliche Prüfhilfen in `BLADEM_TEST_CHANCEN_STARTEN.bat` (Druide/Priester in Zwingfeste `DTHO05`, Olimone bei Meile 1) sowie berichtigte „So prüfst du es“-Hinweise (Dank an Andrean und Lippens die Ente)

## 29.11.2026 – Die Schicksalsklinge, Fanpatch v1.5o

- **Feuerbann gegen den Ignifaxius eigener Helden:** Bisher halbierte Feuerbann nur den Ignifaxius von Gegnern; ein Held, der einen anderen Helden trifft, richtete vollen Schaden an (Nr. 213, gemeldet von Andrean)
- **Schule der Hellsicht und Totenschiff-Fluch:** Die Akademie erkennt und bricht jetzt auch den Fluch der Truhe im Totenschiff, die Eigenschaften steigen wieder (Nr. 450, gemeldet von Andrean, Hinweis von Zurgrimm und siebenstreich, wie im Fanpatch von NRS)
- **Totenschiff:** Das Fenster beim Goldschlüssel aus der Rätseltruhe erscheint (Nr. 96), die Falltür ins 3. Unterdeck schiebt die Gruppe nicht mehr ein Feld zur Seite (Nr. 452) – beides gemeldet von Andrean
- **Zwergenfeste:** Die verschütteten Gänge stürzen nach Spielzeit ein statt je nach Rechnertempo auf einmal oder gar nicht (Nr. 120, gemeldet von Andrean)
- **Hjalsingor:** Nach der Seereise von Overthorn landet man am Hafen (Nr. 139); **„Gruppen vereinen“** ist nach einer Reise nicht mehr fälschlich aktiv (Nr. 451) – beides gemeldet von Andrean
- **Probenlog:** Schaden jedes Nah- und Fernkampftreffers mit Waffe, Wurf, KK und Zuschlägen, dazu Tür einschlagen, Erdrutsch und Krakenmolch (Wunsch von Andrean)
- **Testhilfen** in den DOS-Ordnern: Testfassung mit häufigeren Straßenhändlern und Treborn Kolberg (`BLADEM_TEST_CHANCEN_STARTEN.bat`, nach `PATCHEN.bat`), Werkzeug `Spielstand_ansehen`, Prüfstart für Nr. 308

## 26.11.2026 – Die Schicksalsklinge, Fanpatch v1.5n, und Sternenschweif, Fanpatch v1.4

- **Axxeleratus nach einem fliehenden Gegner:** Nach dem Warten bei der zweiten Aktion (Nr. 379) wiederholte „Alte Optionen“ in der nächsten Runde dieses Warten, und die zweite Aktion kam mit allen Bewegungspunkten als Menü. Das lag an der Änderung aus 1.5k und ist behoben (Nr. 379, gemeldet von Andrean)
- **„Alte Optionen“ verbraucht die Bewegungspunkte** wie die gewählte Aktion; mit Axxeleratus wird die zweite Aktion danach wieder automatisch wiederholt (Nr. 448)
- **Zauber auf sich selbst:** 17 Zauber, die nicht auf den Zaubernden wirken (z. B. Blitz dich find, Ignifaxius), werden schon bei der Zielwahl mit Meldung abgewiesen, statt nach der Zauberprobe die Runde zu kosten (Nr. 449, gemeldet von Andrean)
- **Probenlog: Schaden durch Zauber:** eine Zeile für jeden Schaden durch einen Helden- oder Gegnerzauber, mit Feuerbann und Gardianum, z. B. „Ignifaxius (Magier) auf ARBOSH: 10 SP, Feuerbann halbiert (−5) → 5 SP am Ziel“ (Wunsch von Andrean)
- **Neu: Original mit Probenlog** für die Schicksalsklinge und für Sternenschweif: das Spiel ganz ohne Fehlerbehebungen, nur mit Probenlog, würfelgleich mit dem Original. In den DOS-Ordnern `BLADEM_ORIGINAL_MIT_PROBENLOG_STARTEN.bat` bzw. `SCHWEIF_ORIGINAL_MIT_PROBENLOG_STARTEN.bat` (nach `PATCHEN.bat`). Im Starter bleibt das Probenlog bei „Original“ abgedimmt (Wunsch von Andrean)

## 25.11.2026 (abends) – Die Schicksalsklinge, Fanpatch v1.5m

- **Tempelseiten wieder richtig:** In 1.5l erschienen in Sichtweite eines Tempels mehrere schmale Tempelbilder nebeneinander; beim Abschalten von Nr. 438 blieb die Breite der Tempelseite ungesetzt (Nr. 439, gemeldet von Andrean)
- **Leerer Wasserschlauch am Fass:** Ein leerer Schlauch zählte am Wasserfass wie ein halbvoller und kostete nur 1 statt 2 Einheiten (Nr. 447, gemeldet von Andrean)
- **Zauber auf einen Toten:** Ein Zauber auf einen gefallenen Gegner oder Helden kostete die Runde, ein Angriff wird dagegen abgewiesen. Jetzt kommt auch beim Zaubern dieselbe Meldung, außer bei Skelettarius (Nr. 446, gemeldet von Andrean)
- **Probenlog:** neue Zeilen für die Regeneration im Schlaf, für Wundfieber nach misslungener Wundheilung und für das Treffen mit Olvir oder Treborn Kolberg auf Reisen (2 % je Reisetag, erst ab dem 4. Monat der Queste); die Würfe laufen genau wie bisher

## 25.11.2026 (später) – Die Schicksalsklinge, Fanpatch v1.5l

- **Hauswände links wieder wie im Original:** Attic hat jede Seitenwand nur für die rechte Straßenseite gezeichnet. Das Umdrehen für die linke Seite (seit 1.5b, ab 1.5k auch die Wand direkt neben der Gruppe) sah im Spiel schlechter aus als das Original – Hausecken am falschen Ende, Häuser wirkten zu tief, Balken wellig. Darum zurückgenommen (Nr. 438 und 443, auf Wunsch von MooMoo). Die Tempelseiten (Nr. 439) bleiben

## 25.11.2026 – Die Schicksalsklinge, Fanpatch v1.5k

- **Heilungszauber im Kampf wählbar:** Balsam Salabunde, Hexenspeichel, Klarum Purum und Tiere besprechen sind laut Zaubertabelle auch im Kampf erlaubt, die Gruppe Heilung ließ sich im Kampf aber nicht öffnen (Nr. 444)
- **„Alte Optionen“ ohne Munition:** Statt die Kampfrunde zu verlieren, kommt die Meldung und man wählt neu, wie bei der normalen Zielwahl (Nr. 445)
- **Axxeleratus: zweiter Angriff nur, wenn das Ziel erreichbar ist:** Sonst wartet der Held, statt gegen weggelaufene Gegner oder durch blockierende Figuren hindurch anzugreifen (Nr. 379)
- **Hauswand direkt neben der Gruppe auf der linken Straßenseite richtig herum:** Bei Haus 1 kommt im Vorbeigehen jetzt erst das Bootsgerüst, dann der Schornstein (Nr. 443) (in 1.5l zurückgenommen)

## 24.11.2026 – Die Schicksalsklinge, Fanpatch v1.5j

- **Stürze in Fallgruben und Falltüren im Probenlog:** Je gestürztem Held schreibt das Probenlog eine Zeile mit dem Wurf auf die Zahl der Stürzenden (W Gruppengröße), der Zahl der Gestürzten und dem Schaden (stürzt im Dunkeln die ganze Gruppe, ohne Wurf)
- **Art der Zufallsbegegnung auf Landreisen im Probenlog:** Zeigt Landschaftstyp, W100 für die Begegnung, welche Begegnung es wurde (z. B. Kampf WILD4, Karenjagd) und bei Kämpfen den W100, der entscheidet, ob der Kampf stattfindet (nur bei höchstens 33)
- **Symbol „Gruppen vereinen“ nach dem Laden richtig:** Hat man nach dem Speichern die Gruppe geteilt und dann geladen, leuchtete das Symbol, obwohl keine Gruppe zum Vereinen da war (und umgekehrt, Nr. 442)

## 21.11.2026 (nachmittags) – Die Schicksalsklinge, Fanpatch v1.5i

- **Gegnerzauber im Probenlog:** Wenn ein Gegner im Kampf zaubert, zeigt das Probenlog jetzt Gegnername, Zauber, Ziel, die Dreifachprobe (Eigenschaften, Werte, Magieresistenz, alle drei W20, Ergebnis) und die Wirkung
- **Gardianum und Feuerbann im Probenlog:** Bei feindlichem *Fulminictus* und *Ignifaxius* ist im Probenlog jetzt sichtbar, wie viele Schadenspunkte *Feuerbann* und *Gardianum* der Helden abfangen, wie viel Schildstärke übrig bleibt und wie viel Endschaden durchkommt

## Starter 1.2 – 21.11.2026

- Fanpatch-Verlauf direkt im Starter: Ein Klick auf „Fanpatch vX.Y“ auf einer Spielkarte öffnet das Verlaufsfenster mit allen Versionen, allen einzelnen Fehlerkorrekturen (nach Spielbereich gruppiert, mit Volltext- und Nummernsuche sowie Filter nach „Alle“, „nur Wichtige“ und „Exploits“) und den Zusatzfunktionen des jeweiligen Spiels
- Jede Version und jede Korrektur lässt sich mit „+“ und „−“ auf- und zuklappen (inkl. „Was war falsch:“ und „So prüfst du es:“ sowie direktem Link auf die Änderungsliste bei GitHub)

## Starter 1.1 – 21.11.2026

- Versionsanzeige: Starter-Version oben im Kopf und im Fenstertitel, auf jeder Spielkarte die Version des Fanpatches
- Diese Änderungsliste liegt jetzt im Paket
- Enthält Die Schicksalsklinge mit Fanpatch v1.5h:
  - 1.5h: Giftflaschen-Raum in der Ruine des Schwarzmagiers und Truhenkammer im Drachenhort wieder rückwärts gehend erreichbar wie im Original
  - 1.5g: Böser Blick im Computerkampf ohne Hänger, Analüs/Odem Arcanum zeigen beim Abbruch wieder die Originalmeldung, männliche Gegner sterben nicht mehr mit Frauenschrei

## 20.11.2026 (abends)

- Sternenschweif in der DOS-Fassung: Maus nicht mehr zu schnell
- Browser: Jedes Spiel hat einen eigenen Spielstand-Speicher. Vorher konnten sich die drei Spiele im Browser gegenseitig Spielstände unterschieben. Alte Spielstände werden beim ersten Start automatisch dem richtigen Spiel zugeordnet
- Sternenschweif im Browser startet wieder (schwarzer Bildschirm behoben)

## 20.11.2026

- Die Schicksalsklinge, Fanpatch v1.5f:
  - Flüssiges Drehen: Die Ansicht schwenkt weich statt hart um 90 Grad (Windows, Linux, Browser und DOS). Im Starter abschaltbar mit dem Haken „Flüssig drehen“
  - Der Mauszeiger flackert beim Laufen nicht mehr (alle Fassungen)
  - Keine Kopierschutzabfrage mehr in den DOS-Fix-Fassungen
- DOS-Fassungen: Mausgeschwindigkeit in DOSBox passt sich der Bildgröße an
- Alle Programme im Paket enthalten keine Originalbytes mehr

## Starter 1.0 – 19.11.2026 (erste Testfassung)

- Ein gemeinsamer Starter für alle drei Teile
- Je Spiel drei Wege: Windows ohne DOSBox, DOS-Fassung patchen und in DOSBox spielen, im Browser spielen. Dazu Linux-Pakete auf der Release-Seite
- Je Spiel einstellbar: Original, Wichtige Fehlerkorrekturen oder Alle Fehlerkorrekturen, Fenster oder Vollbild, Intro, Live-Probenlog. Die Einstellungen gelten für Windows, DOS und, soweit möglich, den Browser
- Die GOG-Ordner werden automatisch gefunden, sonst Spielordner oder Zip ins Fenster ziehen
- Titelbilder der Spiele werden aus den eigenen Spieldaten gelesen
- Ist der GOG-Ordner schreibgeschützt, legt der Starter zum Patchen eine Kopie an. Die Originaldateien bleiben immer unverändert
- Spielstände bleiben im Format des Originals und laufen in allen Fassungen weiter
