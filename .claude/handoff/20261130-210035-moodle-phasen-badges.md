[Claude] [Moodle] Phasen-Badges per Chrome in Kurs 20445 einbauen
übernommen von project-accredo-25 am 2026-11-30 21:06
Rückmeldung an: mk-dev-a7
Kontext: Badges für Phase 1–6 liegen fertig im Repo __project_accredo
  (Commits c125f91 + 161b46a): moodle/badges/phase-1.png … phase-6.png
  (72 × 96 px, 3-fach gerendert), Vorlage + Demo in moodle/demo.html,
  Bauplan MOODLE_KURS.md Abschnitt 5. In Moodle ist noch nichts drin.
  User hat entschieden: Claude in Chrome klickt es im eingeloggten
  Moodle selbst durch (im alten Chat waren die Chrome-Werkzeuge nicht
  verbunden).
Aufgabe: Im Kurs
  https://moodle.hochschule-rhein-waal.de/course/view.php?id=20445
  je Aufgabe „Phase n · …“ die Beschreibung so umbauen, dass das Badge
  links steht und der bisherige Inhalt rechts (Vorlage = Tabelle aus
  moodle/demo.html, Abschnitt „Vorlage für die Beschreibung“).
  - Erst NUR Phase 1, dann Kursseite zeigen, User fragen, dann 2–6
  - Bisherigen Text (Monat, Abgabe, gibt ab, Details) wörtlich behalten
  - Bild in den Editor einfügen, damit Moodle es selbst speichert
    (TinyMCE lädt eingefügte Bilder in den Entwurfsbereich), Alt-Text
    leer bzw. „Bild ist nur dekorativ“, Größe 72 × 96
  - „Beschreibung auf Kursseite anzeigen“ bleibt angehakt
Dateien:
  - moodle/badges/phase-1.png … phase-6.png
  - moodle/demo.html (Vorlage)
  - MOODLE_KURS.md (Abschnitt 5)
Beachten:
  - Chrome-Werkzeuge fehlen → Claude Code mit `claude --chrome` starten
    bzw. /chrome prüfen; ohne Verbindung stoppen und melden
  - Nur speichern, nichts löschen; keine Dialoge auslösen
  - Schlägt der Bild-Upload 2× fehl → stoppen, User fragen
    (Rückfall: Bild je Phase von Hand hochladen)
  - Fremde Änderung index.html im Arbeitsbaum nicht mitcommitten
