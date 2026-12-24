# UX- und Inhaltsprüfung der 20 Online-Formulare

**Notariat Alexander Beck, Erfurt — Stand 03.07.2026**

Prüfgegenstand: alle 20 Formulare im Repository (Working Tree, Branch `fix/formular-bugpruefung-2026-07`). Fokus dieser Prüfung: Mandanten-UX, überflüssige Abfragen, fehlende fachlich notwendige Abfragen. Code-Bugs waren Gegenstand der Prüfung vom 02.07.2026 und sind hier nur erfasst, soweit sie das Ausfüllen/Absenden direkt betreffen.

---

## 1. Gesamtbild

Die Formularfamilie steht auf einer **soliden, einheitlichen Basis**: gleiches Design mit Abschnitts-/Fortschrittsleiste, durchgängige Sie-Ansprache, bedingte Ein-/Ausblendung (conditional display) in fast allen Formularen, Zwischenspeichern mit Auto-Save, Datenschutz-Checkbox und Viewport/Media-Queries überall. Die Pflichtfelder sind bewusst sparsam — niemand wird durch übertriebene Validierung blockiert. Fachlich am reifsten: `nachlassverzeichnis.html`, `immobilienkauf_1.html`, `testament.html`, `unternehmensgruendung.html`.

Drei Problemklassen ziehen sich durch:

1. **Pflichtfeld-Mechanik defekt oder irreführend** in 7 Formularen — vom echten Absende-Blocker (gbr_register bei juristischer Person) bis zu Sternchen ohne Wirkung (Einsendungen ohne einen einzigen Beteiligtennamen möglich).
2. **Fehlende Kernabfragen mit Nachfass-Garantie** — v. a. Wertangaben (GNotKG-Geschäftswert, Schenkungsteuer-Anzeige), Güterstand in den Erbrechtsformularen, und bei den Register-Formularen die Detailfrage *was* geändert wird (nicht nur *dass*).
3. **Formularwahl-Probleme** — Überschneidung Schenkung/Überlassung ohne Weiche, Grundschuldformular ohne Bank-Wegweiser, Änderungsanmeldungen (HR/Verein/GbR) ohne verschlankten Pfad.

Überflüssige Abfragen sind insgesamt das kleinere Problem — es gibt sie (Geburtsregisterdaten im Ehevertrag, Steuer-ID im Anteilskauf, Volldatensätze für Gläubiger), aber die Formulare sind eher zu knapp als zu geschwätzig.

---

## 2. Übergreifende Befunde

### 2.1 Stärken (beibehalten)

- Conditional display konsequent: Ja/Nein-Weichen blenden irrelevante Blöcke aus (vorbildlich: nachlassverzeichnis-Vermögensklassen, testament-Verfügungsarten).
- Zwischenspeichern + Auto-Save (5 s) + Restore in allen Formularen.
- Info-Boxen an vielen kritischen Stellen (Erbschein-Entbehrlichkeit, UG-Nachteile, Musterprotokoll-Grenzen, eGbR-Hinweise, Frist § 1944 BGB).
- „Noch zu klären / Beratung gewünscht"-Option im Ehevertrag — bestes Muster für Gestaltungsfragen, verdient Übernahme in testament/scheidungsvereinbarung.
- Beauftragungs-Alternative „nur Vorabinformation" (ehevertrag, nachlassverzeichnis) — fairstes Erstkontakt-Muster.

### 2.2 Pflichtfeld-Mechanik: Sternchen ↔ Validierung (7 Formulare betroffen)

| Formular | Befund | Wirkung |
|---|---|---|
| **gbr_register** | Verstecktes `required` (Vor-/Nachname) bleibt bei „juristische Person" aktiv; `togglePersonType` blendet nur aus (Z. 1024–1035), Validierung prüft ohne Sichtbarkeits-Check (Z. 1526–1548) | **Absende-Blocker**: Formular mit Gesellschafts-Gesellschafter nicht absendbar, Scroll ins Leere |
| **vereinsregister** | Vorstands-Vor-/Nachname: Sternchen ohne `required` (Z. 831–836) | Anfrage ohne einen einzigen Vorstandsnamen absendbar |
| **anteilskauf** | Parteinamen: Sternchen ohne `required` (Z. 756, 763) | Kern-Personendaten leer absendbar |
| **schenkung** | Beteiligten-Namen: Sternchen ohne `required` (Z. 260 f., 309 f., 508 f.) | dito |
| **handelsregisteranmeldung** | Pflicht-Radios (Anmeldungsart Z. 466, Vertretung Z. 656, Beauftragung Z. 794) ohne Default, JS prüft nur `f.value` → Radios nie beanstandet; GF-/Gesellschafter-Namen Sternchen ohne `required` | Einsendung ohne Anmeldungsart und ohne Beauftragung möglich |
| **unternehmensgruendung** | Kein einziges Gründerfeld Pflicht (Z. 771–994) | Gründung ohne Gründernamen absendbar |
| **unterschriftsbeglaubigung** | Personen 2–5 gänzlich ohne Pflichtfelder (Z. 648–653) | leere Personenblöcke werden mitgesendet |

Sauber umgesetzt (Referenz): immobilienkauf_1 (inkl. E-Mail-Regex und Radio-Gruppen), grundstuecksueberlassung, nachlassverzeichnis (modusabhängiges `data-required-mandant`), erbschein/testament (dynamisches `required` je Verfügungsart).

Querschnitts-Schwächen auch bei korrekter Mechanik: Beauftragungs-Pflichtfeld fast überall **ohne Sternchen**; Fehlermeldung nur generischer Toast „Bitte füllen Sie alle Pflichtfelder aus" ohne Feldbenennung; E-Mail-Format wird außer in immobilienkauf_1 nirgends geprüft (`novalidate` + nur Leer-Prüfung).

### 2.3 Fehlende Wert-/Kostenangaben (häufigster Nachfassgrund)

Kein einziges Wertfeld haben: **grundstuecksueberlassung** (Verkehrswert), **schenkung** (Wert des Gegenstands), **grunddienstbarkeit** (Wert des Rechts + Entgeltfrage fehlt komplett), **erbauseinandersetzung** (Immobilie/Konten/Gesamtnachlass), **erbausschlagung** (Nachlasswert/Überschuldung), **ehevertrag** (Reinvermögens-Größenordnung, § 100 GNotKG). Folge: Geschäftswert-/Kostenermittlung und (bei Überlassung/Schenkung) die Schenkungsteuer-Anzeige des Notars (§ 34 ErbStG i. V. m. § 8 ErbStDV) sind ohne Rückfrage nie möglich. Empfehlung: einheitliches optionales Feld „geschätzter Wert (grobe Schätzung genügt)".

Kosten-/Beauftragungsblock uneinheitlich: fehlt komplett in **erbausschlagung, schenkung, anteilskauf, grundschuldbestellung, unterschriftsbeglaubigung**; in grundstuecksueberlassung ist die kostenpflichtige Beauftragung umgekehrt **Absende-Pflicht** (kein unverbindlicher Erstkontakt möglich). Bestes Muster zum Vereinheitlichen: Radio „Beauftragung (Kosten entstehen)" vs. „zunächst nur Vorabinformation" (ehevertrag/nachlassverzeichnis).

### 2.4 Formularwahl und Weichen

