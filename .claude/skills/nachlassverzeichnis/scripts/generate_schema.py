#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Erzeugt feldschema.json und ../references/feldschema.md aus nachlassverzeichnis.html.

Nur fuer die Pflege des Skills im Notariat gedacht: Nach Aenderungen am
Formular einmal ausfuehren, damit Schema-Referenz und Validator wieder
mit dem echten Formular uebereinstimmen.

Aufruf:  python generate_schema.py <pfad/zu/nachlassverzeichnis.html>
"""
import json
import re
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

# Dynamische Block-Gruppen: prefix -> (Generator-Funktion, anz-Feld, Steuerfeld oder None)
BLOCK_GROUPS = {
    'erbe':        ('generateErbeBlock',        'anz_erben',       None),
    'grundbesitz': ('generateGrundbesitzBlock', 'anz_grundbesitz', 'grundbesitz_vorhanden'),
    'bankkonto':   ('generateBankkontoBlock',   'anz_bankkonten',  'bankkonten_vorhanden'),
    'depot':       ('generateDepotBlock',       'anz_depots',      'depots_vorhanden'),
    'kfz':         ('generateKfzBlock',         'anz_kfz',         'kfz_vorhanden'),
    'forderung':   ('generateForderungBlock',   'anz_forderungen', 'forderungen_vorhanden'),
    'schenkung':   ('generateSchenkungBlock',   'anz_schenkungen', 'schenkungen_vorhanden'),
}

# Sichtbarkeits-Regeln fuer statische Felder: Feld -> (Steuerfeld, erlaubte Werte)
# Quelle: toggleConditional() im Formular. Ein Feld, dessen Steuerfeld nicht auf
# einem der Werte steht, ist im Formular unsichtbar und fehlt in PDF/Word.
REQUIRES = {
    'auskunft_':            ('hat_auskunftsberechtigten', ['ja']),
    'pflichtteil_grund':    ('hat_auskunftsberechtigten', ['ja']),
    'zuziehung_':           ('hat_auskunftsberechtigten', ['ja']),
    'wertermittlung_':      ('hat_auskunftsberechtigten', ['ja']),
    'ehepartner_':          ('erblasser_familienstand', ['verheiratet', 'getrennt_lebend', 'geschieden', 'verwitwet', 'lebenspartnerschaft']),
    'ehevertrag':           ('erblasser_familienstand', ['verheiratet', 'getrennt_lebend', 'geschieden', 'verwitwet', 'lebenspartnerschaft']),
    'verfuegung_':          ('erbfolge_art', ['testament', 'erbvertrag', 'gemeinschaftliches_testament']),
    'eroeffnung_':          ('verfuegung_eroeffnet', ['ja']),
    'erbschein_gericht':    ('erbschein_vorhanden', ['ja', 'beantragt']),
    'erbschein_aktenzeichen': ('erbschein_vorhanden', ['ja', 'beantragt']),
    'testamentsvollstrecker_name': ('anordnung_testamentsvollstreckung', [True]),
    'auslandsvermoegen_details': ('auslandsvermoegen', ['ja']),
    'unternehmen_details':  ('unternehmen_vorhanden', ['ja']),
    'unternehmen_summe':    ('unternehmen_vorhanden', ['ja']),
    'versicherungen_details': ('versicherungen_vorhanden', ['ja']),
    'versicherungen_summe': ('versicherungen_vorhanden', ['ja']),
    'schliessfaecher_details': ('schliessfaecher_vorhanden', ['ja']),
    'schliessfaecher_summe': ('schliessfaecher_vorhanden', ['ja']),
    'wert_':                ('wertsachen_vorhanden', ['ja']),
    'wertsachen_details':   ('wertsachen_vorhanden', ['ja']),
    'hausrat_beschreibung': ('hausrat_vorhanden', ['ja']),
    'hausrat_wert':         ('hausrat_vorhanden', ['ja']),
    'immat_':               ('immateriell_vorhanden', ['ja']),
    'erbengemeinschaft_details': ('erbengemeinschaft_vorhanden', ['ja']),
    'erbengemeinschaft_summe':   ('erbengemeinschaft_vorhanden', ['ja']),
    'steuerschulden_details': ('steuerschulden_vorhanden', ['ja']),
    'steuerschulden_summe': ('steuerschulden_vorhanden', ['ja']),
    'darlehen_details':     ('darlehen_vorhanden', ['ja']),
    'darlehen_summe':       ('darlehen_vorhanden', ['ja']),
    'arztkosten_details':   ('arztkosten_vorhanden', ['ja']),
    'arztkosten_summe':     ('arztkosten_vorhanden', ['ja']),
    'zugewinn_berechtigter': ('zugewinn_vorhanden', ['ja']),
    'zugewinn_betrag':      ('zugewinn_vorhanden', ['ja']),
    'unterhalt_berechtigter': ('unterhalt_vorhanden', ['ja']),
    'unterhalt_betrag':     ('unterhalt_vorhanden', ['ja']),
    'sonstige_verbindl_details': ('sonstige_verbindl_vorhanden', ['ja']),
    'sonstige_verbindl_summe':   ('sonstige_verbindl_vorhanden', ['ja']),
    'termin_':              ('terminwunsch', ['vormittags', 'nachmittags']),
}

# Blockfelder: Sichtbarkeit haengt am Steuerfeld der Gruppe (BLOCK_GROUPS).
BLOCK_REQUIRES_VALUE = {'schenkung': ['ja']}  # schenkungen_vorhanden kennt auch weiss_nicht

# Nur berechnete/formularinterne Felder — der Skill soll sie NICHT setzen.
COMPUTED = ['summe_aktiva', 'summe_passiva', 'summe_netto']

SECTIONS = [
    ('ur_nr ur_jahr aktenzeichen verhandlungsort verhandlungsdatum notar_name notar_amtssitz bearbeiter ausweisdokument', '§ Verfahrensdaten (nur intern)'),
    ('antragsteller_', 'I. Antragsteller / Auskunftspflichtiger'),
    ('hat_auskunftsberechtigten auskunft_ pflichtteil_grund zuziehung_ wertermittlung_', 'I. Auskunftsberechtigter (Pflichtteilsberechtigter)'),
    ('erblasser_ ehepartner_ ehevertrag', 'II. Erblasser und Ehe-/Lebenspartner'),
    ('erbfolge_art verfuegung_ eroeffnung_ erbschein_ anordnung_ testamentsvollstrecker_name', 'III. Erbfolge'),
    ('anz_erben erbe_', 'IV. Erben'),
    ('privates_verzeichnis auslandsvermoegen grundbesitz bankkonten anz_bankkonten bankkonto_ depots anz_depots depot_ unternehmen kfz anz_kfz bargeld_ versicherungen forderungen anz_forderungen forderung_ schliessfaecher wert_ wertsachen_ hausrat_ immat immateriell_vorhanden erbengemeinschaft_', 'V. Aktivvermögen'),
    ('steuerschulden_ darlehen_ arztkosten_ zugewinn_ unterhalt_ sonstige_verbindl_ beerdigungskosten grabkosten grabstein_kosten sonstige_beerdigung_kosten gerichtskosten nachlassverzeichnis_kosten sonstige_erbfallschulden', 'VI. Passivvermögen'),
    ('schenkungen_vorhanden anz_schenkungen schenkung_', 'VII. Schenkungen (fiktiver Nachlass)'),
    ('summe_', 'VIII. Summen (werden automatisch berechnet — nicht setzen)'),
    ('anmerkungen erm_', 'IX. Anmerkungen / Ermittlungen des Notars (nur bei belegter Quelle)'),
    ('ausfueller_ kontaktweg beauftragung terminwunsch termin_ datenschutz', 'IX. Mandantenteil (im internen Einsatz i. d. R. leer lassen)'),
]


class FormParser(HTMLParser):
    """Sammelt name/type/values/label aller Formularfelder im HTML-Teil."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.fields = {}
        self._label_depth = 0
        self._label_has_input = False
        self._label_buf = []
        self._last_label = ''
        self._cur_select = None
        self._cur_option = None
        self._in_form = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'form' and a.get('id') == 'mainForm':
            self._in_form = True
        if not self._in_form:
            return
        if tag == 'label':
            self._label_depth += 1
            self._label_has_input = False
            self._label_buf = []
        if tag in ('input', 'select', 'textarea'):
            if self._label_depth:
                self._label_has_input = True
            name = a.get('name')
            if name:
                f = self.fields.setdefault(name, {'type': None, 'label': self._last_label, 'values': [], 'euro': False})
                if tag == 'select':
                    f['type'] = 'select'
                    self._cur_select = name
                elif tag == 'textarea':
                    f['type'] = 'textarea'
                else:
                    f['type'] = a.get('type', 'text')
                    if a.get('inputmode') == 'decimal':
                        f['euro'] = True
                    if f['type'] == 'radio':
                        v = a.get('value')
                        if v is not None and v not in f['values']:
                            f['values'].append(v)
        if tag == 'option' and self._cur_select:
            v = a.get('value')
            if v:
                self.fields[self._cur_select]['values'].append(v)

    def handle_endtag(self, tag):
        if not self._in_form:
            return
        if tag == 'form':
            self._in_form = False
        if tag == 'label' and self._label_depth:
            self._label_depth -= 1
            text = re.sub(r'\s+', ' ', ''.join(self._label_buf)).replace('*', '').strip()
            if text and not self._label_has_input:
                self._last_label = text[:90]
        if tag == 'select':
            self._cur_select = None

    def handle_data(self, data):
        if self._label_depth:
            self._label_buf.append(data)


