(function () {
  var r = document.documentElement, $ = function (i) { return document.getElementById(i); };
  var bo = function (s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').trim(); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  // Cách nhau một dấu cách để chỉ khớp từ đầu chữ
  var tach = function (s) { return ' ' + String(s).replace(/[^\p{L}\p{N}]+/gu, ' ').trim(); };
  var nf = function (n) { return n.toLocaleString('vi-VN'); };
  var ngay = function (s) { return String(s).split('-').reverse().join('/'); };
  var BUOC = 12, gioiHan = BUOC, muc = '', DS = [], TEN = {}, HUE = {}, LV = [], xong = false;

  // Liên kết cũ tới kệ sách ở trang chủ: chuyển sang /tu-sach/
  if (location.hash && !/^#(nhom=|kho$|chon$)/.test(location.hash)) { location.replace('/tu-sach/' + location.hash); return; }

  function nap(d) {
    var m = {};
    d.cats.forEach(function (c, i) {
      TEN[c.k] = c.n; HUE[c.k] = Math.round(i * 360 / d.cats.length);
      c.repos.forEach(function (x) { if (x.dv && !m[x.id]) { m[x.id] = Object.assign({ cat: c.k }, x); } });
    });
    TEN.dev = 'Công cụ lập trình, AI'; HUE.dev = 220;
    var vn = 0;
    d.vn.repos.forEach(function (x) {
      if (!x.dv) return;
      if (!m[x.id]) m[x.id] = Object.assign({}, x);
      m[x.id].vn = true; vn++;
    });
    DS = Object.keys(m).map(function (k) { var x = m[k]; var goc = [x.id, x.dv, x.d, x.l, TEN[x.cat]].join(' '); x.tim = tach(bo(goc)); x.dau = tach(goc.toLowerCase().normalize('NFC')); return x; });
    var dem = function (f) { return DS.filter(f).length; };
    LV = [['', 'Tất cả', DS.length], ['vn', 'Người Việt làm', vn]].concat(d.cats.map(function (c) {
      return [c.k, c.n, dem(function (x) { return x.cat === c.k; })];
    }));
    $('s1').textContent = nf(DS.length); $('s3').textContent = nf(vn); $('s4').textContent = ngay(d.date);
    xong = true;
  }

  function the(x) {
    var p = x.id.split('/'), web = x.h ? (/^https?:\/\//i.test(x.h) ? x.h : 'https://' + x.h) : '';
    var moi = ' target="_blank" rel="noopener nofollow"';
    return '<article class="card" style="--h:' + (HUE[x.cat] || 0) + '"><span class="nhan">' + esc(TEN[x.cat] || 'Khác') + (x.vn ? ' · Người Việt làm' : '') + '</span>' +
      '<h3>' + esc(p[1]) + '</h3><p class="mo-ta">' + esc(x.dv) + '</p>' +
      '<p class="meta"><span>★ ' + nf(x.s) + '</span><span>Cập nhật ' + ngay(x.p) + '</span>' + (x.r.indexOf('Không có license') >= 0 ? '<span>Chưa ghi giấy phép</span>' : '') + '</p>' +
      '<div class="nut-the">' + (web ? '<a class="open chinh" href="' + esc(web) + '"' + moi + ' aria-label="Dùng thử ' + esc(p[1]) + ' (mở thẻ mới)">Dùng thử</a>' : '') +
      '<a class="open" href="https://github.com/' + esc(x.id) + '"' + moi + ' aria-label="Xem trên GitHub: ' + esc(p[1]) + ' (mở thẻ mới)">Xem trên GitHub</a></div></article>';
  }

  function ve() {
    if (!xong) return;
    var go = $('q').value.trim().toLowerCase().normalize('NFC'), coDau = go !== bo(go);
    var khoa = coDau ? 'dau' : 'tim', cum = tach(coDau ? go : bo(go)), tu = cum.split(' ').filter(Boolean), web = $('thu').checked, xep = $('xep').value;
    var ds = DS.filter(function (x) {
      return (!muc || (muc === 'vn' ? x.vn : x.cat === muc)) && (!web || x.h);
    });
    // Ưu tiên đúng cả cụm; không có mới tìm rời từng chữ
    if (tu.length) {
      var dung = ds.filter(function (x) { return x[khoa].indexOf(cum) >= 0; });
      ds = dung.length ? dung : ds.filter(function (x) { return tu.every(function (t) { return x[khoa].indexOf(' ' + t) >= 0; }); });
    }
    ds.sort(function (a, b) {
      return xep === 'p' ? b.p.localeCompare(a.p) || b.s - a.s : xep === 's' ? b.s - a.s : b.q - a.q || b.s - a.s;
    });
    $('lv').innerHTML = LV.map(function (l) {
      return '<button type="button" data-k="' + l[0] + '" aria-pressed="' + (l[0] === muc) + '">' + esc(l[1]) + '<small>' + l[2] + '</small></button>';
    }).join('');
    $('ten-muc').textContent = tu.length ? 'Kết quả cho "' + $('q').value.trim() + '"' : muc === 'vn' ? 'Người Việt làm' : muc ? TEN[muc] : 'Xem thêm nhiều nữa';
    $('so').textContent = nf(ds.length) + ' công cụ';
    $('ds').innerHTML = ds.slice(0, gioiHan).map(the).join('');
    $('them').hidden = ds.length <= gioiHan;
    $('bo-loc').hidden = !muc && !tu.length && !web;
    $('trong').hidden = ds.length > 0;
    $('trong').textContent = 'Chưa thấy cái nào khớp. Bạn thử từ ngắn hơn xem, ví dụ "hóa đơn", "video" hay "PDF".';
    $('chon').hidden = tu.length > 0;
  }
  function lamLai() { gioiHan = BUOC; ve(); }
  function ghiDiaChi() { history.replaceState(null, '', muc ? '#nhom=' + muc : location.pathname + location.search); }
  function theoDiaChi() { var m = /^#nhom=([a-z]+)$/.exec(location.hash); muc = m ? m[1] : ''; if (xong && muc && !LV.some(function (l) { return l[0] === muc; })) muc = ''; lamLai(); }
  function toiKho() { $('kho').scrollIntoView(); }

  var hen;
  $('q').addEventListener('input', function () { clearTimeout(hen); hen = setTimeout(lamLai, 150); });
  $('tim').addEventListener('submit', function (e) { e.preventDefault(); clearTimeout(hen); muc = ''; ghiDiaChi(); lamLai(); $('q').blur(); toiKho(); });
  document.querySelector('.goi').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    $('q').value = b.getAttribute('data-q'); muc = ''; ghiDiaChi(); lamLai(); toiKho();
  });
  $('lv').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    muc = b.getAttribute('data-k'); ghiDiaChi(); lamLai();
    var n = $('lv').querySelector('[data-k="' + muc + '"]'); if (n) n.focus({ preventScroll: true });
    if (window.matchMedia('(max-width:820px)').matches) $('ten-muc').scrollIntoView();
  });
  $('xep').addEventListener('change', lamLai);
  $('thu').addEventListener('change', lamLai);
  $('them').addEventListener('click', function () { gioiHan += BUOC; ve(); });
  $('bo-loc').addEventListener('click', function () { muc = ''; $('q').value = ''; $('thu').checked = false; ghiDiaChi(); lamLai(); });
  $('xem-du').addEventListener('click', function () { document.querySelector('.luoi-chon').classList.add('du'); this.hidden = true; });
  $('den').addEventListener('click', function () {
    var v = r.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    r.setAttribute('data-theme', v);
    try { localStorage.setItem('pho-nen', v); } catch (e) {}
  });
  window.addEventListener('hashchange', function () { if (location.hash !== '#chon' && location.hash !== '#kho') theoDiaChi(); });

  var co = window.DU_LIEU ? Promise.resolve(window.DU_LIEU) : fetch('/vibe-code/du-lieu.json').then(function (a) { if (!a.ok) throw 0; return a.json(); });
  co.then(function (d) { nap(d); theoDiaChi(); if (/^#nhom=/.test(location.hash)) toiKho(); })
    .catch(function () { $('so').textContent = 'Danh sách chưa tải được. Bạn tải lại trang giúp mình nhé.'; });
})();
