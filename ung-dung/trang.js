/* Viết theo cú pháp cũ để trình duyệt tivi đời thấp vẫn chạy */
(function () {
  var r = document.documentElement, den = document.getElementById('den');
  if (den) den.onclick = function () {
    var v = r.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    r.setAttribute('data-theme', v);
    try { localStorage.setItem('pho-nen', v); } catch (e) {}
  };

  /* Hỏi GitHub bản phát hành mới nhất ngay khi mở trang, khỏi chờ lịch đồng bộ.
     Không hỏi được thì giữ nguyên nội dung đã dựng sẵn. */
  var CHU = 'future-edu-vn';
  function luc(s) { return new Date(s).getTime(); }
  function hai(n) { return (n < 10 ? '0' : '') + n; }
  function ngay(s) { var d = new Date(luc(s) + 7 * 36e5); return hai(d.getUTCDate()) + '/' + hai(d.getUTCMonth() + 1) + '/' + d.getUTCFullYear(); }
  function nang(b) { return b >= 1e6 ? (b / 1e6).toFixed(1).replace('.', ',') + ' MB' : Math.max(1, Math.round(b / 1e3)) + ' KB'; }
  function hoi(chu, kho, xong) {
    var k = 'ph-' + kho, c; try { c = JSON.parse(sessionStorage.getItem(k)); } catch (e) {}
    if (c && new Date().getTime() - c.t < 6e5) return xong(c.d);
    var x = new XMLHttpRequest(); x.open('GET', 'https://api.github.com/repos/' + chu + '/' + kho + '/releases?per_page=15'); x.timeout = 8000;
    x.onload = function () {
      if (x.status !== 200) return; var l, d = [], i, a, n;
      try { l = JSON.parse(x.responseText); } catch (e) { return; }
      for (i = 0; i < l.length; i++) if (!l[i].draft && !l[i].prerelease) { a = []; for (n = 0; n < l[i].assets.length; n++) a.push([l[i].assets[n].name, l[i].assets[n].size, l[i].assets[n].browser_download_url]); d.push([l[i].tag_name, l[i].published_at, a, l[i].body || '']); }
      try { sessionStorage.setItem(k, JSON.stringify({ t: new Date().getTime(), d: d })); } catch (e) {}
      xong(d);
    };
    x.send();
  }
  function moi(t) { var o = [], i, l = t.split('\n'), b = 0; for (i = 0; i < l.length; i++) { if (/^\s*[-*] /.test(l[i]) && !/SHA-256/.test(l[i])) { b = 1; o.push(l[i].replace(/^\s*[-*] /, '').replace(/[`*]/g, '')); } else if (b && l[i].trim()) break; } return o.slice(0, 12); }
  function sua(nut) {
    var tai; try { tai = JSON.parse(nut.getAttribute('data-tai')); } catch (e) { return; }
    var chu = nut.getAttribute('data-so-huu') || CHU;
    hoi(chu, nut.getAttribute('data-kho'), function (d) {
      var kq = [], doi = 0, i, n, m, a, cu, r1, g = 'https://github.com/' + chu + '/';
      d.sort(function (p, q) { return luc(q[1]) - luc(p[1]); });
      for (i = 0; i < tai.length; i++) { m = null;
        for (n = 0; n < d.length && !m; n++) if (new RegExp(tai[i][1]).test(d[n][0])) for (a = 0; a < d[n][2].length && !m; a++) if (new RegExp(tai[i][2], 'i').test(d[n][2][a][0]) && d[n][2][a][2].indexOf(g) === 0) m = { may: tai[i][0], so: (/\d+(\.\d+)*/.exec(d[n][0]) || [d[n][0]])[0], luc: d[n][1], co: d[n][2][a][1], link: d[n][2][a][2], moi: moi(d[n][3]) };
        if (m) kq.push(m); }
      for (i = kq.length - 1; i >= 0; i--) { cu = null; a = nut.querySelectorAll('a[data-may]'); for (n = 0; n < a.length; n++) if (a[n].getAttribute('data-may') === kq[i].may) cu = a[n];
        if (cu && luc(cu.getAttribute('data-luc')) >= luc(kq[i].luc)) continue; doi = 1;
        if (!cu) { cu = document.createElement('a'); cu.className = 'chinh'; cu.setAttribute('data-may', kq[i].may); cu.appendChild(document.createTextNode((nut.getAttribute('data-chu') || 'Tải cho ') + kq[i].may)); nut.insertBefore(cu, nut.firstChild); }
        cu.href = kq[i].link; cu.setAttribute('data-luc', kq[i].luc);
        a = document.querySelectorAll('.moi .o'); for (n = 0; n < a.length; n++) { r1 = a[n].querySelector('h3'); if (r1.textContent.indexOf(kq[i].may + ' ') !== 0 || !kq[i].moi.length) continue; r1.textContent = kq[i].may + ' ' + kq[i].so + ' · ' + ngay(kq[i].luc); r1 = a[n].querySelector('ul'); r1.innerHTML = ''; for (m = 0; m < kq[i].moi.length; m++) { cu = document.createElement('li'); cu.textContent = kq[i].moi[m]; r1.appendChild(cu); } }
      }
      a = document.querySelectorAll('[data-can]'); for (n = 0; n < a.length; n++) for (i = 0; i < kq.length; i++) if (a[n].getAttribute('data-can') === kq[i].may) a[n].hidden = false;
      if (!doi) return;
      a = nut.querySelector('.cho'); if (a) nut.removeChild(a);
      a = (nut.parentNode).querySelector('.bm'); if (!a) return; m = [];
      for (i = 0; i < kq.length; i++) m.push(kq[i].may + ' ' + kq[i].so + (a.getAttribute('data-dai') ? ', ' + ngay(kq[i].luc) + ', ' + nang(kq[i].co) : ''));
      a.innerHTML = '<br>'; a.appendChild(document.createTextNode('Bản mới nhất: ' + m.join(' · ')));
    });
  }
  var nut = document.querySelectorAll('.nut[data-kho]'), ii; for (ii = 0; ii < nut.length; ii++) if (nut[ii].getAttribute('data-kho')) sua(nut[ii]);

  /* Ảnh màn hình: nút lật thay cho vuốt */
  var anh = document.querySelector('.anh'), lat = document.querySelector('.lat');
  if (anh && lat) (function () {
    var n = lat.querySelectorAll('button');
    function xet() { var het = anh.scrollWidth - anh.clientWidth; lat.hidden = het < 8; n[0].disabled = anh.scrollLeft < 8; n[1].disabled = anh.scrollLeft > het - 8; }
    function lui(k) { var x = anh.scrollLeft + k * anh.clientWidth * .8, em = !(window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches); if (anh.scrollBy && em) { try { anh.scrollTo({ left: x, behavior: 'smooth' }); return; } catch (e) {} } anh.scrollLeft = x; }
    n[0].onclick = function () { lui(-1); }; n[1].onclick = function () { lui(1); };
    anh.addEventListener('scroll', xet); window.addEventListener('resize', xet); window.addEventListener('load', xet); xet();
  })();

  /* Mục lục: gạch chân phần đang đọc */
  var ml = document.querySelectorAll('.muc-luc a:not(.ve)');
  if (ml.length && window.IntersectionObserver) (function () {
    var io = new IntersectionObserver(function (l) { var i, k; for (i = 0; i < l.length; i++) for (k = 0; k < ml.length; k++) if (ml[k].getAttribute('href') === '#' + l[i].target.id) { if (l[i].isIntersecting) ml[k].setAttribute('aria-current', 'true'); else ml[k].removeAttribute('aria-current'); } }, { rootMargin: '-25% 0px -74% 0px' }), i, m;
    for (i = 0; i < ml.length; i++) { m = document.getElementById(ml[i].getAttribute('href').slice(1)); if (m) io.observe(m); }
  })();
  if (!/(^| )tv( |$)/.test(r.className)) return;

  /* Tivi: phím mũi tên trên điều khiển nhảy tới nút gần nhất theo hướng bấm */
  function ds() {
    var a = document.querySelectorAll('a[href],button,summary'), k = [], i, b;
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