def parse_block_generators(src):
    """Blockfelder aus den JS-Template-Literalen der generateXxxBlock-Funktionen."""
    out = {}
    for prefix, (func, anz_field, steuer) in BLOCK_GROUPS.items():
        m = re.search(r'function %s\(index\) \{(.*?)\n\}' % func, src, re.S)
        if not m:
            raise SystemExit('Generator nicht gefunden: ' + func)
        body = m.group(1)
        fields = {}
        # Reihenfolge der Felder im Template; Label = letztes <label>...</label> davor
        pos_iter = re.finditer(r'<(input|select|textarea)([^>]*)name="\$\{p\}_(\w+)"([^>]*)>', body)
        for pm in pos_iter:
            tag, pre_attrs, fname, post_attrs = pm.groups()
            attrs = pre_attrs + post_attrs
            label_m = re.findall(r'<label>([^<]+)</label>', body[:pm.start()])
            label = re.sub(r'\s+', ' ', unescape(label_m[-1])).strip() if label_m else ''
            # JS-Unicode-Escapes im Label aufloesen (ü etc.)
            label = re.sub(r'\\u([0-9a-fA-F]{4})', lambda mm: chr(int(mm.group(1), 16)), label)
            f = {'type': tag if tag != 'input' else (re.search(r'type="(\w+)"', attrs).group(1) if re.search(r'type="(\w+)"', attrs) else 'text'),
                 'label': label[:90], 'values': [], 'euro': 'inputmode="decimal"' in attrs}
            if tag == 'select':
                sel_m = re.search(r'<select[^>]*name="\$\{p\}_%s"[^>]*>(.*?)</select>' % fname, body, re.S)
                if sel_m:
                    f['values'] = re.findall(r'<option value="([^"]+)"', sel_m.group(1))
            fields[fname] = f
        out[prefix] = {'fields': fields, 'anz_field': anz_field, 'steuerfeld': steuer,
                       'requires_value': BLOCK_REQUIRES_VALUE.get(prefix, ['ja'] if steuer else None)}
    return out


