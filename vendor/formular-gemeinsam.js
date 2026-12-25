/* formular-gemeinsam.js – gemeinsame Helfer aller Online-Formulare (Stand 25.12.2026)
 *
 * Wird von jedem Formular VOR dessen eigenem Skript geladen:
 *   <script src="vendor/formular-gemeinsam.js"></script>
 * Alle Namen sind deutsch und eindeutig, damit sie nicht mit den Funktionen der
 * Formulare kollidieren (fetchMitZeitlimit, showToast … bleiben in den Formularen).
 */
(function (global) {
  'use strict';

  // ==========================================================================
  // 1. Versandweg
  // --------------------------------------------------------------------------
  // formsubmit.co verwirft auf dem /ajax/-Weg jeden Dateianhang. Auswertung des
  // Posteingangs am 25.12.2026: 87 von 92 Mails des Kaufvertragsformulars kamen
  // ohne PDF an. Bis der eigene Endpunkt (backend/senden.php) eingerichtet ist,
  // geht der Versand deshalb über den Nicht-ajax-Weg mit mode 'no-cors': Das PDF
  // kommt an, die Antwort ist aber nicht lesbar – der Eingang ist nicht bestätigt.
  //
  // SOBALD senden.php läuft und mit curl getestet ist (backend/README.md, Nr. 4),
  // hier die URL eintragen. Dann ist jede Sendung bestätigt, und formsubmit.co
  // (US-Dienst) wird nicht mehr benutzt.
  // ==========================================================================
  var EIGENER_ENDPUNKT = '';   // z. B. 'https://formular.notar-beck-erfurt.de/senden.php'
  var FORMSUBMIT_URL = 'https://formsubmit.co/info@notar-beck-erfurt.de';
  var HINWEIS_NACH_MS = 15000;   // „antwortet gerade langsam“
  var ZEITLIMIT_MS = 90000;      // iPhone (WebKit) bricht selbst nach 60 s ab

  function mitZeitlimit(starte, onLangsam) {
    var controller = (typeof AbortController === 'function') ? new AbortController() : null;
    var hinweis = setTimeout(function () { try { if (onLangsam) onLangsam(); } catch (e) {} }, HINWEIS_NACH_MS);
    var abbruch = controller ? setTimeout(function () { controller.abort(); }, ZEITLIMIT_MS) : null;
    return starte(controller ? controller.signal : undefined)
      .catch(function (e) {
        if (e && e.name === 'AbortError') {
          var z = new Error('Zeitüberschreitung: keine Antwort innerhalb von ' + Math.round(ZEITLIMIT_MS / 1000) + ' Sekunden');
          z.name = 'TimeoutError';
          throw z;
        }
        throw e;
      })
      .finally(function () { clearTimeout(hinweis); if (abbruch) clearTimeout(abbruch); });
  }

  /**
   * Sendet die Formulardaten (FormData mit Feldern und PDF im Feld 'attachment').
   * Ergebnis: { status, ok, data: { success, message }, bestaetigt }
   *   bestaetigt = true  → der Server hat den Eingang gemeldet (eigener Endpunkt)
   *   bestaetigt = false → abgeschickt, Eingang aber nicht lesbar (formsubmit no-cors)
   * Wirft bei Netzfehler/Zeitüberschreitung (error.name 'TimeoutError' bzw. TypeError).
   */
  function versendeFormular(formData, onLangsam) {
    if (EIGENER_ENDPUNKT) {
      return mitZeitlimit(function (signal) {
        return fetch(EIGENER_ENDPUNKT, { method: 'POST', body: formData, headers: { 'Accept': 'application/json' }, signal: signal })
          .then(function (r) {
            return r.text().then(function (t) {
              var data;
              try { data = JSON.parse(t); } catch (e) {
                data = { success: false, message: r.ok ? 'Unerwartete Antwort vom Server' : ('Server-Fehler ' + r.status) };
              }
              return { status: r.status, ok: r.ok, data: data, bestaetigt: true };
            });
          });
      }, onLangsam);
    }
    return mitZeitlimit(function (signal) {
      return fetch(FORMSUBMIT_URL, { method: 'POST', mode: 'no-cors', body: formData, signal: signal })
        .then(function () { return { status: 0, ok: true, data: { success: true }, bestaetigt: false }; });
    }, onLangsam);
  }

  // Text für den Erfolgsfall – ehrlich je nach Versandweg
  function versandErfolgHtml(ergebnis, mitPdf) {
    var pdf = mitPdf ? ' Das ausgefüllte PDF ist als Anhang beigefügt.' : '';
    if (ergebnis && ergebnis.bestaetigt === false) {
      return '<strong>✓ Ihre Angaben wurden abgeschickt.</strong>' + pdf
        + '<br>Eine automatische Eingangsbestätigung ist auf diesem Weg nicht möglich. '
        + 'Hören Sie innerhalb von zwei Werktagen nichts von uns, rufen Sie uns bitte an oder senden Sie das PDF per E-Mail.';
    }
    return '<strong>✓ Ihre Angaben sind bei uns eingegangen.</strong>' + pdf + '<br>Wir melden uns bei Ihnen.';
  }

  // ==========================================================================
  // 2. Sichtbarkeit und Pflichtfelder
  // --------------------------------------------------------------------------
  // Ausgeblendete Felder (Weiche auf „Nein“, juristische statt natürliche Person)
  // dürfen weder das Absenden blockieren noch in Mail oder PDF auftauchen.
  // ==========================================================================
  function feldIstSichtbar(el) {
    if (!el || el.disabled) return false;
    if (el.type === 'hidden') return false;
    if (el.closest && el.closest('.conditional:not(.visible)')) return false;
    var pruef = el;
    if (el.type === 'radio' || el.type === 'checkbox') pruef = el.closest('label') || el.parentElement || el;
    return !!(pruef && pruef.getClientRects && pruef.getClientRects().length);
  }

  // Text einer Beschriftung ohne Hinweise („Alle Vornamen lt. Ausweis“) und Sternchen
  function reinerText(knoten) {
    if (!knoten) return '';
    var kopie = knoten.cloneNode(true);
    kopie.querySelectorAll('.label-hint, .hint, small, .required, input, select, textarea').forEach(function (n) { n.remove(); });
    return kopie.textContent;
  }

  function feldBezeichnung(el) {
    if (!el) return '';
    var t = '';
    if (el.id) {
      var l = document.querySelector('label[for="' + el.id + '"]');
      if (l) t = reinerText(l);
    }
    if (!t) {
      var grp = el.closest('.field-group');
      var lab = grp && (grp.querySelector(':scope > label') || grp.querySelector('label'));
      if (lab && !lab.contains(el)) t = reinerText(lab);
      else if (grp && (el.type === 'radio' || el.type === 'checkbox')) {
        var vor = null;
        grp.querySelectorAll(':scope > label').forEach(function (x) { if (!vor && !x.querySelector('input')) vor = x; });
        if (!vor) vor = vorUeberschrift(grp);
        t = vor ? reinerText(vor) : (lab ? reinerText(lab) : '');
      }
    }
    if (!t) {
      var gruppe = el.closest('[aria-labelledby]');
      var ref = gruppe && document.getElementById(gruppe.getAttribute('aria-labelledby'));
      if (ref) t = reinerText(ref);
    }
    if (!t) t = el.getAttribute('aria-label') || el.placeholder || el.name || '';
    return t.replace(/\*/g, '').replace(/\s+/g, ' ').trim().slice(0, 90);
  }

  // Überschrift unmittelbar vor einer Feldgruppe (z. B. „Beauftragung“ als .subsection-title)
  function vorUeberschrift(grp) {
    var v = grp && grp.previousElementSibling;
    return (v && v.matches && v.matches('.subsection-title, h3, h4')) ? v : null;
  }

  var EMAIL_MUSTER = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function emailGueltig(wert) { return EMAIL_MUSTER.test(String(wert || '').trim()); }

  /**
   * Prüft alle sichtbaren Pflichtfelder und E-Mail-Felder eines Formulars.
   * Markiert Fehler (Rahmen, aria-invalid), setzt den Fokus auf das erste und
   * liefert { ok, erstes, meldung }. Die Meldung nennt das Feld.
   */
  function pflichtfelderPruefen(form) {
    var fehler = [];
    var gesehen = {};
    form.querySelectorAll('[required]').forEach(function (f) {
      if (!feldIstSichtbar(f)) { markiere(f, false); return; }
      if (f.type === 'radio') {
        if (gesehen[f.name]) return;
        gesehen[f.name] = true;
        var gewaehlt = form.querySelector('input[name="' + cssEsc(f.name) + '"]:checked');
        form.querySelectorAll('input[name="' + cssEsc(f.name) + '"]').forEach(function (r) { r.style.outline = gewaehlt ? '' : '2px solid var(--error, #c62828)'; });
        if (!gewaehlt) fehler.push(f);
        return;
      }
      var leer = (f.type === 'checkbox') ? !f.checked : !String(f.value || '').trim();
      markiere(f, leer);
      if (leer) fehler.push(f);
    });
    form.querySelectorAll('input[type="email"], input[name$="_email"], input[name$="email"]').forEach(function (f) {
      if (!feldIstSichtbar(f) || !String(f.value || '').trim()) return;
      if (!emailGueltig(f.value)) { markiere(f, true); f.dataset.emailFehler = '1'; fehler.push(f); }
      else { delete f.dataset.emailFehler; }
    });
    if (!fehler.length) return { ok: true, erstes: null, meldung: '' };
    var erstes = fehler[0];
    var name = feldBezeichnung(erstes);
    // Bei mehreren Personen den Block nennen („Verkäufer 2: Vorname“)
    var block = erstes.closest('.person-block, .person-card, .party-block, [data-person]');
    var titel = block && block.querySelector('.person-block-title, h3, h4, .person-title, .card-title');
    if (titel && name) name = reinerText(titel).replace(/\s+/g, ' ').trim().slice(0, 40) + ': ' + name;
    var weitere = fehler.length > 1 ? ' (und ' + (fehler.length - 1) + ' weitere)' : '';
    var verb = (erstes.type === 'checkbox') ? 'Bitte bestätigen Sie noch: „'
      : (erstes.type === 'radio' || erstes.tagName === 'SELECT') ? 'Bitte wählen Sie noch aus: „'
      : 'Bitte füllen Sie noch aus: „';
    var meldung = erstes.dataset.emailFehler
      ? 'Bitte prüfen Sie die E-Mail-Adresse' + (name ? ' („' + name + '“)' : '') + '.'
      : verb + name + '“' + weitere + '.';
    try { erstes.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e) { erstes.scrollIntoView(); }
    setTimeout(function () { try { erstes.focus({ preventScroll: true }); } catch (e) {} }, 300);
    return { ok: false, erstes: erstes, meldung: meldung };
  }

  function markiere(f, fehlerhaft) {
    if (f.type === 'radio') return;
    f.style.borderColor = fehlerhaft ? 'var(--error, #c62828)' : '';
    if (f.type === 'checkbox') {
      // Der Rahmen eines Kästchens ist nicht sichtbar – die Beschriftung markieren
      var lab = f.closest('label');
      if (lab) lab.style.outline = fehlerhaft ? '2px solid var(--error, #c62828)' : '';
    }
    if (fehlerhaft) f.setAttribute('aria-invalid', 'true'); else f.removeAttribute('aria-invalid');
  }

  function cssEsc(s) { return (global.CSS && CSS.escape) ? CSS.escape(s) : String(s).replace(/"/g, '\\"'); }

  // ==========================================================================
  // 3. Felder für die Mail (nur Sichtbares, lesbare Werte)
  // ==========================================================================
  function lesbarerWert(el) {
    var val = el.value;
    if (el.type === 'date' && /^\d{4}-\d{2}-\d{2}$/.test(val)) return val.split('-').reverse().join('.');
    if (el.tagName === 'SELECT') return el.selectedIndex > 0 || el.value ? el.options[el.selectedIndex].text : '';
    if (el.type === 'radio' || el.type === 'checkbox') {
      // erstes <span> ohne Sternchen (.required) – sonst käme beim Datenschutz-Kästchen „*“
      var span = el.parentElement && el.parentElement.querySelector('span:not(.required)');
      var text = span ? reinerText(span).replace(/\*/g, '').replace(/\s+/g, ' ').trim() : '';
      if (el.type === 'checkbox') return text || 'Ja';
      return text || val;
    }
    return val;
  }

  /** Sammelt { Bezeichnung: Wert } aller sichtbaren, ausgefüllten Felder. */
  function sichtbareFelder(form, bezeichner) {
    var felder = {};
    form.querySelectorAll('input, select, textarea').forEach(function (el) {
      if (!el.name || el.name.charAt(0) === '_') return;
      if ((el.type === 'radio' || el.type === 'checkbox') && !el.checked) return;
      if (!String(el.value || '').trim()) return;
      if (!feldIstSichtbar(el)) return;
      var wert = lesbarerWert(el);
      if (!wert || /^bitte (aus)?w(ä|ae)hlen/i.test(wert)) return;
      var key = bezeichner ? bezeichner(el) : el.name.replace(/_/g, ' ').replace(/\b\w/g, function (c) { return c.toUpperCase(); });
      if (key === null || key === undefined) return;   // Bezeichner-Funktion lässt das Feld aus
      // Gleiche Bezeichnung zweimal (z. B. „Datum des Beschlusses“): durchzählen statt überschreiben
      if (felder[key] !== undefined && el.type !== 'checkbox') {
        var n = 2;
        while (felder[key + ' (' + n + ')'] !== undefined) n++;
        key = key + ' (' + n + ')';
      }
      felder[key] = (felder[key] && el.type === 'checkbox') ? felder[key] + ', ' + wert : wert;
    });
    return felder;
  }

  // ==========================================================================
  // 4. PDF: Zeichen außerhalb von Windows-1252
  // --------------------------------------------------------------------------
  // Die jsPDF-Standardschriften kennen nur Windows-1252. Ein Ł, č, ş oder ő
  // zerstörte die ganze Zeile („A u k a s z  K o w a l c z y k“). Solche Buchstaben
  // werden im PDF vereinfacht (Ł → L, č → c); die Mail behält die Originalschreibweise.
  // ==========================================================================
  var CP1252_ZUSATZ = '€‚ƒ„…†‡ˆ‰Š‹ŒŽ‘’“”•–—˜™š›œžŸ';
  var ERSATZ = { 'Ł': 'L', 'ł': 'l', 'Đ': 'D', 'đ': 'd', 'Ħ': 'H', 'ħ': 'h', 'ı': 'i', 'Ŀ': 'L', 'ŀ': 'l',
    'Ŧ': 'T', 'ŧ': 't', 'ĸ': 'k', 'Ŋ': 'N', 'ŋ': 'n', 'Ə': 'A', 'ə': 'a', '‐': '-', '‑': '-', '‒': '-',
    '−': '-', '′': "'", '″': '"', '\u00a0': ' ', '\u202f': ' ', '\u2009': ' ', '✓': 'x', '✔': 'x', '☐': '[ ]', '☑': '[x]', '→': '->' };

  function pdfText(s) {
    return String(s == null ? '' : s).replace(/[^\u0000-\u00ff]/g, function (ch) {
      if (CP1252_ZUSATZ.indexOf(ch) >= 0) return ch;
      if (ERSATZ[ch] !== undefined) return ERSATZ[ch];
      var basis = ch.normalize ? ch.normalize('NFD').replace(/[\u0300-\u036f]/g, '') : ch;
      return /^[\u0000-\u00ff]+$/.test(basis) ? basis : '?';
    });
  }

  /** Macht doc.text und doc.splitTextToSize eines jsPDF-Dokuments zeichensicher. */
  function pdfSchriftSicher(doc) {
    if (!doc || doc.__zeichenSicher) return doc;
    var origText = doc.text.bind(doc);
    doc.text = function (text) {
      var args = Array.prototype.slice.call(arguments, 1);
      var t = Array.isArray(text) ? text.map(pdfText) : pdfText(text);
      return origText.apply(null, [t].concat(args));
    };
    if (doc.splitTextToSize) {
      var origSplit = doc.splitTextToSize.bind(doc);
      doc.splitTextToSize = function (text) {
        var args = Array.prototype.slice.call(arguments, 1);
        return origSplit.apply(null, [pdfText(text)].concat(args));
      };
    }
    if (doc.getTextWidth) {
      var origWidth = doc.getTextWidth.bind(doc);
      doc.getTextWidth = function (text) { return origWidth(pdfText(text)); };
    }
    doc.__zeichenSicher = true;
    return doc;
  }

  // ==========================================================================
  // 5. Barrierefreiheit
  // ==========================================================================
  var lfd = 0;
  /** Verbindet Beschriftungen mit ihren Feldern und benennt Ja/Nein-Gruppen. */
  function beschriftungenVerbinden(root) {
    (root || document).querySelectorAll('.field-group').forEach(function (grp) {
      var lab = null;
      grp.querySelectorAll(':scope > label').forEach(function (l) { if (!lab && !l.querySelector('input, select, textarea')) lab = l; });
      if (!lab && grp.querySelector('.radio-group, .checkbox-group')) lab = vorUeberschrift(grp);
      if (!lab) return;
      var feld = grp.querySelector('input:not([type=radio]):not([type=checkbox]):not([type=hidden]), select, textarea');
      if (feld && !lab.htmlFor) {
        if (!feld.id) feld.id = 'fld_' + (feld.name || 'feld').replace(/[^\w-]/g, '_') + '_' + (++lfd);
        lab.htmlFor = feld.id;
      }
      var gruppe = grp.querySelector('.radio-group, .checkbox-group');
      if (gruppe && !gruppe.getAttribute('aria-labelledby')) {
        if (!lab.id) lab.id = 'lbl_' + (++lfd);
        gruppe.setAttribute('role', gruppe.classList.contains('radio-group') ? 'radiogroup' : 'group');
        gruppe.setAttribute('aria-labelledby', lab.id);
      }
    });
  }

  function beschriftungenBeobachten(form) {
    beschriftungenVerbinden(form);
    if (!global.MutationObserver) return;
    var geplant = false;
    new MutationObserver(function () {
      if (geplant) return;
      geplant = true;
      setTimeout(function () { geplant = false; beschriftungenVerbinden(form); }, 50);
    }).observe(form, { childList: true, subtree: true });
  }

  /** Dialog zugänglich machen: Rolle, Fokus hinein, Tab bleibt drin, Escape schließt. */
  function dialogZugaenglich(overlay, schliessen) {
    if (!overlay) return;
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    var titel = overlay.querySelector('h2, h3');
    if (titel) { if (!titel.id) titel.id = 'dlg_titel_' + (++lfd); overlay.setAttribute('aria-labelledby', titel.id); }
    var vorher = document.activeElement;
    function fokussierbar() {
      return Array.prototype.filter.call(overlay.querySelectorAll('button, a[href], input, select, textarea, summary, [tabindex]:not([tabindex="-1"])'),
        function (e) { return !e.disabled && e.getClientRects().length; });
    }
    var erstes = fokussierbar()[0];
    if (erstes) setTimeout(function () { try { erstes.focus(); } catch (e) {} }, 50);
    overlay.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && schliessen) { schliessen(); if (vorher && vorher.focus) vorher.focus(); return; }
      if (ev.key !== 'Tab') return;
      var liste = fokussierbar();
      if (!liste.length) return;
      var a = liste[0], z = liste[liste.length - 1];
      if (ev.shiftKey && document.activeElement === a) { ev.preventDefault(); z.focus(); }
      else if (!ev.shiftKey && document.activeElement === z) { ev.preventDefault(); a.focus(); }
    });
  }

  // ==========================================================================
  // 6. Personenblöcke: Verringern nur mit Rückfrage
  // ==========================================================================
  /** true, wenn in den Blöcken (Elemente) irgendein Feld ausgefüllt ist. */
  function bloeckeHabenDaten(bloecke) {
    return Array.prototype.some.call(bloecke || [], function (b) {
      return Array.prototype.some.call(b.querySelectorAll('input, select, textarea'), function (el) {
        if (el.type === 'radio' || el.type === 'checkbox') return el.checked && !el.defaultChecked;
        if (el.tagName === 'SELECT') {
          // Auswahllisten haben kein defaultValue: mit der vorausgewählten Option vergleichen
          var vor = Array.prototype.find.call(el.options, function (o) { return o.defaultSelected; }) || el.options[0];
          return el.selectedIndex >= 0 && el.options[el.selectedIndex] !== vor && String(el.value || '').trim() !== '';
        }
        return String(el.value || '').trim() !== '' && el.value !== el.defaultValue;
      });
    });
  }

  global.FormularGemeinsam = {
    versendeFormular: versendeFormular,
    versandErfolgHtml: versandErfolgHtml,
    feldIstSichtbar: feldIstSichtbar,
    feldBezeichnung: feldBezeichnung,
    emailGueltig: emailGueltig,
    pflichtfelderPruefen: pflichtfelderPruefen,
    sichtbareFelder: sichtbareFelder,
    lesbarerWert: lesbarerWert,
    pdfText: pdfText,
    pdfSchriftSicher: pdfSchriftSicher,
    beschriftungenVerbinden: beschriftungenVerbinden,
    beschriftungenBeobachten: beschriftungenBeobachten,
    dialogZugaenglich: dialogZugaenglich,
    bloeckeHabenDaten: bloeckeHabenDaten,
    get eigenerEndpunkt() { return EIGENER_ENDPUNKT; }
  };
})(window);
