// Slide Studio · Prüfung scrollbarer Seiten an Scroll-Stationen (Onepager, Leave-behind mit Scroll-Bühnen).
// Im Browser-Werkzeug (javascript_tool) auf der geöffneten Seite ausführen; das Ergebnis ist ein Promise mit { probleme, stationen }.
// Gegenstück zu overflow-check.js: scrollt die Seite und jede Bühne (data-buehne) an feste Stationen, wartet je zwei Frames und misst.
// Meldet hängende oder nicht stehende Bühnen, Haltepunkte, die nie ganz zu sehen sind, abgeschnittenen Text im stehenden Bild,
// waagrechtes Scrollen, hängendes Einblenden und (als Hinweis) eine Farbnaht nach einer Bühne. Stellt die Scrollposition am Ende wieder her.
(async () => {
  const html = document.documentElement, startY = scrollY, sanft = html.hasAttribute('data-sanft');
  const probleme = [], stationen = [];
  const name = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).join('.') : '');
  const kurz = el => (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 60);
  const frames = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const fertig = () => document.getAnimations?.().forEach(a => { try { a.finish(); } catch (e) { /* endlose Animationen */ } });
  const maxY = () => Math.max(0, html.scrollHeight - innerHeight);
  const springe = async y => {
    y = Math.round(Math.max(0, Math.min(maxY(), y)));
    try { scrollTo({ top: y, behavior: 'instant' }); } catch (e) { scrollTo(0, y); }
    await frames(); fertig(); await frames();
    return y;
  };
  const melden = (typ, el, extra) => {
    const schluessel = typ + '|' + (el ? name(el) + kurz(el) : '');
    if (probleme.some(p => p._s === schluessel)) return;
    probleme.push(Object.assign({ _s: schluessel, typ }, el ? { el: name(el), text: kurz(el) } : {}, extra || {}));
  };
  const imFenster = r => r.width > 0 && r.height > 0 && r.top >= -1 && r.left >= -1 && r.bottom <= innerHeight + 1 && r.right <= html.clientWidth + 1;
  const deckkraft = (el, bis) => { let o = 1; for (let x = el; x && x !== bis.parentElement; x = x.parentElement) o *= +getComputedStyle(x).opacity; return o; };
  const waagrecht = wo => { if (html.scrollWidth > html.clientWidth + 1) melden('Waagrechtes Scrollen', null, { wo, breite: html.scrollWidth + ' > ' + html.clientWidth }); };

  try {
    html.removeAttribute('data-sanft');   // direkt scrollen, ohne Glätter
    fertig();

    // ---------------------------------------------------------------- 1. Durchscrollen (Einblenden, waagrechtes Scrollen)
    for (let y = 0; ; y += Math.max(200, innerHeight * 0.5)) {
      const ist = await springe(y);
      waagrecht('beim Durchscrollen bei y=' + ist);
      if (ist >= maxY()) break;
    }
    await springe(maxY()); await frames();
    if (html.classList.contains('sc-an'))
      document.querySelectorAll('[data-einblenden],[data-einblenden-gruppe]').forEach(el => {
        if (!el.closest('.slide') && !el.classList.contains('sc-da')) melden('Einblenden hängt (nach Durchscrollen unsichtbar)', el);
      });

    // ---------------------------------------------------------------- 2. Stationen der Seite
    const haltepunkte = new Map();   // Element → an einer Station vollständig im Fenster und aktiv?
    const halte = [...document.querySelectorAll('[data-etappen-text],[data-schritt],[data-band] > li')].filter(el => !el.closest('.slide'));
    halte.forEach(el => haltepunkte.set(el, false));
    const haltePruefen = () => halte.forEach(el => { if (!haltepunkte.get(el) && el.classList.contains('ist-aktiv') && imFenster(el.getBoundingClientRect())) haltepunkte.set(el, true); });
    for (const anteil of [0, 0.25, 0.5, 0.75, 1]) {
      const y = await springe(maxY() * anteil);
      stationen.push({ station: 'Seite ' + Math.round(anteil * 100) + ' %', y });
      waagrecht('Seite ' + Math.round(anteil * 100) + ' %'); haltePruefen();
    }
    // Stehende Grafik mit Schritten: jeder Schritt einmal in der Aktivierungszone (55 % der Fensterhöhe)
    for (const s of document.querySelectorAll('[data-scrolly] [data-schritt]')) {
      const r = s.getBoundingClientRect();
      const y = await springe(scrollY + r.top + r.height / 2 - innerHeight * 0.55);
      stationen.push({ station: 'Schritt ' + s.dataset.schritt, y }); haltePruefen();
    }

    // ---------------------------------------------------------------- 3. Stationen je Bühne
    const buehnen = [...document.querySelectorAll('[data-buehne]')].filter(b => !b.closest('.slide') && b.firstElementChild);
    for (const [bi, b] of buehnen.entries()) {
      const bild = b.firstElementChild, nr = 'Bühne ' + (bi + 1);
      const lage = () => { const r = b.getBoundingClientRect(); return { oben: r.top + scrollY, spiel: r.height - (bild.offsetHeight || innerHeight) }; };
      const yBei = p => { const l = lage(); return l.oben + p * Math.max(0, l.spiel); };
      const ps = new Set([0, 0.25, 0.5, 0.75, 1]);
      b.querySelectorAll('[data-fenster]').forEach(f => {
        const m = String(f.dataset.fenster).replace(/,/g, '.').match(/([\d.]+)\s*[-–]\s*([\d.]+)/);
        if (m) ps.add((+m[1] + +m[2]) / 2);
      });
      const etappen = b.querySelector('[data-pfad]') ? b.querySelector('[data-pfad]').querySelectorAll('[data-etappe]').length : 0;
      for (let i = 0; i < etappen; i++) ps.add(0.06 + (i + 0.5) * (0.92 - 0.06) / etappen);
      const liste = [...ps].map(p => Math.max(0, Math.min(1, p))).sort((x, y) => x - y).filter((p, i, a) => !i || p - a[i - 1] > 0.01);

      const gesteuert = [...b.querySelectorAll('[data-fenster],[data-ab],[data-etappe],[data-reiter],[data-band],[data-band] > li,[data-pfad-zaehler],[data-etappen-text]')];
      const abdruck = () => {
        const cs = getComputedStyle(b);
        return [cs.getPropertyValue('--p').trim()].concat(gesteuert.map(el => {
          const c = getComputedStyle(el);
          return [c.getPropertyValue('--t').trim(), c.transform, c.opacity, c.strokeDashoffset, el.getAttribute('transform') || '', el.matches('[data-pfad-zaehler]') ? el.textContent : ''].join('~');
        })).join('|');
      };
      let vorher = null;
      for (const p of liste) {
        const y = await springe(yBei(p));
        const pIst = getComputedStyle(b).getPropertyValue('--p').trim();
        stationen.push({ station: nr + ' p=' + p.toFixed(2), y, p: pIst || '–' });
        haltePruefen(); waagrecht(nr + ' p=' + p.toFixed(2));
        const jetzt = abdruck();
        if (vorher && vorher.abdruck === jetzt && Math.abs(vorher.y - y) > 2)
          melden('Bühne hängt (keine Änderung zwischen zwei Stationen)', b, { zwischen: 'p=' + vorher.p.toFixed(2) + ' und p=' + p.toFixed(2), hinweis: pIst ? '' : 'keine Variable --p: Modul scrolly eingebaut?' });
        vorher = { abdruck: jetzt, y, p };

        if (Math.abs(p - 0.5) < 0.006) {
          // Bühne steht nicht: das erste Kind muss an der Fensteroberkante liegen
          const top = bild.getBoundingClientRect().top;
          if (Math.abs(top) > 2) {
            let ursache = 'unbekannt (position: sticky gesetzt?)';
            for (let x = b.parentElement; x; x = x.parentElement) {
              const c = getComputedStyle(x);
              if (!/^(visible|clip)$/.test(c.overflowX) || !/^(visible|clip)$/.test(c.overflowY)) { ursache = 'Vorfahre ' + name(x) + ' hat overflow ' + c.overflowX + '/' + c.overflowY + ' (overflow-x: clip statt hidden nehmen)'; break; }
              if (c.transform !== 'none') { ursache = 'Vorfahre ' + name(x) + ' hat transform'; break; }
            }
            melden('Bühne steht nicht (erstes Kind bei p=0,5 nicht an der Fensteroberkante)', b, { abstand: Math.round(top) + ' px', ursache });
          }
          // Text abgeschnitten im stehenden Bild
          bild.querySelectorAll('*').forEach(el => {
            if (!(el instanceof HTMLElement)) return;
            if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
            const cs = getComputedStyle(el);
            if (cs.display === 'none' || cs.visibility === 'hidden' || deckkraft(el, bild) < 0.05) return;
            const r = el.getBoundingClientRect(); if (!r.width || !r.height) return;
            const imBand = !!el.closest('[data-band]');
            if (r.top < -1 || r.bottom > innerHeight + 1 || (!imBand && (r.left < -1 || r.right > html.clientWidth + 1)))
              melden('Text ragt aus dem Fenster (stehendes Bild)', el, { stelle: nr + ' p=0,5' });
            for (let x = el.parentElement; x && x !== bild.parentElement; x = x.parentElement) {
              const c = getComputedStyle(x);
              if (c.overflowX === 'visible' && c.overflowY === 'visible') continue;
              if (imBand && x.matches('[data-band] figure, .sc-buehne > *')) continue;
              const k = x.getBoundingClientRect();
              if (r.bottom > k.bottom + 1 || r.top < k.top - 1 || (!imBand && (r.right > k.right + 1 || r.left < k.left - 1))) {
                melden('Text von einem Vorfahren gekappt (stehendes Bild)', el, { vorfahre: name(x), stelle: nr + ' p=0,5' }); break;
              }
            }
          });
        }
      }

      // Naht nach der Bühne (Hinweis): Farbe unten im stehenden Bild bei p=1 gegen den folgenden Abschnitt
      const folgend = b.nextElementSibling;
      if (folgend) {
        await springe(yBei(1));
        const farbe = el => {   // erste deckende Hintergrundfläche: { rgb } oder { rgb: null } bei Verlauf/Bild, dazu das Element
          for (let x = el; x; x = x.parentElement) {
            const c = getComputedStyle(x);
            const m = c.backgroundColor.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
            if (m && (m[4] === undefined || +m[4] > 0.5)) return { rgb: [+m[1], +m[2], +m[3]], el: x };
            if (c.backgroundImage !== 'none') return { rgb: null, el: x };
          }
          return { rgb: [255, 255, 255], el: null };
        };
        const r = bild.getBoundingClientRect(), x = Math.round(html.clientWidth / 2), yu = Math.min(innerHeight - 1, Math.round(r.bottom - 3));
        const unten = document.elementsFromPoint(x, yu).find(el => bild.contains(el)) || bild;
        const a = farbe(unten), c = farbe(folgend), text = f => (f.rgb ? 'rgb(' + f.rgb.join(',') + ')' : 'Verlauf/Bild') + (f.el ? ' an ' + name(f.el) : '');
        if (a.el !== c.el && (!a.rgb || !c.rgb ? a.rgb !== c.rgb : Math.hypot(a.rgb[0] - c.rgb[0], a.rgb[1] - c.rgb[1], a.rgb[2] - c.rgb[2]) > 40))
          melden('Hinweis: Naht nach der Bühne (Farbe unten im stehenden Bild weicht vom folgenden Abschnitt ab)', b,
            { unten: text(a), folgend: text(c), rat: '.buehne-auslauf mit --auslauf in der Farbe des folgenden Abschnitts', stufe: 'hinweis' });
      }
    }

    // ---------------------------------------------------------------- 4. Haltepunkte, die nie ganz zu sehen waren
    haltepunkte.forEach((gesehen, el) => { if (!gesehen) melden('Haltepunkt nie ganz zu sehen (an keiner Station vollständig im Fenster und aktiv)', el); });
  } finally {
    if (sanft) html.setAttribute('data-sanft', '');
    try { scrollTo({ top: startY, behavior: 'instant' }); } catch (e) { scrollTo(0, startY); }
  }
  probleme.forEach(p => delete p._s);
  return { probleme: probleme.length ? probleme : 'OK – Bühnen laufen und stehen, Haltepunkte sichtbar, nichts abgeschnitten, kein waagrechtes Scrollen.', stationen };
})();