- **schenkung ↔ grundstuecksueberlassung:** Beide erlauben Immobilienübertragung (identische Grundbuchmaske), kein Formular verweist auf das andere. Das Schenkungsformular erfasst für Immobilien nur einen Bruchteil (keine Belastungen, kein Erbnachweis, keine Gegenleistungen/Geschwisterregelung, keine Beauftragung) → wer dort landet, löst doppeltes Nachfassen aus. Weiche einbauen oder Immobilien-Option in schenkung entfernen.
- **grundschuldbestellung:** adressiert nur „Privatgläubiger" — der Regelfall (Bankfinanzierung mit Bankformular) hat keinen Wegweiser; Bankkunden füllen zwangsläufig das falsche Formular aus.
- **handelsregisteranmeldung / vereinsregister / gbr_register:** Die Anmeldungsart-Weiche (Erstanmeldung/Änderung/Löschung) filtert das Formular nicht. Kleine Änderungsanmeldung (Adresse, Prokura) erfordert trotzdem Unternehmensgegenstand, Vertretungsregelung, volle Gesellschafterblöcke (HR: als Pflicht). Und: Es wird nur erfasst, *dass* sich etwas ändert, nie *was* (wer scheidet aus, wer kommt, neuer Sitz, neue Firma) → Nachfassen bei praktisch jeder Änderungsanmeldung.
- **unterschriftsbeglaubigung:** Bei Dokumentart „Handelsregister-/Vereinsregisteranmeldung" keine Umleitung auf die Spezialformulare.

### 2.5 Versand: Versprechen vs. Verhalten

Nur **immobilienkauf_1, unternehmensgruendung, grundstuecksueberlassung** senden das PDF als echten Anhang (multipart). **anteilskauf, handelsregisteranmeldung, grundschuldbestellung, grunddienstbarkeit, schenkung** (u. a.) senden nur die Formulardaten als JSON-Tabelle — das Bestätigungs-Overlay verspricht aber „PDF direkt übermitteln". Entweder Overlay-Text korrigieren oder (besser, konsistenter) alle auf multipart mit PDF-Anhang umstellen.

Datenschutz-Transparenz: Der Einwilligungssatz erwähnt nirgends, dass der Direktversand über den Drittanbieter formsubmit.co läuft — beim Nachlassverzeichnis gehen so IBANs, Salden und Schulden als Klartext-JSON an den Dienst. Kopfkommentar „vollständig autark / DSGVO-konform" steht dazu in Spannung. (Bekanntes Thema, hier erneut bestätigt; betrifft alle 20.)

### 2.6 Wiederkehrende UX-Muster

