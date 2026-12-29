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
    o.querySelector('.thu span').textContent = t.querySelector('.thu').textContent.replace(/^Thử:\s*/, '');
  }
  gay.forEach(function (g) { g.onclick = function () { rut(g.getAttribute('data-id')); }; });
  rut((location.hash && document.getElementById(location.hash.slice(1)) && /(^| )the( |$)/.test(document.getElementById(location.hash.slice(1)).className)) ? location.hash.slice(1) : gay[0].getAttribute('data-id'));

  // Tìm (gõ không dấu cũng ra) và lọc theo chủ đề
  function gon(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd'); }
  var the = ds('.the'), q = mot('#q'), nut = ds('.loc button'), cd = '';
  function loc() {
    var tu = gon(q.value.trim()), co = 0;
    the.forEach(function (t) {
      t.hidden = (cd !== '' && t.getAttribute('data-cd') !== cd) || gon(t.textContent).indexOf(tu) < 0;
      if (!t.hidden) co++;
    });
    mot('#trong').hidden = co > 0;
  }
  q.oninput = loc;
  nut.forEach(function (b) {
    b.onclick = function () {
      cd = b.getAttribute('data-loc');
      nut.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      loc();
    };
  });
})();
