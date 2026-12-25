/* Viết theo cú pháp cũ để trình duyệt tivi đời thấp vẫn chạy */
(function () {
  var r = document.documentElement, den = document.getElementById('den');
  if (den) den.onclick = function () {
    var v = r.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    r.setAttribute('data-theme', v);
    try { localStorage.setItem('pho-nen', v); } catch (e) {}
  };
  if (!/(^| )tv( |$)/.test(r.className)) return;

  /* Tivi: phím mũi tên trên điều khiển nhảy tới nút gần nhất theo hướng bấm */
  function ds() {
    var a = document.querySelectorAll('a[href],button'), k = [], i, b;
    for (i = 0; i < a.length; i++) { b = a[i].getBoundingClientRect(); if (b.width && b.height) k.push([a[i], b]); }
    return k;
  }
  function den_o(e) { e.focus(); if (e.scrollIntoView) { try { e.scrollIntoView({ block: 'center', inline: 'center' }); } catch (x) { e.scrollIntoView(); } } }
  var H = { 37: 'l', 38: 'u', 39: 'r', 40: 'd', ArrowLeft: 'l', ArrowUp: 'u', ArrowRight: 'r', ArrowDown: 'd' };
  document.addEventListener('keydown', function (ev) {
    var h = H[ev.key] || H[ev.keyCode]; if (!h || ev.defaultPrevented) return;
    var o = document.activeElement, l = ds(), i, b, dx, dy, d, tot = null, min = 1e9, p, q;
    if (!o || o === document.body) { if (l.length) { ev.preventDefault(); den_o(l[0][0]); } return; }
    p = o.getBoundingClientRect(); var cx = p.left + p.width / 2, cy = p.top + p.height / 2;
    for (i = 0; i < l.length; i++) {
      if (l[i][0] === o) continue; b = l[i][1]; dx = b.left + b.width / 2 - cx; dy = b.top + b.height / 2 - cy;
      if (h === 'l' && b.right > p.left + 4 || h === 'r' && b.left < p.right - 4 || h === 'u' && b.bottom > p.top + 4 || h === 'd' && b.top < p.bottom - 4) continue;
      if ((h === 'l' || h === 'r') && (b.bottom <= p.top || b.top >= p.bottom)) continue;
      q = h === 'l' || h === 'r'; d = q ? Math.abs(dx) + 3 * Math.abs(dy) : Math.abs(dy) + .6 * Math.abs(dx);
      if (d < min) { min = d; tot = l[i][0]; }
    }
    ev.preventDefault();
    var xa = window.innerHeight * .55, y = tot && tot.getBoundingClientRect();
    /* đoạn chữ dài ở giữa: cuộn từng nấc cho kịp đọc rồi mới nhảy tới nút */
    if ((h === 'd' || h === 'u') && (!tot || (h === 'd' ? y.top > window.innerHeight * 1.1 : y.bottom < -window.innerHeight * .1))) window.scrollBy(0, h === 'd' ? xa : -xa);
    else if (tot) den_o(tot);
  });
})();
