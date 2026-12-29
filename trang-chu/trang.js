(function () {
  var r = document.documentElement, q = document.getElementById('q');
  var bo = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').trim(); };
  var o = [].slice.call(document.querySelectorAll('[data-nhom].card'));
  var nut = [].slice.call(document.querySelectorAll('.tile'));
  var nhom = '';
  function loc() {
    var tu = bo(q.value), so = 0;
    o.forEach(function (c) {
      var hop = (!nhom || c.getAttribute('data-nhom') === nhom) && bo(c.getAttribute('data-tim')).indexOf(tu) >= 0;
      c.hidden = !hop; if (hop) so++;
    });
    var chon = nut.filter(function (b) { return b.getAttribute('data-nhom') === nhom; })[0];
    nut.forEach(function (b) { b.setAttribute('aria-pressed', String(b === chon)); });
    document.getElementById('ten-muc').textContent = chon ? chon.getAttribute('data-ten') : o.length + ' công cụ chọn lọc';
    document.getElementById('so').textContent = 'Đang hiện ' + so + ' công cụ';
    document.getElementById('bo-loc').hidden = !nhom && !tu;
    document.getElementById('trong').hidden = so > 0;
  }
  function theoDiaChi() {
    // Liên kết cũ tới kệ sách ở trang chủ: chuyển sang /tu-sach/
    if (location.hash && !/^#(nhom=|cong-cu$)/.test(location.hash)) { location.replace('/tu-sach/' + location.hash); return; }
    var m = /^#nhom=([a-z]+)$/.exec(location.hash);
    nhom = m && nut.some(function (b) { return b.getAttribute('data-nhom') === m[1]; }) ? m[1] : '';
    loc();
  }
  function ghiDiaChi() { history.replaceState(null, '', nhom ? '#nhom=' + nhom : location.pathname + location.search); }
  q.addEventListener('input', loc);
  q.addEventListener('keydown', function (e) { if (e.key === 'Enter') { q.blur(); document.getElementById('cong-cu').scrollIntoView(); } });
  nut.forEach(function (b) {
    b.addEventListener('click', function () { var m = b.getAttribute('data-nhom'); nhom = nhom === m ? '' : m; ghiDiaChi(); loc(); });
  });
  document.getElementById('bo-loc').addEventListener('click', function () { nhom = ''; q.value = ''; ghiDiaChi(); loc(); });
  document.getElementById('den').addEventListener('click', function () {
    var v = r.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    r.setAttribute('data-theme', v);
    try { localStorage.setItem('pho-nen', v); } catch (e) {}
  });
  window.addEventListener('hashchange', theoDiaChi);
  theoDiaChi();
})();
