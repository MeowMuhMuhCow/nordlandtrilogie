# Nordlandtrilogie – Änderungen am Paket und am Starter

Hier steht, was sich am Gesamtpaket und am gemeinsamen Starter `NORDLANDTRILOGIE.EXE` geändert hat. Die Fehlerbehebungen der einzelnen Spiele stehen ausführlich in deren Änderungslisten:

- Die Schicksalsklinge: https://github.com/MeowMuhMuhCow/schicksalsklinge/blob/main/BUGFIXES.md
- Sternenschweif: https://github.com/MeowMuhMuhCow/sternenschweif/blob/main/BUGFIXES.md
- Schatten über Riva: https://github.com/MeowMuhMuhCow/riva/blob/main/BUGFIXES.md

Welche Fassung du gerade hast, zeigt der Starter oben neben dem Titel („Starter 1.2“) und auf jeder Spielkarte hinter dem Erscheinungsjahr („Fanpatch v1.5p“). Ein Klick auf „Fanpatch vX.Y“ öffnet den gesamten Verlauf und alle Fehlerkorrekturen direkt im Starter.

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

- **Hauswände links wieder wie im Original:** Attic hat jede Seitenwand nur für die rechte Straßenseite gezeichnet. Das Umdrehen für die linke Seite (seit 1.5b, ab 1.5k auch die Wand direkt neben der Gruppe) sah im Spiel schlechter aus als das Original – Hausecken am falschen Ende, Häuser wirkten zu tief, Balken wellig. Darum zurückgenommen (Nr. 438 und 443, auf Wunsch von MiauKuh). Die Tempelseiten (Nr. 439) bleiben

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
