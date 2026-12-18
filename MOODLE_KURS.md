# Moodle-Kurs „ACCREDO“ – Bauplan

Ziel: Nur eingeloggte Beteiligte sehen ACCREDO, jede Rolle schließt ihre Phase in Moodle ab, alle sehen den Fortschritt ihres Studiengangs. Alles mit Bordmitteln von Moodle 4.x, ohne Plugin, ohne eigenen Server, ohne Admin-Rechte (Rolle „Trainer/in“ im Kurs reicht).

> Vor dem Einsatz einmal in einem **Test-Kurs** durchspielen (Punkt 6) – Einstellungen heißen je Moodle-Version leicht anders.

## 1. Zugang: nur eingeloggte Beteiligte

- Kurs „ACCREDO“ anlegen, Sichtbarkeit: nur eingeschriebene Personen, **kein Gastzugang**, keine Selbsteinschreibung.
- Beteiligte manuell einschreiben (Kursrolle „Teilnehmer/in“; QM-Koordination zusätzlich „Trainer/in ohne Bearbeitungsrecht“ zum Freigeben).

## 2. Gruppen: Studiengang + ACCREDO-Rolle

Jede Person steckt in **zwei** Gruppen: ihrem Studiengang und ihrer Rolle.

| Gruppierung | Gruppen | Wofür |
|---|---|---|
| `Studiengänge` | 12 Gruppen, Kürzel wie in der Seite: `icd`, `iba`, `ee`, `ise`, `mi`, … | gemeinsamer Fortschritt je Studiengang (Gruppenabgabe) |
| `Rollen` | `sgl` Studiengangsleitung · `qm` Qualitätsmanagement · `stud` Studierende · `recht` Prüfungsausschuss & Justitiariat · `gremien` Fakultätsrat, Dekanat & Präsidium · `extern` Agentur & Akkreditierungsrat | wer welche Phase abschließen darf |

## 3. Abschnitt 0: ACCREDO-Seite eingebettet

- Ressource **„Datei“**: ZIP mit `index.html` + `data.js` hochladen → entpacken → `index.html` als Hauptdatei → Darstellung „Eingebettet“. Die Seite liegt dann hinter dem Moodle-Login.
- Je Rolle eine Ressource **„URL“** auf dieselbe Datei mit Vorauswahl, z. B. `…/index.html#sg=mi&rolle=sgl` (Studiengang + Rollenfilter), Zugriffsbeschränkung „Gruppe: sgl“.
- Kurs-ID steht in `data.js` → `STORAGE.moodleCourseId` (`20445`).
- Seite geändert → ZIP neu hochladen (die Datei in Moodle aktualisiert sich nicht von selbst).

## 4. Phasen: Abschluss = Übergabe

Je Phase eine **Aufgabe** (Übergabedokument als PDF hochladen):

| Einstellung | Wert | Wirkung |
|---|---|---|
| Gruppeneinstellungen → Gruppenabgabe | **Ja**, Gruppierung `Studiengänge`, „Alle Mitglieder müssen abgeben“ **Nein** | eine Abgabe gilt für den ganzen Studiengang |
| Aktivitätsabschluss | „Abgabe erforderlich“ (oder „Bewertung erforderlich“, wenn QM freigeben soll = Übergabe-Gate) | Phase gilt als fertig |
| Zugriffsbeschränkung | Aktivitätsabschluss der Vorphase **und** Gruppe der verantwortlichen Rolle, „ausgegraut anzeigen“ | Reihenfolge + nur die zuständige Rolle gibt ab |
| Mitteilungen | „Bewerter/innen benachrichtigen“ an | Freigebende werden sofort benachrichtigt |

Verantwortliche Rolle je Phase = „R“ im RACI-Radar der Seite:

| Aufgabe (Name in Moodle) | gibt ab (Gruppe) | Voraussetzung |
|---|---|---|
| Phase 1 · Initiierung | `Rolle qm` | – |
| Phase 2 · Curriculum & PO | `Rolle sgl` | Phase 1 abgeschlossen |
| Phase 3 · Recht & Gremien | `Rolle recht` | Phase 2 abgeschlossen |
| Phase 4 · Selbstbericht | `Rolle qm` | Phase 3 abgeschlossen |
| Phase 5 · Begutachtung | `Rolle extern` (Gutachter ohne Moodle-Konto → `Rolle qm` lädt hoch) | Phase 4 abgeschlossen |
| Phase 6 · Antrag & Entscheidung | `Rolle qm` | Phase 5 abgeschlossen |

Gruppen nicht von Hand anlegen: Teilnehmer/innen → Gruppen → **Gruppen importieren** mit `gruppen_import.csv` (12 Studiengänge + 6 Rollen, Gruppierungen inklusive; Datei erzeugt Claude aus `data.js`). Personen kommen erst später in die Gruppen – Namen nur in Moodle, nie hier im Repo.

