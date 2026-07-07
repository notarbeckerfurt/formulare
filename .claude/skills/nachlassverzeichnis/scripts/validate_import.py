#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prueft eine Import-JSON-Datei fuer nachlassverzeichnis.html gegen das Feldschema.

Aufruf:  python validate_import.py <datei.json>

Exit-Code 0 = keine Fehler (Warnungen moeglich), 1 = Fehler gefunden.
Fehler bedeuten: Der Import wuerde Daten verlieren oder falsch anzeigen
(unbekannte Felder werden ignoriert, unsichtbare Felder fehlen in PDF/Word,
ungueltige Radio-/Select-Werte bleiben leer).
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

DATE_RE = re.compile(r'^(\d{4})-(\d{2})-(\d{2})$')
EURO_RE = re.compile(r'^-?\d{1,3}(\.\d{3})*(,\d{1,2})?$|^-?\d+(,\d{1,2})?$')


def parse_iso(value):
    m = DATE_RE.match(str(value))
    if not m:
        return None
    y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    try:
        return date(y, mo, d)
    except ValueError:
        return None


def main():
    if len(sys.argv) < 2:
        print('Aufruf: python validate_import.py <datei.json>')
        return 2

    schema_path = Path(__file__).resolve().parent / 'feldschema.json'
    schema = json.loads(schema_path.read_text(encoding='utf-8'))
    statisch = schema['statisch']
    bloecke = schema['bloecke']
    sicht = schema['sichtbarkeit']
    berechnet = set(schema['berechnet'])

    data_path = Path(sys.argv[1])
    try:
        data = json.loads(data_path.read_text(encoding='utf-8'))
    except Exception as e:
        print('FEHLER: JSON nicht lesbar: %s' % e)
        return 1
    if not isinstance(data, dict):
        print('FEHLER: Die Datei muss ein JSON-Objekt (Feldname -> Wert) enthalten.')
        return 1

    errors, warnings = [], []
    block_re = re.compile(r'^(%s)_(\d+)_(\w+)$' % '|'.join(bloecke))

    def field_def(name):
        if name in statisch:
            return statisch[name]
        m = block_re.match(name)
        if m and m.group(3) in bloecke[m.group(1)]['fields']:
            return bloecke[m.group(1)]['fields'][m.group(3)]
        return None

    # ---- Feld-fuer-Feld ----
    max_index = {}
    for name, value in data.items():
        if name.startswith('_'):
            continue
        f = field_def(name)
        if f is None:
            errors.append('Unbekanntes Feld "%s" — wird beim Import ignoriert. Feldnamen gegen references/feldschema.md pruefen.' % name)
            continue
        if name in berechnet:
            warnings.append('"%s" wird vom Formular automatisch berechnet — weglassen.' % name)
        m = block_re.match(name)
        if m:
            prefix, idx = m.group(1), int(m.group(2))
            max_index[prefix] = max(max_index.get(prefix, 0), idx)
            if idx < 1 or idx > bloecke[prefix]['max']:
                errors.append('"%s": Index %d ausserhalb 1..%d.' % (name, idx, bloecke[prefix]['max']))
        t = f['type']
        if t in ('radio', 'select') and f.get('values'):
            if str(value) not in f['values']:
                errors.append('"%s": Wert "%s" nicht erlaubt. Erlaubt: %s' % (name, value, ', '.join(f['values'])))
        elif t == 'checkbox':
            if not isinstance(value, bool):
                errors.append('"%s": Checkbox braucht true/false (nicht "%s").' % (name, value))
        elif t == 'date':
            if parse_iso(value) is None:
                errors.append('"%s": Datum muss ISO-Format YYYY-MM-DD haben (nicht "%s").' % (name, value))
            else:
                y = parse_iso(value).year
                if y < 1900 or y > 2100:
                    warnings.append('"%s": Jahr %d wirkt unplausibel.' % (name, y))
        if f.get('euro') and str(value).strip():
            if not EURO_RE.match(str(value).strip()):
                warnings.append('"%s": Betrag "%s" nicht in deutscher Notation (z.B. 15.432,10) — Summenberechnung koennte ihn falsch lesen.' % (name, value))

    # ---- Blockkonsistenz: anz_* und Steuerfelder ----
    for prefix, hi in max_index.items():
        info = bloecke[prefix]
        anz = data.get(info['anz_field'])
        if anz is None:
            errors.append('Felder "%s_N_*" gesetzt, aber "%s" fehlt — es werden nur Block 1 angezeigt. "%s": "%d" ergaenzen.' % (prefix, info['anz_field'], info['anz_field'], hi))
        else:
            try:
                if int(str(anz)) < hi:
                    errors.append('"%s" = %s, aber es gibt Felder bis %s_%d_* — Bloecke ab Nr. %d gehen verloren.' % (info['anz_field'], anz, prefix, hi, int(str(anz)) + 1))
            except ValueError:
                pass  # ungueltiger anz-Wert wurde oben schon gemeldet
        st = info.get('steuerfeld')
        if st and info.get('requires_value'):
            if data.get(st) not in info['requires_value']:
                errors.append('Felder "%s_N_*" gesetzt, aber "%s" steht nicht auf %s — der Bereich bleibt unsichtbar und fehlt in PDF/Word.' % (prefix, st, info['requires_value']))
    for prefix, info in bloecke.items():
        anz = data.get(info['anz_field'])
        if anz is not None and prefix not in max_index:
            warnings.append('"%s" gesetzt, aber keine %s_N_*-Felder vorhanden (leere Bloecke).' % (info['anz_field'], prefix))

    # ---- Sichtbarkeitsregeln fuer statische Felder ----
    for name, value in data.items():
        if name.startswith('_') or field_def(name) is None or block_re.match(name):
            continue
        if value in ('', None, False):
            continue
        for key, rule in sicht.items():
            if name == key or name.startswith(key):
                allowed = rule['werte']
                actual = data.get(rule['steuerfeld'])
                if actual not in allowed:
                    errors.append('"%s" gesetzt, aber Steuerfeld "%s" steht auf %s statt %s — Feld bleibt unsichtbar und fehlt in PDF/Word.' % (
                        name, rule['steuerfeld'], json.dumps(actual, ensure_ascii=False), allowed))
                break

    # ---- Fachliche Plausibilitaet ----
    geb = parse_iso(data.get('erblasser_geburtsdatum', ''))
    tod = parse_iso(data.get('erblasser_sterbedatum', ''))
    if geb and tod and tod <= geb:
        errors.append('Sterbedatum (%s) liegt nicht nach dem Geburtsdatum (%s).' % (tod, geb))
    if tod:
        for name, value in data.items():
            if re.match(r'^schenkung_\d+_datum$', name):
                d = parse_iso(value)
                if d and d > tod:
                    errors.append('"%s" (%s) liegt nach dem Sterbedatum — pruefen.' % (name, value))
                if d and (tod.year - d.year) > 10:
                    warnings.append('"%s" liegt ueber 10 Jahre vor dem Erbfall — nur relevant bei Ehegatten-Zuwendung oder Vorbehalts-Schenkung (im Feld schenkung_N_details begruenden).' % name)
    for name, value in data.items():
        if re.match(r'^bankkonto_\d+_iban$', name):
            compact = re.sub(r'\s+', '', str(value)).upper()
            if compact.startswith('DE') and len(compact) != 22:
                warnings.append('"%s": deutsche IBAN hat 22 Stellen, hier %d ("%s").' % (name, len(compact), value))

    if data.get('_formular') not in (None, 'nachlassverzeichnis'):
        errors.append('_formular ist "%s" — erwartet "nachlassverzeichnis".' % data.get('_formular'))
    if '_formular' not in data:
        warnings.append('Kennung "_formular": "nachlassverzeichnis" fehlt (empfohlen).')

    # ---- Ausgabe ----
    n_fields = len([k for k in data if not k.startswith('_')])
    print('Geprueft: %s (%d Felder)' % (data_path.name, n_fields))
    for e in errors:
        print('FEHLER:   ' + e)
    for w in warnings:
        print('WARNUNG:  ' + w)
    if not errors and not warnings:
        print('OK — keine Befunde.')
    elif not errors:
        print('OK mit %d Warnung(en).' % len(warnings))
    else:
        print('%d Fehler, %d Warnung(en) — bitte beheben, sonst gehen Daten beim Import verloren.' % (len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
