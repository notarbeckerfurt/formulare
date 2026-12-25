# Feldschema nachlassverzeichnis.html

Automatisch generiert aus dem Formular (`scripts/generate_schema.py`) — nicht von Hand pflegen.

## Formatregeln

| Feldtyp | JSON-Wert | Beispiel |
|---|---|---|
| `date` | ISO-String `YYYY-MM-DD` (das Formular zeigt ihn deutsch an) | `"2026-03-12"` |
| Euro-Betrag | String in deutscher Notation, ohne €-Zeichen | `"15.432,10"` |
| `radio` / `select` | exakt einer der erlaubten Werte (Spalte „Werte") | `"ja"` |
| `checkbox` | `true` (nur setzen, wenn zutreffend; sonst weglassen) | `true` |
| `text` / `textarea` | String | `"AG Erfurt"` |

## Dynamische Blöcke (nummerierte Felder)

Felder folgen dem Muster `<prefix>_<N>_<feld>` mit N = 1, 2, 3 … Zusätzlich MUSS
`anz_<gruppe>` auf die höchste verwendete Nummer gesetzt werden (als String, z. B. `"2"`),
und das Steuerfeld der Gruppe auf `"ja"` — sonst bleiben die Blöcke im Formular unsichtbar.

### `erbe_N_*` — anz_erben = Anzahl (max. 10) (kein Steuerfeld, Blöcke immer sichtbar)

| Feld | Typ | Label | Werte |
|---|---|---|---|
| `erbe_N_vorname` | text | Vorname |  |
| `erbe_N_nachname` | text | Nachname |  |
| `erbe_N_geburtsname` | text | Geburtsname |  |
| `erbe_N_geburtsdatum` | date | Geburtsdatum |  |
| `erbe_N_geburtsort` | text | Geburtsort |  |
| `erbe_N_strasse` | text | Straße und Hausnummer |  |
| `erbe_N_plz_ort` | text | PLZ / Ort |  |
| `erbe_N_erbquote` | text | Erbquote |  |

### `grundbesitz_N_*` — anz_grundbesitz = Anzahl (max. 10), Steuerfeld `grundbesitz_vorhanden` = `ja`

| Feld | Typ | Label | Werte |
|---|---|---|---|
| `grundbesitz_N_amt` | text | Grundbuchamt |  |
| `grundbesitz_N_blatt` | text | Blatt / Band |  |
| `grundbesitz_N_gemarkung` | text | Gemarkung |  |
| `grundbesitz_N_flur` | text | Flur / Flurstück |  |
| `grundbesitz_N_art` | text | Art der Immobilie / Lage |  |
| `grundbesitz_N_wert` | text | Geschätzter Verkehrswert (EUR) |  |

### `bankkonto_N_*` — anz_bankkonten = Anzahl (max. 10), Steuerfeld `bankkonten_vorhanden` = `ja`

| Feld | Typ | Label | Werte |
|---|---|---|---|
| `bankkonto_N_bank` | text | Bankbezeichnung |  |
| `bankkonto_N_iban` | text | IBAN |  |
| `bankkonto_N_art` | select | Art des Kontos | `girokonto` / `sparkonto` / `tagesgeld` / `festgeld` / `sonstiges` |
| `bankkonto_N_eg` | select | Einzel- oder Gemeinschaftskonto | `einzelkonto` / `gemeinschaftskonto` |
| `bankkonto_N_betrag` | text | Kontostand zum Todestag (EUR) |  |

### `depot_N_*` — anz_depots = Anzahl (max. 8), Steuerfeld `depots_vorhanden` = `ja`

| Feld | Typ | Label | Werte |
|---|---|---|---|
| `depot_N_institut` | text | Depotführendes Institut |  |
| `depot_N_nummer` | text | Depot-Nummer |  |
| `depot_N_wert` | text | Depotwert zum Todestag (EUR) |  |

### `kfz_N_*` — anz_kfz = Anzahl (max. 6), Steuerfeld `kfz_vorhanden` = `ja`

| Feld | Typ | Label | Werte |
|---|---|---|---|
| `kfz_N_typ` | text | Typ / Modell |  |
| `kfz_N_kennzeichen` | text | Kennzeichen |  |
| `kfz_N_baujahr` | text | Baujahr |  |
| `kfz_N_km` | text | Kilometerstand |  |
| `kfz_N_wert` | text | Geschätzter Wert (EUR) |  |

### `forderung_N_*` — anz_forderungen = Anzahl (max. 8), Steuerfeld `forderungen_vorhanden` = `ja`

| Feld | Typ | Label | Werte |
|---|---|---|---|
| `forderung_N_schuldner` | text | Schuldner (Name / Firma) |  |
| `forderung_N_rechtsgrund` | text | Rechtsgrund der Forderung |  |
| `forderung_N_betrag` | text | Forderungsbetrag (EUR) |  |

### `schenkung_N_*` — anz_schenkungen = Anzahl (max. 10), Steuerfeld `schenkungen_vorhanden` = `ja`

| Feld | Typ | Label | Werte |
|---|---|---|---|
| `schenkung_N_typ` | select | Art der Zuwendung | `schenkung` / `gemischte_schenkung` / `ueberlassung` / `erlass` / `lebensversicherung` / `ausgleichspflichtig` / `pflichtschenkung` / `sonstige` |
| `schenkung_N_empfaenger` | text | Empfänger / Begünstigter |  |
| `schenkung_N_gegenstand` | text | Zuwendungsgegenstand |  |
| `schenkung_N_wert` | text | Wert der Zuwendung (EUR) |  |
| `schenkung_N_datum` | date | Datum der Zuwendung |  |
| `schenkung_N_notar` | text | Notar / Urkundenrolle |  |
| `schenkung_N_urnr` | text | UR-Nr. |  |
| `schenkung_N_details` | textarea | Weitere Umstände |  |

## Statische Felder

Spalte „sichtbar wenn": Bedingung, ohne die das Feld im Formular (und damit in PDF/Word) nicht erscheint.

### § Verfahrensdaten (nur intern)

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `ur_nr` | text | UR-Nr. |  |  |
| `ur_jahr` | text | Jahr |  |  |
| `aktenzeichen` | text | Aktenzeichen |  |  |
| `verhandlungsort` | text | Verhandlungsort |  |  |
| `verhandlungsdatum` | date | Verhandlungsdatum |  |  |
| `notar_name` | text | Name des Notars |  |  |
| `notar_amtssitz` | text | Amtssitz |  |  |
| `bearbeiter` | text | Bearbeiter/in (Kürzel) |  |  |
| `ausweisdokument` | select | Ausweisdokument der Erschienenen | `g\u00fcltiger Personalausweis` / `g\u00fcltiger Reisepass` / `amtliche Bekanntheit` |  |

### I. Antragsteller / Auskunftspflichtiger

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `antragsteller_vorname` | text | Vorname |  |  |
| `antragsteller_nachname` | text | Nachname |  |  |
| `antragsteller_geschlecht` | radio | Geschlecht | `m` / `w` |  |
| `antragsteller_geburtsname` | text | Geburtsname |  |  |
| `antragsteller_geburtsdatum` | date | Geburtsdatum |  |  |
| `antragsteller_strasse` | text | Straße und Hausnummer |  |  |
| `antragsteller_plz_ort` | text | PLZ / Ort |  |  |
| `antragsteller_telefon` | tel | Telefon |  |  |
| `antragsteller_email` | email | E-Mail |  |  |
| `antragsteller_verhaeltnis` | radio | Verhältnis zum Erblasser | `erbe` / `miterbe` / `testamentsvollstrecker` / `nachlassverwalter` / `sonstiges` |  |

### I. Auskunftsberechtigter (Pflichtteilsberechtigter)

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `hat_auskunftsberechtigten` | radio | Wurde das Nachlassverzeichnis von einem Pflichtteilsberechtigten verlangt? | `ja` / `nein` |  |
| `auskunft_vorname` | text | Vorname |  | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `auskunft_nachname` | text | Nachname |  | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `auskunft_strasse` | text | Straße und Hausnummer |  | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `auskunft_plz_ort` | text | PLZ / Ort |  | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `pflichtteil_grund` | radio | Pflichtteilsrecht aufgrund von | `enterbung` / `ausschlagung` / `sonstiges` | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `auskunft_anwalt` | text | Rechtsanwalt / Bevollmächtigter des Auskunftsberechtigten |  | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `zuziehung_verlangt` | radio | Zuziehung bei der Aufnahme verlangt? | `ja` / `nein` / `unklar` | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `zuziehung_status` | select | Zuziehung / Terminstand | `nicht_verlangt` / `eingeladen` / `teilgenommen` / `verzicht` / `nicht_erschienen` / `offen` | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `zuziehung_details` | textarea | Zuziehung - Dokumentation |  | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `wertermittlung_verlangt` | radio | Wertermittlung verlangt? | `ja` / `nein` / `unklar` | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `wertermittlung_status` | select | Wertermittlung / Stand | `nicht_verlangt` / `offen` / `beauftragt` / `vorliegend` / `nicht_veranlasst` | `hat_auskunftsberechtigten` ∈ ['ja'] |
| `wertermittlung_details` | textarea | Wertermittlung - Dokumentation |  | `hat_auskunftsberechtigten` ∈ ['ja'] |

### II. Erblasser und Ehe-/Lebenspartner

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `erblasser_vorname` | text | Vorname |  |  |
| `erblasser_nachname` | text | Nachname |  |  |
| `erblasser_geschlecht` | radio | Geschlecht | `m` / `w` |  |
| `erblasser_geburtsname` | text | Geburtsname |  |  |
| `erblasser_geburtsdatum` | date | Geburtsdatum |  |  |
| `erblasser_sterbedatum` | date | Sterbedatum |  |  |
| `erblasser_geburtsort` | text | Geburtsort |  |  |
| `erblasser_sterbeort` | text | Sterbeort |  |  |
| `erblasser_staatsangehoerigkeit` | text | Staatsangehörigkeit |  |  |
| `erblasser_strasse` | text | Straße und Hausnummer |  |  |
| `erblasser_plz_ort` | text | PLZ / Ort |  |  |
| `erblasser_gewoehnlicher_aufenthalt` | text | Letzter gewöhnlicher Aufenthalt (nur falls abweichend von Meldeadresse) |  |  |
| `erblasser_familienstand` | select | Familienstand zum Zeitpunkt des Todes | `ledig` / `verheiratet` / `getrennt_lebend` / `geschieden` / `verwitwet` / `lebenspartnerschaft` |  |
| `ehepartner_vorname` | text | Vorname |  | `erblasser_familienstand` ∈ ['verheiratet', 'getrennt_lebend', 'geschieden', 'verwitwet', 'lebenspartnerschaft'] |
| `ehepartner_nachname` | text | Nachname |  | `erblasser_familienstand` ∈ ['verheiratet', 'getrennt_lebend', 'geschieden', 'verwitwet', 'lebenspartnerschaft'] |
| `ehepartner_geburtsdatum` | date | Geburtsdatum |  | `erblasser_familienstand` ∈ ['verheiratet', 'getrennt_lebend', 'geschieden', 'verwitwet', 'lebenspartnerschaft'] |
| `ehepartner_heiratsdatum` | date | Datum der Eheschließung |  | `erblasser_familienstand` ∈ ['verheiratet', 'getrennt_lebend', 'geschieden', 'verwitwet', 'lebenspartnerschaft'] |
| `ehepartner_gueterstand` | select | Güterstand | `zugewinngemeinschaft` / `guetertrennung` / `guetergemeinschaft` / `modifiziert` / `deutsch_franzoesisch` | `erblasser_familienstand` ∈ ['verheiratet', 'getrennt_lebend', 'geschieden', 'verwitwet', 'lebenspartnerschaft'] |
| `ehevertrag` | radio | Ehevertrag vorhanden? | `ja` / `nein` | `erblasser_familienstand` ∈ ['verheiratet', 'getrennt_lebend', 'geschieden', 'verwitwet', 'lebenspartnerschaft'] |

### III. Erbfolge

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `erbfolge_art` | radio | Art der Erbfolge | `gesetzlich` / `testament` / `erbvertrag` / `gemeinschaftliches_testament` |  |
| `verfuegung_datum` | date | Datum der Verfügung |  | `erbfolge_art` ∈ ['testament', 'erbvertrag', 'gemeinschaftliches_testament'] |
| `verfuegung_form` | radio | Art der Verfügung | `notariell` / `handschriftlich` | `erbfolge_art` ∈ ['testament', 'erbvertrag', 'gemeinschaftliches_testament'] |
| `verfuegung_urnr` | text | UR-Nr. |  | `erbfolge_art` ∈ ['testament', 'erbvertrag', 'gemeinschaftliches_testament'] |
| `verfuegung_notar` | text | Notar/in |  | `erbfolge_art` ∈ ['testament', 'erbvertrag', 'gemeinschaftliches_testament'] |
| `verfuegung_eroeffnet` | radio | Wurde die Verfügung eröffnet? | `ja` / `nein` / `weiss_nicht` | `erbfolge_art` ∈ ['testament', 'erbvertrag', 'gemeinschaftliches_testament'] |
| `eroeffnung_gericht` | text | Nachlassgericht |  | `verfuegung_eroeffnet` ∈ ['ja'] |
| `eroeffnung_aktenzeichen` | text | Aktenzeichen |  | `verfuegung_eroeffnet` ∈ ['ja'] |
| `erbschein_vorhanden` | radio | Liegt ein Erbschein vor? | `ja` / `nein` / `beantragt` |  |
| `erbschein_gericht` | text | Nachlassgericht |  | `erbschein_vorhanden` ∈ ['ja', 'beantragt'] |
| `erbschein_aktenzeichen` | text | Aktenzeichen |  | `erbschein_vorhanden` ∈ ['ja', 'beantragt'] |
| `anordnung_testamentsvollstreckung` | checkbox | Besondere Anordnungen |  |  |
| `anordnung_vor_nacherbfolge` | checkbox | Besondere Anordnungen |  |  |
| `testamentsvollstrecker_name` | text | Name des Testamentsvollstreckers |  | `anordnung_testamentsvollstreckung` ∈ [True] |

### IV. Erben

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `anz_erben` | radio | Anzahl der Erben | `1` / `2` / `3` / `4` / `5` / `6` / `7` / `8` / `9` / `10` |  |

### V. Aktivvermögen

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `privates_verzeichnis` | radio | Liegt ein privates Nachlassverzeichnis vor? | `ja` / `nein` |  |
| `auslandsvermoegen` | radio | Gibt es Auslandsvermögen? | `ja` / `nein` |  |
| `auslandsvermoegen_details` | textarea | Angaben zum Auslandsvermögen |  | `auslandsvermoegen` ∈ ['ja'] |
| `grundbesitz_vorhanden` | radio | Grundbesitz vorhanden? | `ja` / `nein` |  |
| `bankkonten_vorhanden` | radio | Bankkonten vorhanden? | `ja` / `nein` |  |
| `anz_bankkonten` | radio | Anzahl Konten | `1` / `2` / `3` / `4` / `5` / `6` / `7` / `8` / `9` / `10` |  |
| `depots_vorhanden` | radio | Wertpapierdepots vorhanden? | `ja` / `nein` |  |
| `anz_depots` | radio | Anzahl Depots | `1` / `2` / `3` / `4` / `5` / `6` / `7` / `8` |  |
| `unternehmen_vorhanden` | radio | Unternehmensbeteiligungen vorhanden? | `ja` / `nein` |  |
| `unternehmen_details` | textarea | Angaben zu Unternehmen / Beteiligungen |  | `unternehmen_vorhanden` ∈ ['ja'] |
| `unternehmen_summe` | text (€) | Gesamtsumme aller Unternehmensbeteiligungen (€) |  | `unternehmen_vorhanden` ∈ ['ja'] |
| `kfz_vorhanden` | radio | Kraftfahrzeuge vorhanden? | `ja` / `nein` |  |
| `anz_kfz` | radio | Anzahl Fahrzeuge | `1` / `2` / `3` / `4` / `5` / `6` |  |
| `bargeld_eur` | text (€) | Bargeld in EUR |  |  |
| `bargeld_fremdwaehrung` | text | Bargeld in anderen Währungen |  |  |
| `bargeld_fremdwaehrung_eur` | text (€) | Fremdwährung Gegenwert in EUR (geschätzt) |  |  |
| `versicherungen_vorhanden` | radio | Versicherungen vorhanden? | `ja` / `nein` |  |
| `versicherungen_details` | textarea | Angaben zu Versicherungen |  | `versicherungen_vorhanden` ∈ ['ja'] |
| `versicherungen_summe` | text (€) | Gesamtsumme aller Versicherungen (€) |  | `versicherungen_vorhanden` ∈ ['ja'] |
| `forderungen_vorhanden` | radio | Hat der Erblasser Forderungen gegen Dritte? | `ja` / `nein` |  |
| `anz_forderungen` | radio | Anzahl Forderungen | `1` / `2` / `3` / `4` / `5` / `6` / `7` / `8` |  |
| `schliessfaecher_vorhanden` | radio | Schließfächer vorhanden? | `ja` / `nein` |  |
| `schliessfaecher_details` | textarea | Angaben zu Schließfächern |  | `schliessfaecher_vorhanden` ∈ ['ja'] |
| `schliessfaecher_summe` | text (€) | Gesamtsumme Schließfächer (€) |  | `schliessfaecher_vorhanden` ∈ ['ja'] |
| `wertsachen_vorhanden` | radio | Wertgegenstände vorhanden? | `ja` / `nein` |  |
| `wert_schmuck_beschreibung` | text | Schmuck |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_schmuck_wert` | text (€) | Geschätzter Wert (EUR) |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_bilder_beschreibung` | text | Bilder / Gemälde |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_bilder_wert` | text (€) | Geschätzter Wert (EUR) |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_kunst_beschreibung` | text | Sonstige Kunstgegenstände |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_kunst_wert` | text (€) | Geschätzter Wert (EUR) |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_muenzen_beschreibung` | text | Münzsammlung |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_muenzen_wert` | text (€) | Geschätzter Wert (EUR) |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_briefmarken_beschreibung` | text | Briefmarkensammlung |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_briefmarken_wert` | text (€) | Geschätzter Wert (EUR) |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_edelmetalle_beschreibung` | text | Edelmetalle / Gold / Silber |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wert_edelmetalle_wert` | text (€) | Geschätzter Wert (EUR) |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `wertsachen_details` | textarea | Sonstige Wertgegenstände |  | `wertsachen_vorhanden` ∈ ['ja'] |
| `hausrat_vorhanden` | radio | Hausrat / Wohnungseinrichtung vorhanden? | `ja` / `nein` |  |
| `hausrat_beschreibung` | text | Beschreibung (kurz) |  | `hausrat_vorhanden` ∈ ['ja'] |
| `hausrat_wert` | text (€) | Geschätzter Pauschalwert (EUR) |  | `hausrat_vorhanden` ∈ ['ja'] |
| `immateriell_vorhanden` | radio | Immaterielle Vermögensrechte vorhanden? | `ja` / `nein` |  |
| `immat_urheber` | text | Urheberrechte |  | `immateriell_vorhanden` ∈ ['ja'] |
| `immat_urheber_wert` | text (€) | Wert (EUR) |  | `immateriell_vorhanden` ∈ ['ja'] |
| `immat_patent` | text | Patentrechte |  | `immateriell_vorhanden` ∈ ['ja'] |
| `immat_patent_wert` | text (€) | Wert (EUR) |  | `immateriell_vorhanden` ∈ ['ja'] |
| `immat_verlag` | text | Verlagsrechte |  | `immateriell_vorhanden` ∈ ['ja'] |
| `immat_verlag_wert` | text (€) | Wert (EUR) |  | `immateriell_vorhanden` ∈ ['ja'] |
| `immat_sonstiges` | textarea | Sonstige immaterielle Rechte |  | `immateriell_vorhanden` ∈ ['ja'] |
| `erbengemeinschaft_vorhanden` | radio | War der Erblasser an einer Erbengemeinschaft beteiligt? | `ja` / `nein` |  |
| `erbengemeinschaft_details` | textarea | Angaben zur Erbengemeinschaft |  | `erbengemeinschaft_vorhanden` ∈ ['ja'] |
| `erbengemeinschaft_summe` | text (€) | Wert der Beteiligung (€) |  | `erbengemeinschaft_vorhanden` ∈ ['ja'] |

### VI. Passivvermögen

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `steuerschulden_vorhanden` | radio | Steuerschulden | `ja` / `nein` |  |
| `steuerschulden_details` | textarea | Angaben zu Steuerschulden |  | `steuerschulden_vorhanden` ∈ ['ja'] |
| `steuerschulden_summe` | text (€) | Gesamtsumme Steuerschulden (€) |  | `steuerschulden_vorhanden` ∈ ['ja'] |
| `darlehen_vorhanden` | radio | Darlehensverbindlichkeiten | `ja` / `nein` |  |
| `darlehen_details` | textarea | Angaben zu Darlehen |  | `darlehen_vorhanden` ∈ ['ja'] |
| `darlehen_summe` | text (€) | Gesamtsumme Darlehen (€) |  | `darlehen_vorhanden` ∈ ['ja'] |
| `arztkosten_vorhanden` | radio | Krankheits- und Arztkosten | `ja` / `nein` |  |
| `arztkosten_details` | textarea | Angaben zu Krankheits- / Arztkosten |  | `arztkosten_vorhanden` ∈ ['ja'] |
| `arztkosten_summe` | text (€) | Gesamtsumme Arzt-/Krankheitskosten (€) |  | `arztkosten_vorhanden` ∈ ['ja'] |
| `zugewinn_vorhanden` | radio | Zugewinnausgleichsanspruch gegen den Nachlass | `ja` / `nein` |  |
| `zugewinn_berechtigter` | text | Berechtigter |  | `zugewinn_vorhanden` ∈ ['ja'] |
| `zugewinn_betrag` | text (€) | Betrag (EUR) |  | `zugewinn_vorhanden` ∈ ['ja'] |
| `unterhalt_vorhanden` | radio | Unterhaltsansprüche gegen den Erblasser | `ja` / `nein` |  |
| `unterhalt_berechtigter` | text | Berechtigter |  | `unterhalt_vorhanden` ∈ ['ja'] |
| `unterhalt_betrag` | text (€) | Betrag (EUR) |  | `unterhalt_vorhanden` ∈ ['ja'] |
| `sonstige_verbindl_vorhanden` | radio | Sonstige Verbindlichkeiten | `ja` / `nein` |  |
| `sonstige_verbindl_details` | textarea | Angaben zu sonstigen Verbindlichkeiten |  | `sonstige_verbindl_vorhanden` ∈ ['ja'] |
| `sonstige_verbindl_summe` | text (€) | Gesamtsumme sonstige Verbindlichkeiten (€) |  | `sonstige_verbindl_vorhanden` ∈ ['ja'] |
| `beerdigungskosten` | text (€) | Beerdigungskosten (EUR) |  |  |
| `grabkosten` | text (€) | Grabkosten (EUR) |  |  |
| `grabstein_kosten` | text (€) | Kosten für Grabstein (EUR) |  |  |
| `sonstige_beerdigung_kosten` | text (€) | Sonstige Beerdigungskosten (EUR) |  |  |
| `gerichtskosten` | text (€) | Kosten des nachlassgerichtlichen Verfahrens (EUR) |  |  |
| `nachlassverzeichnis_kosten` | text (€) | Kosten des Nachlassverzeichnisses (EUR) |  |  |
| `sonstige_erbfallschulden` | textarea | Sonstige Erbfallschulden |  |  |

### VII. Schenkungen (fiktiver Nachlass)

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `schenkungen_vorhanden` | radio | Hat der Erblasser zu Lebzeiten Schenkungen oder sonstige Zuwendungen vorgenommen? | `ja` / `nein` / `weiss_nicht` |  |
| `anz_schenkungen` | radio | Anzahl Zuwendungen | `1` / `2` / `3` / `4` / `5` / `6` / `7` / `8` / `9` / `10` |  |

### VIII. Summen (werden automatisch berechnet — nicht setzen)

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `summe_aktiva` | text | Aktiva gesamt (EUR) |  |  |
| `summe_passiva` | text | Passiva gesamt (EUR) |  |  |
| `summe_netto` | text | Nettonachlass (Aktiva − Passiva) |  |  |

### IX. Anmerkungen / Ermittlungen des Notars (nur bei belegter Quelle)

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `anmerkungen` | textarea | Anmerkungen |  |  |
| `erm_wahrnehmungsort` | text | Ort / Art der notariellen Wahrnehmungen |  |  |
| `erm_zeitraum` | text | Zeitraum der Ermittlungen |  |  |
| `erm_quellenlage` | textarea | Quellenlage / offene Nachweise |  |  |
| `erm_anlagen` | textarea | Beleg-/Anlagenzuordnung |  |  |
| `erm_erbfolge` | textarea | Erbfolgenachweise / Nachlassakte |  |  |
| `erm_wertstichtag` | text | Wertstichtag / Bezugstag |  |  |
| `erm_bewertungsstand` | select | Bewertungsstand | `todestag_belegt` / `teilweise_belegt` / `schaetzung` / `gutachten_offen` / `keine_werte` |  |
| `erm_bewertung_details` | textarea | Bewertungsnachweise / Methodik |  |  |
| `erm_stichtagsabweichungen` | textarea | Abweichende Wertstichtage / Schätzwerte |  |  |
| `erm_quellenmatrix` | textarea | Quellenmatrix nach Vermögensgruppen |  |  |
| `erm_aktiva_status` | select | Aktiva - Status | `belegt` / `teilweise_offen` / `widerspruch` / `nicht_geprueft` |  |
| `erm_passiva_status` | select | Passiva - Status | `belegt` / `teilweise_offen` / `widerspruch` / `nicht_geprueft` |  |
| `erm_schenkungen_status` | select | Schenkungen - Status | `belegt` / `negativ_geprueft` / `teilweise_offen` / `widerspruch` / `nicht_geprueft` |  |
| `erm_aktiva_quellen` | textarea | Aktiva - Quellen / offene Punkte |  |  |
| `erm_passiva_quellen` | textarea | Passiva - Quellen / offene Punkte |  |  |
| `erm_schenkungen_quellen` | textarea | Schenkungen - Quellen / offene Punkte |  |  |
| `erm_befragung` | textarea | Befragung / Mitwirkung der Auskunftspflichtigen |  |  |
| `erm_plausibilitaet` | textarea | Plausibilitätsprüfung / Widersprüche |  |  |
| `erm_auskunftspflichtiger_hinweis` | select | Hinweis an Auskunftspflichtige / Vollständigkeit | `vollstaendigkeit_stichtag` / `schenkungen_negativangaben` / `schriftlich_bestaetigt` / `offen` |  |
| `erm_auskunftspflichtiger_erklaerung` | textarea | Vollständigkeits-/Negativerklärung |  |  |
| `erm_grundbuch` | textarea | Grundbucheinsicht – Ergebnis |  |  |
| `erm_handelsregister` | textarea | Handelsregistereinsicht – Ergebnis |  |  |
| `erm_banken` | textarea | Bankanfragen |  |  |
| `erm_ztr` | text | Zentrales Testamentsregister |  |  |
| `erm_nachlassgericht` | text | Nachlassgericht |  |  |
| `erm_nachlassgericht_erg` | text | Aktenzeichen / Ergebnis |  |  |
| `erm_sonstige` | textarea | Sonstige Ermittlungen |  |  |
| `erm_offene_punkte` | textarea | Offene Ermittlungsansätze / Vorbehalte |  |  |

### IX. Mandantenteil (im internen Einsatz i. d. R. leer lassen)

| Feld | Typ | Label | Werte | sichtbar wenn |
|---|---|---|---|---|
| `ausfueller_name` | text | Name des Ausfüllenden |  |  |
| `ausfueller_email` | email | E-Mail |  |  |
| `ausfueller_tel` | tel | Telefon |  |  |
| `kontaktweg` | radio | Bevorzugter Kontaktweg | `email` / `telefon` / `post` |  |
| `beauftragung` | radio | Bevorzugter Kontaktweg | `auftrag` / `vorabinfo` |  |
| `terminwunsch` | radio | Bevorzugter Kontaktweg | `kein` / `vormittags` / `nachmittags` |  |
| `termin_datum` | date | Wunschdatum |  | `terminwunsch` ∈ ['vormittags', 'nachmittags'] |
| `termin_uhrzeit` | time | Uhrzeit ab |  | `terminwunsch` ∈ ['vormittags', 'nachmittags'] |
| `termin_sonstige` | textarea | Sonstige Terminwünsche |  | `terminwunsch` ∈ ['vormittags', 'nachmittags'] |
| `datenschutz` | checkbox | Sonstige Terminwünsche |  |  |
