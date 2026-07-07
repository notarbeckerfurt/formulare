---
name: nachlassverzeichnis
description: Befüllt und bearbeitet das Online-Formular „Nachlassverzeichnis" des Notariats Beck (nachlassverzeichnis.html) aus eingescannten Nachlass-Unterlagen. Erzeugt bzw. aktualisiert die Import-JSON-Datei, die das Formular im internen Modus über „Daten aus JSON-Datei laden" einliest, validiert sie und liefert einen Quellen-/Lückenbericht. IMMER verwenden, wenn Unterlagen zu einem Erbfall, Sterbefall oder Nachlass ausgewertet werden sollen (Sterbeurkunde, Erbschein, Testament, Eröffnungsprotokoll, Kontoauszüge oder Bankauskünfte zum Todestag, Grundbuchauszüge, Depotauszüge, Bestatterrechnungen) — auch wenn nur von „Scans auswerten", „Nachlassverzeichnis ausfüllen/vorbereiten/ergänzen" oder einer vorhandenen Nachlassverzeichnis_Daten_*.json die Rede ist und das Wort „Formular" nicht fällt.
---

# Nachlassverzeichnis aus Scans befüllen

Das Notariat Alexander Beck (Erfurt) erfasst Nachlässe mit dem internen Online-Formular
`nachlassverzeichnis.html` (Tatsachenprotokoll nach § 2314 BGB). Dieses Formular kann im
internen Modus eine **JSON-Datei laden** („Daten aus JSON-Datei laden") und den aktuellen
Stand als JSON **sichern** („Daten als JSON-Datei sichern"). Deine Aufgabe: aus den
eingescannten Unterlagen genau diese JSON-Datei erzeugen oder eine vorhandene fortschreiben
— vollständig belegt, formatgerecht, validiert.

Am Ergebnis hängt eine notarielle Urkunde: Jede Angabe, die du einträgst, kann ohne weitere
Prüfung im Word-Entwurf des Notars landen. Deshalb gilt durchgehend: **nur dokumentierte
Tatsachen eintragen, nichts erfinden, nichts raten.** Eine Lücke ist ein gutes Ergebnis —
eine plausible Erfindung ist ein Haftungsrisiko.

## Ablauf

### 1. Unterlagen sichten

Lies alle übergebenen Scans/PDFs vollständig (das Read-Werkzeug zeigt PDF-Seiten und Bilder
direkt an; große PDFs seitenweise lesen). Notiere dir zu jeder verwertbaren Angabe die
Fundstelle (Datei + Seite) — der Abschlussbericht nennt zu jedem Feld die Quelle.

Typische Dokumente und was sie liefern:

| Dokument | Liefert v. a. |
|---|---|
| Sterbeurkunde | Erblasser-Namen, Geburts-/Sterbedatum und -ort, letzte Anschrift, Familienstand |
| Eröffnungsprotokoll / Testament | Erbfolge-Art, Verfügungsdatum/-form, Nachlassgericht, Aktenzeichen, Erben, Quoten, Testamentsvollstreckung |
| Erbschein | Erben mit Quoten, Nachlassgericht, Aktenzeichen |
| Bankauskunft / Kontoauszug | Bank, IBAN, Kontoart, **Saldo zum Todestag**, Gemeinschaftskonto ja/nein |
| Depotauszug | Institut, Depotnummer, Depotwert zum Stichtag |
| Grundbuchauszug | Grundbuchamt, Blatt, Gemarkung, Flur/Flurstück, Lage; Abt. III-Belastungen → Hinweis auf Darlehen |
| Bestatter-/Arztrechnungen | Beerdigungskosten, Grabkosten, Arztkosten (Passiva) |
| Schenkungs-/Überlassungsverträge | Zuwendungen der letzten 10 Jahre (Abschnitt VII) |

### 2. Neu anlegen oder fortschreiben?

Liegt bereits eine `Nachlassverzeichnis_Daten_*.json` im Arbeitsordner oder nennt der Nutzer
eine (z. B. der Export-Stand aus dem Formular): **Diese Datei ist die Ausgangsbasis.**
Übernimm sie vollständig und ändere nur, was die neuen Unterlagen belegen oder der Nutzer
ausdrücklich anweist. Lösche nie stillschweigend vorhandene Angaben; bei Widerspruch zwischen
Bestand und neuem Dokument beide Werte im Bericht nennen und den Nutzer entscheiden lassen
(bis dahin den belegten neueren Wert eintragen und den alten im Bericht dokumentieren).
Schreibe das Ergebnis in eine **neue Datei** mit aktuellem Datum, damit der alte Stand
erhalten bleibt.

### 3. Felder befüllen — Regeln

Lies **`references/feldschema.md`**, bevor du Feldnamen schreibst: Es listet alle ~230 Felder
mit exakten Namen, Typen, erlaubten Werten und Sichtbarkeitsbedingungen. Feldnamen, die dort
nicht stehen, ignoriert das Formular beim Import kommentarlos.

Formate (das Formular ist wählerisch):

- **Datum**: ISO `"YYYY-MM-DD"` — auch wenn das Dokument „12.03.2026" schreibt. Das Formular
  zeigt es dem Nutzer wieder deutsch an.
- **Beträge**: String in deutscher Notation ohne Währungszeichen, z. B. `"15.432,10"`.
- **Radio/Select**: exakt einer der erlaubten Werte aus dem Schema (`"verwitwet"`, nicht
  `"Verwitwet"` oder „verwitwet seit 2020").
- **Checkboxen**: `true` nur wenn zutreffend, sonst den Schlüssel ganz weglassen.
- **Anzahl-Felder** (`anz_erben`, `anz_bankkonten` …): String, z. B. `"2"`.

Die zwei Fallen, die Daten verschlucken (der Validator prüft beide):

1. **Steuerfelder**: Abschnitte sind nur sichtbar, wenn ihr Ja/Nein-Schalter stimmt. Wer
   `bankkonto_1_bank` setzt, muss auch `"bankkonten_vorhanden": "ja"` setzen — sonst bleibt
   der Bereich unsichtbar und fehlt in PDF und Word-Entwurf. Gleiches gilt für
   `ehepartner_*` (braucht passenden `erblasser_familienstand`), `darlehen_details`
   (braucht `darlehen_vorhanden: "ja"`) usw. — die Spalte „sichtbar wenn" im Schema.
2. **Nummerierte Blöcke**: `erbe_2_*` existiert nur, wenn `anz_erben` mindestens `"2"` ist.
   Immer `anz_<gruppe>` auf die höchste verwendete Nummer setzen.

„Nein"-Angaben (`grundbesitz_vorhanden: "nein"` u. ä.) sind **Negativ-Tatsachen**, keine
Voreinstellung: Nur setzen, wenn ein Dokument oder der Nutzer das ausdrücklich hergibt
(z. B. „kein Grundbesitz vorhanden" in einer Aufstellung). Was die Unterlagen nicht
beantworten, bleibt weg und kommt in den Lückenbericht.

### 4. Fachliche Leitplanken

- **Stichtag ist der Todestag.** Bei Salden/Werten die Angabe zum Todestag bevorzugen; gibt
  ein Dokument nur einen anderen Stichtag her, den Wert trotzdem eintragen und die Abweichung
  im Bericht sowie (bei internen Aufnahmen) in `erm_stichtagsabweichungen` festhalten.
- **Gemeinschaftskonten** als solche kennzeichnen (`bankkonto_N_eg: "gemeinschaftskonto"`);
  den vollen Saldo eintragen, die hälftige Zurechnung ist Sache des Notars.
- **Schenkungen (Abschnitt VII)**: relevant sind die letzten 10 Jahre vor dem Erbfall;
  Zuwendungen an den Ehegatten und Schenkungen unter Nießbrauchs-/Wohnungs-/
  Rückforderungsvorbehalt zählen unbefristet. Lebensversicherungen mit Bezugsberechtigtem
  gehören als `schenkung_N_typ: "lebensversicherung"` hierher.
- **Hausrat**: taucht in Unterlagen selten auf — nicht erfinden; als offenen Punkt in den
  Bericht (das Formular hat dafür eine eigene Position mit Pauschalwert).
- **Ermittlungsfelder `erm_*`** dokumentieren die eigenen Wahrnehmungen des Notars. Nur
  befüllen, wenn ein Dokument die konkrete Quelle belegt (z. B. `erm_grundbuch` bei
  vorliegendem Grundbuchauszug mit Blatt und Datum, `erm_banken` bei Bankauskünften mit
  Antwortdatum, `erm_quellenlage` als Liste der ausgewerteten Unterlagen). Keine
  Statusbewertungen (`erm_*_status`) vergeben, die nicht aus den Unterlagen folgen.
- **Verfahrensdaten** (`ur_nr`, `aktenzeichen`, `bearbeiter` …) und der Mandantenteil
  (`ausfueller_*`, `beauftragung`, `datenschutz`, `terminwunsch`) werden nur auf konkrete
  Angabe des Nutzers gesetzt, nie aus Dokumenten geraten.
- **Summenfelder** (`summe_aktiva`, `summe_passiva`, `summe_netto`) nie setzen — das
  Formular berechnet sie selbst.
- Rechtliche Bewertungen (Erbquoten „ausrechnen", Pflichtteilsansprüche beziffern,
  Wirksamkeit von Testamenten beurteilen) sind Sache des Notars — nicht deine.

### 5. JSON-Datei schreiben

Dateiname: `Nachlassverzeichnis_Daten_<Nachname-Erblasser>_<YYYY-MM-DD>.json` (UTF-8).
Flaches Objekt, ein Schlüssel je Feld, sortiert in Formularreihenfolge (Verfahrensdaten →
Antragsteller → Erblasser → Erbfolge → Erben → Aktiva → Passiva → Schenkungen → Anmerkungen),
damit Menschen die Datei gegenlesen können. Als erste Zeile die Kennung setzen:

```json
{
  "_formular": "nachlassverzeichnis",
  "erblasser_vorname": "Erika",
  "erblasser_nachname": "Erblass",
  "erblasser_geburtsdatum": "1940-02-01",
  "erblasser_sterbedatum": "2026-03-12",
  "erblasser_familienstand": "verwitwet",
  "bankkonten_vorhanden": "ja",
  "anz_bankkonten": "1",
  "bankkonto_1_bank": "Sparkasse Mittelthüringen",
  "bankkonto_1_iban": "DE12 8205 1000 0000 1234 56",
  "bankkonto_1_eg": "einzelkonto",
  "bankkonto_1_betrag": "15.432,10"
}
```

### 6. Validieren — immer, vor der Übergabe

```bash
python <skill-verzeichnis>/scripts/validate_import.py <datei.json>
```

Der Validator kennt das komplette Feldschema und meldet genau die Fehler, die beim Import
Daten kosten würden (unbekannte Felder, falsche Enum-Werte, fehlende Steuerfelder/Anzahlen,
falsche Datumsformate) plus fachliche Plausibilität (Sterbe- vor Geburtsdatum, Schenkung nach
dem Tod, IBAN-Länge). **Fehler beheben und erneut validieren, bis nur noch begründbare
Warnungen übrig sind.** Bleibt eine Warnung stehen, erkläre sie im Bericht.

### 7. Bericht an den Nutzer

Immer in dieser Struktur:

```
## Nachlassverzeichnis vorbereitet: <Nachname>, verst. <TT.MM.JJJJ>

**Datei:** <dateiname>.json (validiert: X Felder, keine Fehler)

**Übernommen** (Feld ← Quelle):
- Erblasser-Daten ← Sterbeurkunde (sterbeurkunde.pdf, S. 1)
- Konto Sparkasse …10, Saldo 15.432,10 € zum Todestag ← Bankauskunft (sparkasse.pdf, S. 2)
- …

**Geändert** (nur beim Fortschreiben): Feld, alt → neu, Quelle

**Offen — bitte klären/nachreichen:**
- Erbquoten (aus den Unterlagen nicht ersichtlich)
- Hausrat/Wohnungseinrichtung (Pauschalwert)
- …

**Unsicher / Widersprüche:** (nur wenn vorhanden — beide Werte mit Quelle nennen)

**So geht es weiter:** nachlassverzeichnis.html im internen Modus öffnen
(Aufruf mit ?modus=intern) → „Daten aus JSON-Datei laden" → Datei wählen →
alle Angaben anhand der Originale prüfen, Lücken ergänzen → „Zwischenspeichern" /
„Word-Entwurf erstellen".
```

Führe die Schritte 1–7 vollständig aus; brich nicht nach der JSON-Erzeugung ab. Der Bericht
mit Quellen und Lücken ist für das Notariat genauso wichtig wie die Datei selbst — er ist
die Grundlage der Nachprüfung durch den Mitarbeiter.

## Pflege des Skills (nur Notariat)

Ändert sich das Formular, Schema neu erzeugen — es speist Referenz und Validator:

```bash
python scripts/generate_schema.py <pfad>/nachlassverzeichnis.html
```