def section_for(name, block_prefixes):
    base = name
    for kws, title in SECTIONS:
        for kw in kws.split():
            if base == kw or base.startswith(kw):
                return title
    return 'Sonstige'


def main():
    html_path = Path(sys.argv[1] if len(sys.argv) > 1 else 'nachlassverzeichnis.html')
    src = html_path.read_text(encoding='utf-8')

    parser = FormParser()
    parser.feed(src)
    static_fields = parser.fields

    blocks = parse_block_generators(src)

    # Blockfelder mit festem Index (erbe_1_...) aus dem statischen Teil entfernen —
    # sie entstehen zur Laufzeit und werden ueber das N-Muster beschrieben.
    block_re = re.compile(r'^(%s)_\d+_' % '|'.join(BLOCK_GROUPS))
    static_fields = {k: v for k, v in static_fields.items() if not block_re.match(k)}

    # anz_-Maxima aus den Radio-Werten
    for prefix, info in blocks.items():
        anz = static_fields.get(info['anz_field'])
        info['max'] = max(int(v) for v in anz['values']) if anz and anz['values'] else 10

    requires = {}
    for k, (steuer, werte) in REQUIRES.items():
        requires[k] = {'steuerfeld': steuer, 'werte': werte}

    schema = {
        '_quelle': html_path.name,
        'statisch': static_fields,
        'bloecke': blocks,
        'sichtbarkeit': requires,
        'berechnet': COMPUTED,
    }

    out_dir = Path(__file__).resolve().parent
    (out_dir / 'feldschema.json').write_text(
        json.dumps(schema, ensure_ascii=False, indent=1), encoding='utf-8')

    # ---- Markdown-Referenz ----
    md = ['# Feldschema nachlassverzeichnis.html',
          '',
          'Automatisch generiert aus dem Formular (`scripts/generate_schema.py`) — nicht von Hand pflegen.',
          '',
          '## Formatregeln',
          '',
          '| Feldtyp | JSON-Wert | Beispiel |',
          '|---|---|---|',
          '| `date` | ISO-String `YYYY-MM-DD` (das Formular zeigt ihn deutsch an) | `"2026-03-12"` |',
          '| Euro-Betrag | String in deutscher Notation, ohne €-Zeichen | `"15.432,10"` |',
          '| `radio` / `select` | exakt einer der erlaubten Werte (Spalte „Werte") | `"ja"` |',
          '| `checkbox` | `true` (nur setzen, wenn zutreffend; sonst weglassen) | `true` |',
          '| `text` / `textarea` | String | `"AG Erfurt"` |',
          '',
          '## Dynamische Blöcke (nummerierte Felder)',
          '',
          'Felder folgen dem Muster `<prefix>_<N>_<feld>` mit N = 1, 2, 3 … Zusätzlich MUSS',
          '`anz_<gruppe>` auf die höchste verwendete Nummer gesetzt werden (als String, z. B. `"2"`),',
          'und das Steuerfeld der Gruppe auf `"ja"` — sonst bleiben die Blöcke im Formular unsichtbar.',
          '']
    for prefix, info in blocks.items():
        md.append('### `%s_N_*` — %s = Anzahl (max. %d)%s' % (
            prefix, info['anz_field'],
            info['max'],
            (', Steuerfeld `%s` = `ja`' % info['steuerfeld']) if info['steuerfeld'] else ' (kein Steuerfeld, Blöcke immer sichtbar)'))
        md.append('')
        md.append('| Feld | Typ | Label | Werte |')
        md.append('|---|---|---|---|')
        for fname, f in info['fields'].items():
            md.append('| `%s_N_%s` | %s%s | %s | %s |' % (
                prefix, fname, f['type'], ' (€)' if f['euro'] else '',
                f['label'], ' / '.join('`%s`' % v for v in f['values']) if f['values'] else ''))
        md.append('')

    md += ['## Statische Felder', '',
           'Spalte „sichtbar wenn": Bedingung, ohne die das Feld im Formular (und damit in PDF/Word) nicht erscheint.',
           '']
    by_section = {}
    for name, f in static_fields.items():
        by_section.setdefault(section_for(name, BLOCK_GROUPS), []).append((name, f))
    for _, title in SECTIONS:
        entries = by_section.get(title)
        if not entries:
            continue
        md.append('### %s' % title)
        md.append('')
        md.append('| Feld | Typ | Label | Werte | sichtbar wenn |')
        md.append('|---|---|---|---|---|')
        for name, f in entries:
            cond = ''
            for k, r in requires.items():
                if name == k or name.startswith(k):
                    cond = '`%s` ∈ %s' % (r['steuerfeld'], r['werte'])
                    break
            typ = f['type'] + (' (€)' if f['euro'] else '')
            vals = ' / '.join('`%s`' % v for v in f['values']) if f['values'] else ''
            md.append('| `%s` | %s | %s | %s | %s |' % (name, typ, f['label'], vals, cond))
        md.append('')

    ref_dir = out_dir.parent / 'references'
    ref_dir.mkdir(exist_ok=True)
    (ref_dir / 'feldschema.md').write_text('\n'.join(md), encoding='utf-8')

    n_block = sum(len(b['fields']) for b in blocks.values())
    print('OK: %d statische Felder, %d Blockfeld-Muster in %d Gruppen.' % (
        len(static_fields), n_block, len(blocks)))
    print('Geschrieben: %s, %s' % (out_dir / 'feldschema.json', ref_dir / 'feldschema.md'))


if __name__ == '__main__':
    main()
