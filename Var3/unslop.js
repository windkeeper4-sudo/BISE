/* Var3 polish pass (Dec 6, v2): runs before app.js on the u-*.html copies.
   Highlighter density only: a paragraph keeps at most two marks, preferring the ones with figures in them.
   Colours, headline marks, the hero survey notes, ledgers and the key-number row are untouched. */
(function () {
  const skip = (el) => el.closest('h1, h2, h3, .note-sheet, .ledger, .figures, .inscription, .bars');
  const blocks = new Set();
  document.querySelectorAll('mark').forEach((m) => { if (!skip(m)) blocks.add(m.closest('p, li, td, q, div')); });
  blocks.forEach((b) => {
    if (!b) return;
    const marks = [...b.querySelectorAll('mark')].filter((m) => !skip(m));
    if (marks.length <= 2) return;
    const ranked = [...marks].sort((a, c) => (/\d/.test(c.textContent) - /\d/.test(a.textContent)) || (marks.indexOf(a) - marks.indexOf(c)));
    const keep = new Set(ranked.slice(0, 2));
    marks.forEach((m) => { if (!keep.has(m)) m.replaceWith(...m.childNodes); });
  });
})();