- **Keine Übernahme-Komfortfunktionen:** Antragsteller ≠ „Erbe 1" (erbschein), Ausfüller ≠ Ehegatte 1 (Familienformulare), keine „Anschrift wie Person 1"-Option (alle Mehrpersonen-Formulare). Ehepaare/Erben tippen Adressen doppelt.
- **Datenverlust beim Anzahl-Wechsel:** handelsregisteranmeldung (Z. 1048–1061), grundstuecksueberlassung (Z. 1556–1571) und nachlassverzeichnis verwerfen eingegebene Blockdaten kommentarlos beim Verringern der Personen-/Blockzahl; unternehmensgruendung/anteilskauf/gbr_register retten die Daten (Muster übernehmen).
- **localStorage ohne Hinweis:** Sensible Daten liegen unverschlüsselt im Browser und werden beim nächsten Öffnen wiederhergestellt. Kritisch bei scheidungsvereinbarung (gemeinsam genutzter Familien-PC!) und nachlassverzeichnis (niemand erfährt, dass „Zwischenspeichern" nur in diesem Browser gilt — bei dem längsten Formular des Hauses das größte Abbruchrisiko).
- **Fachbegriffe an Entscheidungsstellen unerklärt:** Nießbrauch vs. Wohnungsrecht (Überlassung), „außerordentliche Lasten", Zwangsvollstreckungsunterwerfung + Brief-/Buchgrundschuld + dinglicher Zins (Grundschuld), Güterstands-Optionen (Ehevertrag), „Unterschrift wird anerkannt" (Beglaubigung), Einzel-/Gesamtprokura (HR). Die guten Info-Box-Muster existieren bereits — sie fehlen nur genau dort.
- **„Anzahl"-Radios 1–10** statt „+ hinzufügen"-Button (erbschein, immobilienkauf, nachlassverzeichnis u. a.) — funktioniert, ist aber sperrig; bei &gt; 4 Beteiligten wird das Formular ohnehin unzumutbar → Hinweis „bei mehr Beteiligten sprechen Sie uns an".
- **`autocomplete="off"`** verhindert Browser-Autofill für Namens-/Adressfelder (u. a. erbschein) — unnötiger Komfortverlust.
- Kleinigkeiten: Tippfehler „Ausländsbezug" (erbausschlagung Z. 663); Platzhalter-Icons „PDF", „&gt;", „@" im Sende-Overlay von grunddienstbarkeit (Z. 1444 ff.) wirken defekt; „Erblasser 1 (Testierender)" für den lebenden Mandanten (testament) irritierend; Terminwunsch-/Telefon-Pflicht uneinheitlich über die Familie.

---

## 3. Priorisierte Maßnahmen

**P1 — Funktionsfehler / irreführendes Verhalten (kurzfristig):**
1. gbr_register: `required` beim Umschalten auf „juristische Person" entfernen bzw. Validierung auf sichtbare Felder beschränken (Absende-Blocker).
2. handelsregisteranmeldung: Radio-Validierung wirksam machen (Anmeldungsart, Vertretung, Beauftragung).
3. Sternchen ↔ `required` angleichen: vereinsregister (Vorstand), anteilskauf + schenkung (Beteiligten-Namen), unternehmensgruendung (mind. Gründername), unterschriftsbeglaubigung (Namen Personen 2–5).
4. Overlay-Versprechen „PDF übermitteln" mit tatsächlichem Versand in Einklang bringen (idealerweise multipart + PDF-Anhang überall, wie immobilienkauf_1).
5. Datenrettung beim Personenzahl-Wechsel in handelsregisteranmeldung + grundstuecksueberlassung nachrüsten (Muster aus unternehmensgruendung).

**P2 — Fachliche Lücken mit Nachfass-Garantie:**
6. Wertfelder ergänzen (Überlassung, Schenkung, Grunddienstbarkeit + Entgeltfrage, Erbauseinandersetzung, Ehevertrag als Spannen, Erbausschlagung „überschuldet?").
7. Güterstand des Erblassers in erbschein (§ 1371 BGB, Pflicht bei verheiratet/verwitwet + gesetzlicher Erbfolge) und Güterstand in testament.
8. erbausschlagung: „für mich selbst und/oder meine Kinder" (Checkboxen), mehrere Kind-Blöcke, zweiter sorgeberechtigter Elternteil, Kenntnisdatum als Pflicht.
9. vorsorgevollmacht: Einzel-/Gesamtvertretung abfragen; Option „Ehegatten bevollmächtigen sich wechselseitig".
10. adoption: Zweidimensionale Weiche (minderjährig/volljährig × Stiefkind); Elterneinwilligung nur bei Minderjährigen; bei Volljährigenadoption Pflicht-Freitext zu Beziehung/Anlass.
11. ehevertrag: Kinderfrage (vorhanden/geplant); scheidungsvereinbarung: Gericht/Aktenzeichen/Anwälte bei eingereichter Scheidung.
12. anteilskauf: mehrere Geschäftsanteile (lfd. Nrn. gem. Gesellschafterliste + Nennbeträge, je Verkäufer zuordenbar).
13. handelsregisteranmeldung/vereinsregister/gbr_register: je Änderungsart Detailfelder (wer/was alt→neu); HR-Nummer bei Bestandsgesellschaften Pflicht, dafür Rest entfallen lassen.
14. unterschriftsbeglaubigung: „Verwendung im Ausland? (Land)" mit Apostille-Hinweis + Ausweis-Hinweis/-abfrage je Unterzeichner.
15. grundschuldbestellung: Bank-Wegweiser an den Kopf; Frage „Schuldner = eingetragene Eigentümer?" mit bedingtem Eigentümer-Block.
16. erbauseinandersetzung: Weichen „minderjähriger/betreuter Miterbe?" und „Testamentsvollstreckung angeordnet?".
17. grunddienstbarkeit: Adress-/Lagefeld je Grundstück (Lage des dienenden Grundstücks Pflicht).
18. immobilienkauf_1: Steuernummer/Finanzamt im Gesellschafts-Block; Zweck-Hinweis am Steuer-ID-Feld (Veräußerungsanzeige).
19. nachlassverzeichnis: Position „Hausrat (Pauschalwert)"; Familienstand + eingetragene Lebenspartnerschaft; Zweckfrage, wenn kein Pflichtteilsberechtigter.
20. gbr_register: „Anlass der Eintragung + Zieltermin" (Voreintragung § 47 Abs. 2 GBO).

**P3 — Überflüssiges streichen/straffen:**
21. Geburtsstandesamt/Geburtenregisternummer aus ehevertrag + scheidungsvereinbarung entfernen (in testament mit ZTR-Begründung behalten).
22. anteilskauf: Steuer-ID entfernen (keine Meldepflicht wie bei Grundstücken).
23. grundschuldbestellung: Gläubiger auf Name/Geburtsdatum/Wohnort reduzieren (§ 15 GBV); grunddienstbarkeit: Volldatensatz nur für die dienende Seite.
24. vorsorgevollmacht: Familienstand der Bevollmächtigten entfernen; Ehegatten-Widerrufsfrage konditionieren.
25. immobilienkauf_1: Doppelabfragen zusammenführen (Erhaltungs-/Instandhaltungsrücklage, Stellplatz/Sondernutzung, Kontoinhaber), Exposé-Felder streichen.
26. unternehmensgruendung: Ehevertrag-/Auslandsbezugsfragen je Gründer streichen; erbausschlagung: Genehmigungs-Rechtsfrage durch Sorgerechtsfrage ersetzen, „zugunsten"-Doppelabfrage auflösen; handelsregisteranmeldung: Geschäftsjahr streichen; nachlassverzeichnis: 6-Kategorien-Wertsachenblock auf Freitext + Gesamtwert straffen.

**P4 — UX-Feinschliff (mittelfristig):**
27. Übernahme-Buttons („Antragsteller als Erbe 1", „Anschrift wie Person 1", „Ausfüller = Ehegatte 1").
28. Feldbezogene Fehlermeldungen statt generischem Toast; E-Mail-Formatprüfung überall (Regex aus immobilienkauf_1).
29. localStorage-Hinweis („wird nur in diesem Browser gespeichert") — prominent bei nachlassverzeichnis (Etappen-Ausfüllen bewerben) und scheidungsvereinbarung (gemeinsame Geräte).
30. formsubmit.co-Übermittlung im Datenschutz-Satz transparent machen.
31. Erklär-Infoboxen an den Entscheidungsstellen (Nießbrauch/Wohnungsrecht, ZVU, Brief/Buch + dinglicher Zins, Güterstände, „Anerkennung der Unterschrift").
32. Kosten-/Beauftragungsblock vereinheitlichen (Muster ehevertrag: Auftrag vs. Vorabinformation) — ergänzen in erbausschlagung, schenkung, anteilskauf, grundschuldbestellung, unterschriftsbeglaubigung; in grundstuecksueberlassung Pflicht-Kopplung lösen.

---

## 4. Einzelbefunde je Formular

Schweregrade: **[H]** = hoch (blockiert Mandanten oder erzwingt praktisch immer Nachfassen), **[M]** = mittel, **[G]** = gering. Zeilennummern beziehen sich auf den Working-Tree-Stand vom 03.07.2026.

### Erbrecht

#### erbschein.html
Erbscheinantrag in 7 Abschnitten; § 352 FamFG erkennbar abgebildet (Rechtsstreit, weitere Verfügungen, Ausschlagungen, Aufenthalt, Staatsangehörigkeit). ~55 Felder Standard / ~130 max.; 14 Pflichtfelder sauber validiert.

- **UX [H]** Z. 630–708 vs. 1005–1058: Antragsteller ist fast immer selbst Erbe, muss aber alles doppelt als „Erbe 1" eintippen — Übernahme-Button fehlt.
- **UX [M]** Z. 932–938: Beauftragungs-Pflicht-Radio ohne Sternchen; Fehler erst beim Absenden per generischem Toast.
- **UX [M]** Z. 1043–1046: Erbquoten-Feld bei gesetzlicher Erbfolge nicht ausgeblendet, obwohl Hinweis Z. 721 sagt „Quoten ergeben sich aus dem Gesetz" — Laie kann Quote nicht angeben.
- **UX [M]** Z. 965–970: Datenschutz-Checkbox nur „gelesen", keine Einwilligung in Drittanbieter-Übermittlung.
- **UX [G]** Z. 452 `autocomplete="off"`; generische Fehlermeldung ohne Feldbenennung.
- **Überflüssig [G]** Z. 609–618: Standesamt + Sterbeurkunden-Nr. (stehen auf der ohnehin erbetenen Sterbeurkunde).
- **Fehlt [H]** Güterstand des Erblassers: Quote des Ehegatten hängt von § 1371 BGB ab — ohne Angabe praktisch immer Rückfrage. Select genügt (Zugewinn/Gütertrennung/Gütergemeinschaft/Ehevertrag/weiß nicht).
- **Fehlt [H]** Weggefallene vorrangig/gleichrangig Berufene (§ 352 Abs. 1 Nr. 6 FamFG): vorverstorbene Kinder, Erbverzichte, Erbunwürdigkeit — nur Ausschlagungen werden gefragt; Mandant nimmt die rechtliche Wertung „wer ist Erbe" selbst vor.
- **Fehlt [M]** Verwendungszweck des Erbscheins (Grundbuch/Bank) — steuert Entbehrlichkeit (notarielles Testament!) und Teilerbschein-Frage.

#### erbausschlagung.html
Kompaktes 5-Abschnitte-Formular mit guter Warnbox zur konkludenten Annahme und § 1944-Hinweis. ~35 Felder; als einziges Erbrechtsformular ohne Beauftragungs-/Kostenblock.

- **UX [H]** Z. 628–634: Radio erzwingt ENTWEDER „für mich" ODER „für minderjähriges Kind" — der häufigste Fall (beides zugleich) ist nicht abbildbar; Z. 730–737 erfasst keine Kindesdaten.
- **UX [M]** Z. 636–655: Nur EIN Kind erfassbar (Regelfall Überschuldung: mehrere).
- **UX [M]** Z. 657–660: Fristauslösendes Kenntnisdatum ist optional; keine Fristwarnung; Telefon nicht Pflicht trotz Eilbedürftigkeit.
- **UX [M]** Kein Kostenhinweis/Beauftragungsblock (inkonsistent zu erbschein/testament).
- **UX [G]** Z. 663 Tippfehler „Ausländsbezug"; „Anfall der Erbschaft" ist Juristendeutsch.
- **Überflüssig [M]** Z. 647–654: „Familiengerichtliche Genehmigung erforderlich?" ist eine Rechtsfrage an Laien — ersetzen durch „Üben beide Elternteile das Sorgerecht gemeinsam aus?".
- **Überflüssig [M]** Z. 666–675 + 684–697: „Zugunsten"-Doppelabfrage (im Grund-Select UND als eigene Frage).
- **Fehlt [H]** Kindesdaten (alle Kinder, Name/Geburtsdatum) + zweiter sorgeberechtigter Elternteil — in jedem Minderjährigen-Fall Rückfrage nötig.
- **Fehlt [M]** Nachlasswert / „überschuldet?" (§ 103 GNotKG, Belehrung); Aktenzeichen/Schreiben des Nachlassgerichts (Fristbeginn, Adressierung).

#### testament.html
Fachlich durchdachtestes Erbrechtsformular (Verfügungsarten, Patchwork-Kinder-Blöcke, Berliner-Testament-Block, dynamisches required für Ehegatte 2). ~45/~110 Felder.

- **UX [M]** Z. 515/518: Lebender Mandant als „Erblasser 1 (Testierender)" — irritierend; besser „Ihre Angaben / Testierende Person".
- **UX [M]** Z. 1114/1123: Vorauswahl „Leibliches Kind" + „Aktuelle Ehe" — wer sie übersieht, liefert unbemerkt falsche pflichtteilsrelevante Angaben. Vorauswahl entfernen.
- **UX [M]** Z. 914–964: „Änderungsvorbehalt", „Pflichtteilsstrafklausel", „Vor- und Nacherbschaft" ohne Erklärsatz.
- **UX [M]** Z. 546–555/635–644: Geburtsstandesamt/-registernummer ohne Begründung (ZTR) — abschreckend; Hinweis „steht auf der Geburtsurkunde, kann nachgereicht werden" ergänzen.
- **UX [M]** Z. 663–687: keine „Anschrift wie Erblasser 1"-Übernahme.
- **Überflüssig [M]** Detail-Gestaltungsfragen (Änderungsvorbehalt etc.) — Beratungsthemen des Termins; offene Wunsch-Textbox genügt. **[G]** Beruf; Eltern/Geschwister nur bei „keine Kinder" einblenden.
- **Fehlt [H]** Güterstand: Frage nach Ehevertrag „mit erbrechtlichen Regelungen" (Z. 499–506) übersieht reine Gütertrennungs-Eheverträge → § 1371-Quoten falsch kalkuliert.
- **Fehlt [M]** „Vermögen im Ausland" in der Vermögens-Checkliste (EuErbVO-Themen); Bindungswirkung bei Verwitweten (gemeinschaftliches Testament: mit wem, lebt Mitverfügender noch?).

#### erbauseinandersetzung.html
6 Abschnitte, 10 saubere Ja/Nein-Weichen, Miterben 1–5. ~45/~130 Felder; 8 Pflichtfelder.

- **UX [H]** Z. 832–837/1971: Datenschutz-Satz verschweigt formsubmit.co-Übermittlung (hochsensible Vermögensdaten).
- **UX [M]** Z. 612–624: Hartes 5-Miterben-Limit ohne Ausweichhinweis (erbschein erlaubt 10).
- **UX [M]** Z. 651–679: nur EIN Adressfeldsatz für Immobilien, aber bis zu 3 Grundbuchblätter — keine Zuordnung möglich.
- **UX [M]** Kein Kostenhinweis. **[G]** Erbquoten-Freitext ohne Summen-Plausibilisierung; Fortschrittsleiste „completed" nur scrollbasiert.
- **Überflüssig [G]** Geburtsort je Miterbe; Sterbeort (steht auf Sterbeurkunde); 20 Flurstücke je Blatt.
- **Fehlt [H]** Minderjährige/betreute Miterben (Genehmigungserfordernisse §§ 1643, 1848 ff. BGB — bestimmt Ablauf und Dauer).
- **Fehlt [H]** Testamentsvollstreckung angeordnet? (§§ 2205, 2211 BGB — Entwurf sonst falsch aufgesetzt; nachlassverzeichnis fragt es).
- **Fehlt [M]** Erbnachweis-Detail (Testament notariell/handschriftlich, eröffnet, Gericht/Az. — § 35 GBO); Wertangaben; bereits erfolgte Teil-Auseinandersetzung.

#### nachlassverzeichnis.html
Größtes Formular (Doppelmodus Mandant/intern mit KI-Panel und Word-Entwurf). Fachlich bemerkenswert vollständig (Stichtag, Todestagssalden, LV-Bezugsberechtigung, Erblasser-/Erbfallschulden, 10-Jahres-Schenkungen, Güterstand). Validierung am reifsten (modusabhängig, E-Mail-Format, sichtbarkeitsbewusst).

- **UX [H]** Realistisch nicht in einer Sitzung schaffbar, aber nirgends steht, dass „Zwischenspeichern" nur lokal in diesem Browser gilt — kein Etappen-Hinweis, kein Gerätewechsel-Warnhinweis. Größtes Abbruch-/Datenverlust-Risiko des Bestands.
- **UX [H]** Z. 2298–2303/7202: IBANs, Salden, Schulden gehen als Klartext-JSON an formsubmit.co (ohne PDF-Anhang), ohne Transparenz im Datenschutz-Satz.
- **UX [M]** Z. 2011 vs. 2022–2031: Hinweis verspricht „Werte manuell überschreibbar", Summenfelder sind aber readonly.
- **UX [M]** Z. 1133 f.: Hilfetext „für den Word-Entwurf" (Kanzlei-Innensicht) im Mandantenmodus sichtbar.
- **UX [M]** Z. 936/1005: Einstieg „Antragsteller / Auskunftspflichtiger / Auskunftsberechtigter" — dichteste Fachterminologie ganz am Anfang.
- **UX [M]** Z. 2342 ff.: „kanzleiintern"-Link für jeden klickbar, Modus klebt per localStorage — kein Zugangsschutz.
- **UX [G]** Anzahl-Radios verwerfen Blockdaten beim Verringern; Telefon-Pflicht (inkonsistent).
- **Überflüssig [M]** Z. 1632–1713: 6 fest verdrahtete Wertsachen-Kategorien à 2 Felder — Freitext + Gesamtwert genügt. **[G]** Verfahrenskosten-Felder (kennt der Mandant nie); immaterielle Rechte in 3 Kategorien.
- **Fehlt [M]** Hausrat/Wohnungseinrichtung als eigene Position (im notariellen Verzeichnis stets aufzuführen — Rückfrage praktisch immer); Zweckfrage bei „kein Pflichtteilsberechtigter" (§ 260 vs. § 2314 BGB, bestimmt Form und Kosten); eingetragene Lebenspartnerschaft im Familienstand-Select. **[G]** Digitale Vermögenswerte (Krypto, PayPal) nirgends erwähnt.

### Immobilien

#### immobilienkauf_1.html
Fachlich vollständigstes Immobilienformular (Steuer-ID, Verkäufer-Bank, Abt. II/III, Miete, Inventar, Makler, GwG, WEG-Verwalter, ETW/bebaut/unbebaut/Teilfläche); einziges mit E-Mail-Regex; sendet PDF als Anhang. ~85–120 Felder sichtbar.

- **UX [H]** Intro Z. 443–449: Keine Anleitung, wer ausfüllt und dass Angaben der Gegenseite offenbleiben dürfen — Käufer kennt Steuer-ID/IBAN/Güterstand des Verkäufers nicht → Abbruch oder Fantasiewerte. Rollenfrage erst am Ende (Z. 1289), „Makler" fehlt als Rolle.
- **UX [M]** Unerklärte Begriffe an Risiko-Stellen: „Notaranderkonto" (Z. 1003), „Vormerkung" (Z. 1038); riskante Optionen nur mit „(empfohlen)" bei der sicheren Variante markiert.
- **UX [M]** Z. 1415–1419: Steuer-ID-Hint erklärt Format statt Zweck (Pflicht der Veräußerungsanzeige §§ 18, 20 GrEStG) → Feld bleibt aus Misstrauen leer.
- **UX [M]** Kein „Anschrift wie Verkäufer 1" / „miteinander verheiratet" — Ehepaare erfassen alles doppelt.
- **UX [G]** 10er-Radioleisten für Beteiligtenzahl; generischer Fehler-Toast.
- **Überflüssig [M]** Rücklage doppelt (Z. 704–707 „Erhaltungsrücklage" + Z. 709–712 „Instandhaltungsrücklage" — seit WEMoG derselbe Begriff); Stellplatz doppelt (Z. 762–776 + 778–801).
- **Überflüssig [G]** Exposé-Felder ohne Vertragsrelevanz (Wohnfläche, Zimmer, Hausgeld, Besichtigungsdatum); „Kontoinhaber" + „Abweichender Kontoinhaber".
- **Fehlt [M]** Steuernummer + Finanzamt im Gesellschafts-Block (Veräußerungsanzeige verlangt sie bei Gesellschaften); E-Mail der Parteien optional, obwohl Entwurfsversand „per E-Mail" Default ist.
- **Fehlt [G]** Name der finanzierenden Bank bei „Finanzierung: ja" (Belastungsvollmacht/Terminplanung); Erschließungs-/Anliegerbeiträge bei unbebaut/Teilfläche.

#### grundschuldbestellung.html
Bogen ausdrücklich für Privatgläubiger; schlank (~55–60 Felder), aber ohne Kostenhinweis und ohne PDF-Anhang beim Direktversand.

- **UX [H]** Z. 424: Der Regelfall — Grundschuld für die finanzierende Bank (Bankformular!) — hat keinen Wegweiser; Bankkunden füllen zwangsläufig das falsche Formular aus. Prominenter Hinweis an den Kopf.
- **UX [H]** Z. 647–654: Zwangsvollstreckungsunterwerfung („in das gesamte Vermögen") als nackte Checkboxen ohne jede Erläuterung der Tragweite — folgenschwerste Entscheidung des Formulars.
- **UX [M]** „Pfandbesitz" (Z. 434, 500) ist antiquierter Jargon; Brief-/Buchgrundschuld ohne Erklärung/Empfehlung; Zins-Platzhalter „z.B. 5" provoziert Verwechslung Darlehens- vs. dinglicher Zins (üblich 12–18 %).
- **UX [G]** „Rangstelle" unerklärt (Info-Box aus grunddienstbarkeit fehlt gerade hier).
- **Überflüssig [M]** Vollständige Personenblöcke für Gläubiger (Geburtsname, -ort, Familienstand, Staatsangehörigkeit) — § 15 GBV braucht Name/Geburtsdatum/Wohnort. **[G]** Objektart-Detail unbebaut (Garten/Wiese/Wald), Baujahr.
- **Fehlt [H]** Eigentümer ≠ Schuldner (Drittsicherheit, z. B. Eltern): Besteller ist der Eigentümer, wird aber nur als Freitext erfasst (Z. 596–599) — Personendaten des eigentlichen Urkundsbeteiligten fehlen. Frage + bedingter Personenblock.
- **Fehlt [M]** Kosten-/Beauftragungshinweis. **[G]** Terminwunsch.

#### grunddienstbarkeit.html
7 Abschnitte, gutes Intro (herrschend/dienend erklärt), beide Grundstücke grundbuchmäßig erfasst. Aber: keine einzige Pflichtangabe zur Grundstücks-Identifikation.

- **UX [H]** Abschnitt II (Z. 493–571): nur optionale Grundbuchdaten, KEIN Adress-/Lagefeld — Formular ist absendbar, ohne dass das Notariat erfährt, um welche Grundstücke es geht.
- **UX [M]** Lageplan nur als Termin-Beilage erwähnt (Z. 620–622) — für den Entwurf vorher nötig; „Dokumente einreichen"-Infobox der Schwesterformulare fehlt.
- **UX [M]** Sende-Overlay mit Platzhalter-Icons „PDF", „>", „@", „DL" (Z. 1444 ff.) — wirkt defekt.
- **UX [G]** Rang-Belehrung juristisch dicht, mit Grammatikfehler; max. 2 Eigentümer je Grundstück (Erbengemeinschaften nicht abbildbar).
- **Überflüssig [M]** Voller 14-Felder-Personendatensatz auch für Eigentümer des HERRSCHENDEN Grundstücks — dort genügen Name/Kontakt (Recht ist subjektiv-dinglich).
- **Fehlt [H]** Entgelt (unentgeltlich / Einmalbetrag / wiederkehrend) — Kerninhalt, praktisch immer Nachfrage.
- **Fehlt [H]** Wertangabe (GNotKG) — Standardnachfrage in jeder Akte.
- **Fehlt [M]** Rangrücktritt vorrangiger Grundpfandgläubiger (Bank) — trotz eigener Rang-Warnbox keine Anschlussfrage.

#### grundstuecksueberlassung.html
Klassische Überlassung im Familienkreis mit umfangreichem Gegenleistungskatalog; Validierung sauber; sendet PDF als Anhang. ~75/>300 Felder.

- **UX [H]** Z. 1036–1094: Nießbrauch und Wohnungsrecht als zwei getrennte Ja/Nein-Abschnitte ohne Erklärung des Unterschieds — Laie kreuzt im Zweifel beides an (schenkung.html löst es besser kombiniert).
- **UX [H]** Z. 1046: „ordentliche vs. außerordentliche Lasten" (§ 1041 BGB) ohne Beispiel — für Laien nicht beantwortbar.
- **UX [M]** Z. 548/569: „Abteilung II/III" ohne „Weiß ich nicht"-Option; Z. 1254: kostenpflichtige Beauftragung ist Absende-Pflicht — kein unverbindlicher Erstkontakt möglich; Z. 1105–1110: Begriffsbruch „Beschenkter" statt „Erwerber"; Z. 1556–1571: Personenzahl-Verringerung löscht Daten ohne Rückfrage.
- **UX [G]** Nur-leer-Validierung (keine E-Mail/IBAN/Steuer-ID-Formatprüfung); „Veräußerer/Erwerber" statt laienfreundlicher „Übergeber/Übernehmer".
- **Überflüssig [M]** Bankverbindung (5 Felder inkl. BIC) immer sichtbar statt an „Auszahlung = ja" gekoppelt. **[G]** Baujahr; Grundbuchmaske 3×20 Flurstücke.
- **Fehlt [H]** Verkehrswert (GNotKG + Schenkungsteuer-Anzeige § 34 ErbStG) — Nachfassen in jedem Fall.
- **Fehlt [H]** Vorschenkungen der letzten 10 Jahre (§ 14 ErbStG) — schenkung.html hat den Block, hier fehlt er.
- **Fehlt [M]** Weitere Kinder + Anrechnungs-/Ausgleichungsbestimmung (§§ 2050, 2315 BGB); § 1365-Frage („im Wesentlichen gesamtes Vermögen?"); Pflege-Ja/Nein ohne jedes Detailfeld.

#### schenkung.html
Schlankes Schenkungsformular für Geld/Anteile/Immobilien/Sonstiges — überschneidet sich bei Immobilien vollständig mit der Überlassung, bietet dafür aber nur einen Bruchteil der Abfragen; keine Beauftragung, kein Terminwunsch, kein Kostenhinweis; Versand ohne PDF-Anhang.

- **UX [H]** Sternchen an Beteiligten-Namen ohne required/Validierung (Z. 260 f., 309 f., 508 f.) — ohne einen einzigen Namen absendbar.
- **UX [H]** Z. 171–180: Bei „Grundstück / Immobilie" kein Hinweis auf das Überlassungsformular — doppeltes Nachfassen vorprogrammiert.
- **UX [M]** Keine Beauftragung/Kostenhinweis/Terminwunsch (uneinheitlich zur Überlassung). **[G]** Max. 2 Schenker/Beschenkte (Überlassung: 3); Anrede nur Herr/Frau.
- **Überflüssig [G]** Ehevertrag/Güterstand des BESCHENKTEN (§ 1374 Abs. 2 BGB: Schenkung fällt ohnehin nicht in den Zugewinn).
- **Fehlt [H]** Wert des Schenkungsgegenstands (GNotKG + § 34 ErbStG).
- **Fehlt [M]** Belastungen bei Immobilie (Abt. II/III + Schicksal); Zweck/Anrechnung (§§ 1624, 2315, 2050 BGB) + weitere Kinder; Vorschenkungs-Block ohne 10-Jahres-Hinweis und nur 1 Eintrag.
- **Fehlt [G]** Strukturfelder bei Gesellschaftsanteilen (Firma, HRB, Nennbetrag) und Geld (Betrag/Zeitpunkt); Dolmetscher/Staatsangehörigkeit.

### Familie / Vorsorge

#### ehevertrag.html
7 Abschnitte; die durchgängige Option „Noch zu klären / Beratung gewünscht" und die Beauftragungs-Alternative (Auftrag vs. Vorabinformation) sind die besten Muster der Formularfamilie. ~48/~68 Felder; 11 Pflichtfelder.

- **UX [M]** Z. 704–725: Güterstands-Optionen („modifizierte Zugewinngemeinschaft", „Gütergemeinschaft", „Wahl-Zugewinngemeinschaft") ohne Ein-Satz-Erklärungen — die zentrale Weiche ist für Laien nicht informiert wählbar; Unteroptionen sind reines Juristendeutsch.
- **UX [M]** Beauftragungs-Pflichtfeld ohne Sternchen (Z. 987–993); E-Mail nur auf „nicht leer" geprüft; Ausfüller-Daten trotz Identität mit Ehegatte 1 doppelt einzutippen.
- **UX [G]** Z. 463–479: „Anlass: vor der Eheschließung" und „Sind Sie bereits verheiratet?" überlappen sich — widersprüchliche Kombinationen möglich.
- **Überflüssig [M]** Z. 575–584/646–655: Geburtsstandesamt + Geburtenregisternummer beider — für einen Ehevertrag ohne Registerrelevanz. **[G]** Nettoeinkommen beider im Erstkontakt.
- **Fehlt [H]** Kinder (vorhanden/geplant): nirgends erfragt — für Wirksamkeitskontrolle (§ 138 BGB, Kernbereichslehre), Unterhalt und Pflichtteil fragt das Notariat praktisch immer nach.
- **Fehlt [M]** Reinvermögens-Größenordnung (Spannen genügen; § 100 GNotKG); Auslandsbezug-Folgefragen bei ausländischer Staatsangehörigkeit (Rechtswahl Art. 22 EuGüVO).

#### scheidungsvereinbarung.html
Umfangreichstes Familienformular (8 Abschnitte, dynamische Kinderblöcke mit Datenerhalt); deckt den Kanon einer Scheidungsfolgenvereinbarung weitgehend ab; Tonalität angenehm neutral.

- **UX [H]** Auto-Save + Auto-Restore ohne jeden Hinweis: In Trennungssituationen teilen sich Ehegatten oft noch einen PC — der andere kann den kompletten Stand (Einkommen, Konten, Unterhaltsvorstellungen) einsehen. Hinweis/Opt-in nötig.
- **UX [M]** Unklare Ausfüllperspektive („Ehegatte 1/2" ohne „Wer füllt aus?"); Nettoeinkommen beider unkonditioniert im Personen-Abschnitt.
- **UX [G]** „Wer hat die Scheidung eingereicht?" thematisch falsch platziert; Meta-Infobox erklärt Formularmechanik statt Inhalt.
- **Überflüssig [M]** Geburtsstandesamt/-registernummer beider (Z. 491–500/564–573) — irrelevant; Eheregister wird separat korrekt erfragt. **[G]** Eigener Fahrzeuge-Unterabschnitt.
- **Fehlt [H]** Bei eingereichter Scheidung: Familiengericht, Aktenzeichen, beteiligte Anwälte — für Abstimmung mit dem Verbundverfahren (§§ 6–8 VersAusglG) praktisch immer nachzufragen.
- **Fehlt [M]** VA-Ausschluss ohne Warnhinweis zur gerichtlichen Inhaltskontrolle (ehevertrag.html hat ihn — inkonsistent); bei Immobilien-„Übertragung an Ehegatte 1/2" keine Frage nach Ausgleichszahlung und Schuldübernahme/Grundschuld-Freistellung. **[G]** Erb-/Pflichtteilsverzicht als üblicher Baustein nicht angeboten.

#### adoption.html
6 Abschnitte; positiv: Adoptionsart als erste Frage, eigene Kinder beider Seiten erfragt, konkrete Dokumentenliste.

- **UX [H]** Z. 462–469: „Stiefkindadoption" als dritte, EXKLUSIVE Option neben Minderjährigen-/Volljährigenadoption — die Dimensionen überschneiden sich aber (Stiefkind kann volljährig sein). Wer „Stiefkind" wählt, sieht die Volljährigen-Zusatzfelder nie.
- **UX [H]** Z. 796–916: Einwilligung beider leiblicher Eltern wird UNABHÄNGIG von der Adoptionsart abgefragt — bei Volljährigenadoption ist sie gar nicht erforderlich (§§ 1767 ff. BGB); bei Stiefkindadoption fehlt die Klarstellung, dass ein „leiblicher Elternteil" der eigene Ehegatte ist.
- **UX [M]** „Pflegschaftsbeziehung" (Z. 494–506) terminologisch falsch (gemeint: Pflegeverhältnis/Pflegekind); Erklärung Volladoption vs. schwache Adoption kommt erst nach der Auswahl.
- **UX [G]** Durchgängige „Kind"-Terminologie auch bei 30- bis 50-jährigen Anzunehmenden.
- **Überflüssig [G]** Geschlecht des Anzunehmenden (steht auf der Geburtsurkunde); Aktenzeichen der Vermittlungsstelle.
- **Fehlt [H]** Bei Volljährigenadoption: Motiv + Dauer/Entstehung des Eltern-Kind-Verhältnisses (sittliche Rechtfertigung § 1767 Abs. 1 BGB — das Gericht prüft genau das, inkl. Erbschaftsteuer-Motiven).
- **Fehlt [M]** Einwilligung des Ehegatten des volljährigen Anzunehmenden (§ 1749 Abs. 2 BGB); Ehegatte des Annehmenden bei „Einzelperson + verheiratet" (§§ 1741 Abs. 2, 1749 Abs. 1 BGB) — keine Folgefrage, keine Daten. **[G]** Kein Mindestalter-Hinweis (§ 1743 BGB).

#### vorsorgevollmacht.html
Kompaktestes Formular (5 Abschnitte, bis 5 Bevollmächtigte); guter ZVR-Hinweis mit Gebühr; Entwurfsversand-Auswahl vorbildlich.

- **UX [M]** Z. 585–591: Rangfolge als Nummern-Freitext („1, 3, 2") — abstrakt und fehleranfällig; besser Auswahl je Person (Haupt-/Ersatzbevollmächtigter).
- **UX [M]** Ehegatten-Widerrufsfrage erscheint immer, auch bei Ledigen mit einem Bevollmächtigten.
- **UX [G]** Anrede nur Herr/Frau und als einziges Formular Pflicht (adoption bietet „divers" — inkonsistent); Abschnitt III besteht aus einer einzigen Frage; Vollmachtgeber/Ausfüller ohne Übernahmefunktion.
- **Überflüssig [M]** Familienstand jedes Bevollmächtigten (bis 5×) — rechtlich ohne Relevanz. **[G]** Telefon/E-Mail jedes Bevollmächtigten nicht als optional gekennzeichnet.
- **Fehlt [H]** Einzel- oder Gesamtvertretung bei mehreren Bevollmächtigten — DIE Grundsatzfrage jeder Vollmachtgestaltung; „Rangfolge ja/nein" deckt nur das Ersatz-Modell ab. Bei 2+ Bevollmächtigten immer Rückfrage.
- **Fehlt [M]** Umfang/Einschränkungen (Erwartungsmanagement Generalvollmacht: §§ 1829 Abs. 5, 1831 Abs. 4 BGB, § 181 BGB, Schenkungen, Geltung über den Tod hinaus — ein Erklärsatz + Freitext genügt); zweiter Vollmachtgeber für den häufigsten Fall wechselseitiger Ehegatten-Vollmachten. **[G]** Betreuungsverfügung als Kombi-Option; Geburtsdatum des Vollmachtgebers nicht Pflicht (für Urkunde/ZVR nötig).

### Gesellschaftsrecht

#### unternehmensgruendung.html
GmbH-/UG-Gründung, 5 Abschnitte; fachlich reifstes Gesellschaftsformular mit vielen guten Hilfetexten (UG-Nachteile, Musterprotokoll-Grenzen); GwG-Fragen vorhanden; Versand multipart mit PDF.

- **UX [H]** Z. 771–994: Kein einziges Gründerfeld ist Pflicht — absendbar ohne Gründernamen.
- **UX [M]** Musterprotokoll-Warnung (max. 3 Gesellschafter, 1 GF) nur statischer Text — keine aktive Prüfung bei 4 Gründern/2 GF; „Weitere Angaben (GwG)" unerklärt und Dolmetscher/Einschränkung falsch dort einsortiert (je Gründer statt global).
- **UX [G]** E-Mail-Einverständnis vs. Entwurfsversand „per E-Mail" ohne Logikprüfung; „Stückelung der Geschäftsanteile" ohne Hint.
- **Überflüssig [M]** Ehevertrag + Auslandsbezug je verheiratetem Gründer (bei Bargründung praktisch nie entscheidungserheblich, § 1365 greift quasi nie). **[G]** Geburtsname der Gründer.
- **Fehlt [M]** Nennbeträge der übernommenen Anteile je Gründer (§ 3 Abs. 1 Nr. 4 GmbHG) — nur Prozent wird abgefragt, Rundungsfragen (3×1/3 von 25.000) erzwingen Rückfrage; bei Gründer = Gesellschaft: wirtschaftlich Berechtigte (§ 3 GwG) + handelnde Person mit Vertretungsnachweis.
- **Fehlt [G]** Ausweichfirma; Bar-/Sacheinlage-Frage (UG: § 5a Abs. 2 GmbHG!); Info zur § 6-GmbHG-Versicherung des GF.

#### anteilskauf.html
6 Abschnitte, deutlich schlanker; ohne Beauftragung/Terminwunsch/GwG; Versand JSON ohne PDF-Anhang.

- **UX [H]** Z. 756/763: Parteinamen mit Sternchen ohne required — Kern-Personendaten leer absendbar.
- **UX [M]** Z. 548–557: Zahlungsoption „Überweisung innerhalb X Tage" mit Platzhalter „X" ohne Folgefeld; Ratenzahlung/Sonstige ohne Freitext; max. 2 Verkäufer/2 Käufer ohne Ausweichhinweis; Vorkaufsrechte/Vinkulierung ohne Hint („steht in der Satzung") und ohne „weiß nicht"-Option.
- **UX [G]** Overlay verspricht PDF-Übermittlung, gesendet wird nur die Datentabelle.
- **Überflüssig [G]** Steuer-ID der Parteien (keine Meldepflicht wie bei Grundstücken); Stammkapital (bei HRB-Nr. selbst abrufbar).
- **Fehlt [H]** Mehrere Geschäftsanteile: Sektion bildet nur EINEN Anteil ab (eine Nr., ein Nennbetrag) — seit MoMiG bestehen Beteiligungen fast immer aus mehreren nummerierten Anteilen (§ 40 GmbHG); bei 2 Verkäufern keine Zuordnung möglich. Ohne lfd. Nummern gem. Gesellschafterliste keine Urkunde — Nachfassen ist Regelfall.
- **Fehlt [M]** Fälligkeit/Zahlungsweg des Kaufpreises; Beauftragungsklausel + Terminwunsch (Angleichung an Schwesterformulare); GwG-Block (PEP, fremde Rechnung, wirtschaftlich Berechtigte) — beim Anteilserwerb identifizierungspflichtig wie bei der Gründung.
- **Fehlt [G]** § 1365-Folgefrage zum Familienstand; Rechtsform-Weiche (KG-Anteile sind formfrei — Fehleinsendungen vermeiden).

#### handelsregisteranmeldung.html
Sammel-Formular für alle HR-Anmeldungen; die Eingangs-Weiche (Erst/Änderung/Löschung) steuert aber fast nichts.

- **UX [H]** Z. 457–525 vs. 530–710: Anmeldungsart filtert nicht — wer nur eine Anschrift ändern will, muss Unternehmensgegenstand (Pflicht), Vertretungsregelung (Pflicht) und Gesellschafterblöcke durchlaufen. Für den häufigsten Fall (kleine Änderung) massiv überdimensioniert.
- **UX [H]** Z. 466/656/794 + 1583–1591: Die drei Pflicht-Radios (Anmeldungsart, Vertretung, Beauftragung) ohne Default werden von der Validierung NIE geprüft (prüft nur f.value) — Einsendung ohne Anmeldungsart und Beauftragung möglich; GF-/Gesellschafter-Sternchen ohne required.
- **UX [M]** Z. 1048–1061: Personenzahl-Wechsel löscht alle eingegebenen Blockdaten kommentarlos (Schwesterformulare retten sie); Einzelkaufmann: „Abschnitt entfällt" laut Infobox, aber Gesellschafterzahl min. 1 Pflicht.
- **UX [G]** „Prokurist" doppelt (GF-Funktions-Select + eigene Sektion); Einzel-/Gesamt-/Filialprokura unerklärt; Overlay verspricht PDF, sendet Tabelle.
- **Überflüssig [H]** Sektion II weitgehend + Sektion IV komplett bei Änderung/Löschung (bei bekannter HRB-Nr. aus Register/Gesellschafterliste abrufbar) — verdoppelt die Ausfüllzeit ohne Informationsgewinn. **[M]** Geschäftsjahr. **[G]** „Anteil am Stammkapital" + „Stammeinlage" nebeneinander.
- **Fehlt [H]** Detailfelder je Änderungsart: Checkboxen erfassen nur DASS geändert wird, nie WAS (wer scheidet als GF aus, wer kommt, neuer Sitz, neue Firma, neuer Kapitalbetrag, Beschlussdatum) — alles muss in „Anmerkungen"; Nachfassen bei praktisch jeder Änderungsanmeldung. Unklar zudem, ob Sektionen den ALTEN oder NEUEN Zustand abbilden sollen.
- **Fehlt [M]** HRB-Nr./Registergericht bei Änderung/Löschung nur optional — sollte dort Pflicht sein (im Gegenzug Rest entfallen); Kommanditisten mit Hafteinlagen für KG-Anmeldungen (Rechtsform-Auswahl bietet KG an!).
- **Fehlt [G]** Wer zeichnet die Anmeldung (Terminplanung); Info zur § 6-GmbHG-Versicherung bei GF-Neubestellung.

### Register / Beglaubigung

#### gbr_register.html
eGbR-Anmeldung (MoPeG), 5 Abschnitte; fachlich das reifste Register-Formular (Gesellschaftsvertrag, Grundbesitz mit Berichtigungshinweis, GmbH-Beteiligungen, § 720 BGB, § 181, Transparenzregister-Hinweis).

- **UX [H]** Z. 861–868/1024–1035/1526–1548: Bei Gesellschafter = „Juristische Person" bleiben die ausgeblendeten Vor-/Nachname-Felder required; Validierung prüft ohne Sichtbarkeits-Check → **Formular nicht absendbar**, Fehlermeldung zeigt auf unsichtbares Feld (Scroll ins Leere). [Verifiziert am Code.]
- **UX [M]** Änderungs-/Löschungsweiche blendet nur Zusatzfelder ein, reduziert nichts — bei Anschriftsänderung bleiben Zweck + 2 volle Gesellschafterblöcke Pflicht; bei Gesellschafterwechsel unklar, ob alter oder neuer Bestand einzutragen ist.
- **UX [G]** „öffentliche Beglaubigung"/„Gesamtvertretung" ohne praktische Konsequenz-Erklärung (alle müssen persönlich mit Ausweis erscheinen); Anzahl als Radio-Reihe statt „+ hinzufügen" (immerhin mit Datenerhalt).
- **Überflüssig [G]** „Sonstige Anmerkungen zu Gesellschafter X" in jedem Block (zusätzlich zum globalen Feld); E-Mail/Telefon jedes Gesellschafters.
- **Fehlt [H]** Anlass + Zieltermin der Eintragung (freiwillig / anstehendes Grundstücksgeschäft / GmbH-Beteiligung / Erbfall): Wegen Voreintragungserfordernis (§ 47 Abs. 2 GBO) hängt die gesamte Terminkette davon ab — oft wartet ein beurkundeter Kaufvertrag darauf.
- **Fehlt [M]** Bei „Gesellschafterwechsel": wer tritt ein/aus (Datum, Rechtsgrund); Terminfähigkeit aller Gesellschafter (§ 707 Abs. 4 BGB: alle müssen anmelden — getrennte Termine nötig?).

#### vereinsregister.html
5 Abschnitte; die Anmeldeart-Weiche existiert, steuert aber fast nichts — Neugründung und Vorstandswechsel sehen dasselbe Formular.

- **UX [H]** Z. 829–836: Vorstands-Vor-/Nachname mit Sternchen, aber OHNE required — Anfrage ohne einen einzigen Vorstandsnamen absendbar. [Verifiziert am Code.]
- **UX [H]** Z. 464–471: Anmeldeart keine echte Weiche — bei „Vorstandsänderung" unklar, ob neuer Gesamtvorstand oder nur Neuzugänge einzutragen sind; Vereinszweck bleibt auch bei reinem Vorstandswechsel Pflicht; Abschnitt IV heißt bei Neugründung fälschlich „Mitgliederversammlung" (statt Gründungsversammlung).
- **UX [M]** „Datum der letzten Satzungsänderung" passt nicht zur Neugründung; „Satzung vorhanden: Nein" bei Neugründung löst keine Warnung aus (ohne Satzung keine Eintragung).
- **UX [G]** § 181 ohne den Hilfetext des GbR-Formulars — ausgerechnet bei der am wenigsten vorgebildeten Zielgruppe; „Beisitzer" wählbar ohne Hinweis, dass nur der § 26-Vorstand eingetragen wird.
- **Überflüssig [G]** Gemeinnützigkeit (Finanzamts-Thema; wenn behalten, dann mit Hinweis „nur für Gebührenbefreiungs-Prüfung"); „Wahl durch Mitglieder-/Delegiertenversammlung" (steht in der einzureichenden Satzung).
- **Fehlt [H]** Vorstandswechsel-Details: wer ausgeschieden (Name, Datum), wer neu bestellt, Wiederwahl? — die Änderungsanmeldung besteht genau aus dieser Differenz; ohne sie immer Nachfassen.
- **Fehlt [M]** Neugründung: kein Hinweis auf 7 Gründungsmitglieder (§ 56 BGB) und das von 7 Mitgliedern unterzeichnete Gründungsprotokoll/Satzung (§ 59 Abs. 3 BGB) — häufigster Zurückweisungsgrund der Registergerichte; „Wer erscheint zur Beglaubigung?" (§§ 26, 77 BGB: vertretungsberechtigte Zahl!).

#### unterschriftsbeglaubigung.html
Kompaktestes Formular (3 Abschnitte, 1–5 Unterzeichner) — angenehm kurz, aber fachlich das dünnste: Identitäts-, Auslands- und Abgrenzungsfragen fehlen komplett; kein Kostenhinweis.

- **UX [M]** „Nein – Unterschrift wird anerkannt" (Z. 517–523) ist unerklärter Fachjargon (§ 40 BeurkG); keine Abgrenzung zur beglaubigten Abschrift/Kopie — wer eine Kopiebeglaubigung braucht, füllt das falsche Formular aus.
- **UX [G]** Personen 2–5 ohne jedes Pflichtfeld (leere Blöcke werden mitgesendet); „Ausfertigungen" (Z. 525–534) ist falsche Urkunden-Terminologie (gemeint: Anzahl Exemplare).
- **Überflüssig [G]** „Wurde das Dokument bereits erstellt?" ohne Konsequenz (Infobox sagt ohnehin pauschal „mitbringen").
- **Fehlt [H]** Ausweisdokument: kein Feld, kein Hinweis — für die Identitätsfeststellung (§ 40 i. V. m. § 10 BeurkG) zwingend; geplatzte Termine wegen abgelaufener Ausweise sind Alltag.
- **Fehlt [H]** Auslandsverwendung („In welchem Land?"): steuert Apostille/Legalisation, ggf. zweisprachigen Vermerk und den gesamten Ablauf — klassische Pflicht-Rückfrage.
- **Fehlt [M]** Dokumentsprache + Blanko-Hinweis (§ 40 Abs. 2, 3 BeurkG); bei Dokumentart „HR-/Vereinsregisteranmeldung" Umleitung auf die Spezialformulare bzw. Registerdaten-Felder.

---

*Methodik: 7 parallele Review-Agenten (vollständige Datei-Lektüre aller 20 Formulare, 46.461 Zeilen), Querschnittsprüfung Mobile/Viewport zentral, kritische Einzelbefunde (gbr_register-Blocker, vereinsregister-required) am Code verifiziert. Zeilennummern: Working Tree 03.07.2026.*
