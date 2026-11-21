// Slide Studio · Prüfung auf abgeschnittenen Text und ungleiche Karten.
// Im Browser-Werkzeug (javascript_tool) auf der geöffneten Seite ausführen. Ergebnis: Liste der Probleme.
// Prüft Folien (.slide) und Onepager-Seiten (.page), dazu den Umbruch zweifarbiger Überschriften. Animationen werden vorher auf ihren Endzustand gesetzt.
(() => {
  document.getAnimations?.().forEach(a => { try { a.finish(); } catch (e) { /* endlose Animationen */ } });
  const probleme = [];
  const name = el => el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).join('.') : '');
  const sichtbar = el => { const cs = getComputedStyle(el); return cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity !== 0; };

  document.querySelectorAll('.slide, .page').forEach((flaeche, fi) => {
    const fr = flaeche.getBoundingClientRect();
    if (fr.width === 0 || !sichtbar(flaeche)) return; // ausgeblendete Deck-Folie (visibility:hidden) überspringen
    flaeche.querySelectorAll('*').forEach(el => {
      if (!(el instanceof HTMLElement) || !sichtbar(el)) return; // SVG-Text u. ä. auslassen
      const hatText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (!hatText) return;
      const cs = getComputedStyle(el);
      const kappt = cs.overflowX !== 'visible' || cs.overflowY !== 'visible' || cs.textOverflow === 'ellipsis';
      if (kappt && (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 2))
        probleme.push({ flaeche: fi + 1, typ: 'Text abgeschnitten', el: name(el), text: el.textContent.trim().slice(0, 60) });
      const r = el.getBoundingClientRect();
      if (r.width && (r.right > fr.right + 1 || r.bottom > fr.bottom + 1 || r.left < fr.left - 1))
        probleme.push({ flaeche: fi + 1, typ: 'ragt über die Fläche', el: name(el), text: el.textContent.trim().slice(0, 60) });
      const karte = el.closest('.card');
      if (karte && karte !== el) {
        const kr = karte.getBoundingClientRect();
        if (r.bottom > kr.bottom + 1 || r.right > kr.right + 1)
          probleme.push({ flaeche: fi + 1, typ: 'Text läuft aus der Karte', el: name(el), text: el.textContent.trim().slice(0, 60) });
      }
    });
    // Zweifarbige Überschriften und Kernsätze (Text + farbiger <span>): Umbruch nur zwischen den Farbteilen, nie unnötig
    const mitte = x => x.top + x.height / 2;
    flaeche.querySelectorAll('h1, h2, h3, .big, .quote').forEach(h => {
      const teil = [...h.children].find(c => c.tagName === 'SPAN' && c.className);
      if (!teil || !sichtbar(h)) return;
      const r = document.createRange();
      const zeilen = () => { r.selectNodeContents(h); return [...r.getClientRects()].filter(x => x.width > 1); };
      const fs = parseFloat(getComputedStyle(h).fontSize);
      const anzahl = zeilen().map(mitte).sort((a, b) => a - b).filter((m, i, a) => !i || m - a[i - 1] > fs / 2).length;
      if (anzahl < 2) return;
      r.setStart(h, 0); r.setEndBefore(teil);
      const vorn = [...r.getClientRects()].filter(x => x.width > 1).map(mitte);
      r.selectNodeContents(teil);
      const farbig = [...r.getClientRects()].filter(x => x.width > 1).map(mitte);
      if (vorn.some(a => farbig.some(b => Math.abs(a - b) < fs / 2)))
        probleme.push({ flaeche: fi + 1, typ: 'Umbruch mischt die Farbteile', el: name(h), text: h.textContent.trim().slice(0, 60) });
      const ps = getComputedStyle(h.parentElement);
      const platz = h.parentElement.clientWidth - parseFloat(ps.paddingLeft) - parseFloat(ps.paddingRight);
      const ws = h.style.whiteSpace; h.style.whiteSpace = 'nowrap';
      r.selectNodeContents(h); const breite = r.getBoundingClientRect().width;
      h.style.whiteSpace = ws;
      if (h.tagName !== 'H1' && breite <= platz - 2) // Titel (h1) dürfen bewusst schmal stehen, z. B. neben einem Bild
        probleme.push({ flaeche: fi + 1, typ: 'Umbruch ohne Not (max-width?)', el: name(h), text: h.textContent.trim().slice(0, 60) });
    });
    const reihen = {};
    flaeche.querySelectorAll('.card').forEach(c => {
      if (!sichtbar(c)) return;
      const r = c.getBoundingClientRect(); if (!r.height) return;
      (reihen[Math.round(r.top)] ||= []).push(Math.round(r.height));
    });
    Object.values(reihen).forEach(h => {
      if (h.length > 1 && Math.max(...h) - Math.min(...h) > 2)
        probleme.push({ flaeche: fi + 1, typ: 'Karten ungleich hoch', hoehen: h.join('/') });
    });
  });
  return probleme.length ? probleme : 'OK – nichts abgeschnitten, Karten gleich hoch, Überschriften sauber umbrochen.';
})();
