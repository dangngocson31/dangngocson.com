(function () {
  var r = document.documentElement, mot = function (s) { return document.querySelector(s); }, ds = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  mot('#den').onclick = function () {
    var v = r.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    r.setAttribute('data-theme', v);
    try { localStorage.setItem('pho-nen', v); } catch (e) {}
  };

  // Rút một gáy sách: đổ nội dung thẻ tương ứng vào ô đang mở
  var gay = ds('.gay'), o = mot('#dang-mo');
  function rut(id) {
    var t = document.getElementById(id);
    if (!t) return;
    gay.forEach(function (g) { g.setAttribute('aria-pressed', g.getAttribute('data-id') === id); });
    o.querySelector('.cd').className = 'cd ' + t.getAttribute('data-cd');
    o.querySelector('.cd').textContent = t.querySelector('.cd').textContent;
    o.querySelector('h2').textContent = t.querySelector('h3').textContent;
    o.querySelector('.tg').textContent = t.querySelector('.tg').textContent;
    o.querySelector('.y').textContent = t.querySelector('.y').textContent;
    o.querySelector('.mo').innerHTML = t.querySelector('.mo').innerHTML;
  }
  gay.forEach(function (g) { g.onclick = function () { rut(g.getAttribute('data-id')); }; });
  var muon = gay.filter(function (g) { return '#' + g.getAttribute('data-id') === location.hash; })[0];
  rut(muon ? muon.getAttribute('data-id') : gay[0].getAttribute('data-id'));

  // Tìm (gõ không dấu cũng ra) và lọc theo chủ đề
  function gon(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd'); }
  var the = ds('.the'), q = mot('#q'), nut = ds('.loc button'), bo = mot('#bo-loc');
  // Lĩnh vực: chọn nhiều thì cộng lại. Chủ đề: chọn nhiều thì phải có đủ.
  function loc() {
    var tu = gon(q.value.trim()), co = 0;
    var chon = nut.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; });
    var cd = chon.map(function (b) { return b.getAttribute('data-cd'); }).filter(Boolean);
    var nhan = chon.map(function (b) { return b.getAttribute('data-nhan'); }).filter(Boolean);
    the.forEach(function (t) {
      var n = t.getAttribute('data-nhan').split('|');
      t.hidden = (cd.length > 0 && cd.indexOf(t.getAttribute('data-cd')) < 0) ||
        !nhan.every(function (x) { return n.indexOf(x) >= 0; }) || gon(t.textContent).indexOf(tu) < 0;
      if (!t.hidden) co++;
    });
    mot('#trong').hidden = co > 0;
    mot('#so').textContent = co + ' cuốn';
    bo.hidden = !chon.length && !tu;
  }
  q.oninput = loc;
  nut.forEach(function (b) {
    b.onclick = function () { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true'); loc(); };
  });
  bo.onclick = function () { q.value = ''; nut.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); }); loc(); };
})();