## 5. Status für alle sichtbar

- **Kursindex / Kursseite:** Häkchen je Phase, aktualisiert beim nächsten Seitenaufruf.
- **Mitteilungen** (Glocke, E-Mail, Moodle-App-Push) bei Abgabe und Freigabe – das ist der „Live“-Teil; Moodle aktualisiert eine offene Seite nicht von selbst.
- **Bericht „Aktivitätsabschluss“** (Trainer/in): Übersicht aller Phasen × Personen, filterbar nach Gruppe.
- Optional Forum „Ankündigungen“ für Gremientermine.

## 6. Testlauf (vor dem Echtbetrieb)

1. Test-Kurs mit 2 Studiengängen, 3 Test-Konten (sgl, qm, gremien).
2. Als `sgl` (Studiengang `mi`) Phase 1 abgeben → prüfen: Phase 1 bei allen `mi`-Mitgliedern abgehakt, Phase 2 für die zuständige Rolle offen, bei `ee` nichts verändert.
3. Benachrichtigung bei QM angekommen? Vorauswahl-Link `#sg=mi&rolle=sgl` zeigt Medieninformatik + Filter Studiengangsleitung?

Hält Punkt 2 nicht (Abschluss nur bei der abgebenden Person), statt Gruppenabgabe die Phase per **manueller Abschluss-Freigabe durch QM** steuern (Kursabschluss → „Abschluss durch Rolle“).

## 5. Phasen-Badges (Bild links neben der Beschreibung)

- Bilder `moodle/badges/phase-1.png` … `phase-6.png` (72 × 96 px, Quelle: `python3 moodle/make_badges.py`).
- In der Aufgabe → Beschreibung → Quelltext: Vorlage aus `moodle/demo.html` (Abschnitt „Vorlage“) einfügen, bisherigen Inhalt rechts einsetzen, Bild hochladen, „Bild ist nur dekorativ“.
- Tabelle statt Flex, weil Moodle Flex-Styles aus der Beschreibung filtert; „Beschreibung auf Kursseite anzeigen“ bleibt an.
- Stand 2026-11-30: in Kurs 20445 für Phase 1–6 eingebaut (Bild in Moodles Dateiablage der Aufgabe, dekorativ, 72 × 96).

## 6. Ablauf-Grafik in „ACCREDO-Leitfaden“

- Bild `moodle/ablauf.svg` (Vektor, scharf bei jeder Zoomstufe; Quelle `moodle/ablauf.html`, Befehl in `README.md`). Moodle nimmt SVG wie PNG an (Dateityp „Bild“); `moodle/ablauf.png` nur noch für Folien/Druck.
- In der Aktivität „ACCREDO-Leitfaden“ → Beschreibung: unter den bisherigen Satz Bild einfügen (TinyMCE lädt es in die Dateiablage der Aktivität), dann im Quelltext so setzen:

```html
<p><a href="@@BILD@@" target="_blank"><img src="@@BILD@@" class="img-fluid" width="1600" height="848"
  alt="Ablauf der Reakkreditierung: 6 Phasen von der Initiierung bis zur Akkreditierung"></a></p>
```

- `@@BILD@@` = Adresse, die Moodle nach dem Hochladen einsetzt; Größe: angezeigt 1600 px breit, in schmaleren Fenstern kleiner (`img-fluid`), Klick öffnet die volle Größe.
- Alt-Text bleibt (Grafik trägt Inhalt, nicht dekorativ; Moodle erlaubt max. 125 Zeichen); „Beschreibung auf Kursseite anzeigen“ bleibt an.
- Stand 2026-12-01: in Kurs 20445 eingebaut (Aktivität „ACCREDO-Leitfaden“, id 588750; Bild `ablauf-v5.png` = `moodle/ablauf.png` (Titel „Sechs Phasen bis zur Re-/Akkreditierung“, „PHASE“ größer, R/A und Namen unter „Wer“ größer), 1600 × 848, in der Dateiablage der Aktivität; ältere Fassungen gelöscht). Stand 2026-12-18: SVG statt PNG (PNG wirkte in Moodle pixelig) – `ablauf-v6.svg` = `moodle/ablauf.svg` eingebaut, `ablauf-v5.png` aus der Dateiablage gelöscht; Kursseite geprüft (Bild lädt, scharf). Neue Fassung immer unter neuem Dateinamen hochladen, sonst zeigen Browser das alte Bild aus dem Cache.

## Grenzen

- Kein Echtzeit-Update der offenen Seite und keine Statusanzeige *in* der ACCREDO-Seite selbst; dafür bräuchte es eine Web-App mit Server (LTI 1.3) – bewusst nicht gewählt.
- Echte Dokumente liegen nur in Moodle, nie im öffentlichen Repo (`AGENTS.md` §0).
