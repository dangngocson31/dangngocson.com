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
  if (location.hash && !/^#(nhom=|kho$|chon$|cong-cu$)/.test(location.hash)) { location.replace('/tu-sach/' + location.hash); return; }

  var H = {
    '': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    vn: '<path d="m12 3 2.7 5.6 6.1.8-4.4 4.3 1 6.1L12 17l-5.4 2.8 1-6.1-4.4-4.3 6.1-.8z"/>',
    bds: '<path d="M4 21V5l8-2v18M12 9l8 2v10M2 21h20M8 8v.01M8 12v.01M8 16v.01"/>',
    field: '<path d="M14.5 6.5a4 4 0 0 0-5 5L3 18l3 3 6.5-6.5a4 4 0 0 0 5-5L15 12l-3-3z"/>',
    crm: '<path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-5.7A8 8 0 1 1 21 12z"/>',
    fin: '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M16 15h2"/>',
    auto: '<path d="M13 2 4 14h6l-1 8 9-12h-6z"/>',
    dash: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    edu: '<path d="M2 9l10-5 10 5-10 5zM6 11v5c3 3 9 3 12 0v-5"/>',
    hr: '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M17 4a4 4 0 0 1 0 8M22 21c0-3-1.500-5-4-5.600"/>',
    life: '<path d="M3 11 12 3l9 8M5 10v11h14V10M10 21v-6h4v6"/>',
    fun: '<rect x="2" y="7" width="20" height="11" rx="5"/><path d="M7 11v4M5 13h4M16 12v.01M19 14v.01"/>',
    media: '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3z"/>',
    audio: '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    img: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 16-5-5L5 21"/>'
  };
  var hinh = function (k) { return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (H[k] || H['']) + '</svg>'; };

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
    $('s4').textContent = ngay(d.date);
    xong = true;
  }

  function the(x) {
    var p = x.id.split('/'), web = x.h ? (/^https?:\/\//i.test(x.h) ? x.h : 'https://' + x.h) : '';
    var moi = ' target="_blank" rel="noopener nofollow"';
    return '<article class="card" style="--h:' + (HUE[x.cat] || 0) + '"><div class="dau"><span class="chu-cai" aria-hidden="true">' + esc(p[1].charAt(0).toUpperCase()) + '</span><div><h3>' + esc(p[1]) + '</h3><span class="nhan">' + esc(TEN[x.cat] || 'Khác') + (x.vn ? ' · Người Việt làm' : '') + '</span></div></div>' +
      '<p class="mo-ta">' + esc(x.dv) + '</p>' +
      '<p class="meta"><span>★ ' + nf(x.s) + '</span><span>Cập nhật ' + ngay(x.p) + '</span>' + (x.r.indexOf('Không có license') >= 0 ? '<span>Chưa ghi giấy phép</span>' : '') + '</p>' +
      '<div class="nut-the">' + (web ? '<a class="open chinh" href="' + esc(web) + '"' + moi + ' aria-label="Dùng thử ' + esc(p[1]) + ' (mở thẻ mới)">Dùng thử</a>' : '') +
      '<a class="open" href="https://github.com/' + esc(x.id) + '"' + moi + ' aria-label="Xem thêm: ' + esc(p[1]) + ' (mở thẻ mới)">Xem thêm</a></div></article>';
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
      return '<button type="button" data-k="' + l[0] + '" aria-pressed="' + (l[0] === muc) + '" style="--h:' + (HUE[l[0]] || (l[0] === 'vn' ? 0 : 220)) + '"><span class="hinh">' + hinh(l[0]) + '</span><span class="ten">' + esc(l[1]) + '</span><small>' + l[2] + '</small></button>';
    }).join('');
    $('ten-muc').textContent = tu.length ? 'Kết quả cho "' + $('q').value.trim() + '"' + (muc ? ' trong ' + (muc === 'vn' ? 'Người Việt làm' : TEN[muc]) : '') : muc === 'vn' ? 'Người Việt làm' : muc ? TEN[muc] : 'Nổi bật trong kho';
    $('so').textContent = nf(ds.length) + ' công cụ';
    $('ds').innerHTML = ds.slice(0, gioiHan).map(the).join('');
    $('them').hidden = ds.length <= gioiHan;
    $('bo-loc').hidden = !muc && !tu.length && !web;
    $('trong').hidden = ds.length > 0;
    $('trong').textContent = 'Chưa thấy cái nào khớp. Bạn thử từ ngắn hơn xem, ví dụ "hóa đơn", "video" hay "PDF".';
    $('xoa-chu').hidden = !$('q').value;
    document.body.classList.toggle('dang-tim', !!tu.length);
  }
  function lamLai() { gioiHan = BUOC; ve(); }
  function ghiDiaChi() { history.replaceState(null, '', muc ? '#nhom=' + muc : location.pathname + location.search); }
  function theoDiaChi() { var m = /^#nhom=([a-z]+)$/.exec(location.hash); muc = m ? m[1] : ''; if (xong && muc && !LV.some(function (l) { return l[0] === muc; })) muc = ''; lamLai(); }
  function toiKho() { window.scrollTo(0, 0); }

  var hen;
  $('q').addEventListener('input', function () { clearTimeout(hen); hen = setTimeout(function () { lamLai(); if ($('q').value) toiKho(); }, 150); });
  $('xoa-chu').addEventListener('click', function () { $('q').value = ''; lamLai(); $('q').focus(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) { e.preventDefault(); $('q').focus(); }
  });
  $('tim').addEventListener('submit', function (e) { e.preventDefault(); clearTimeout(hen); muc = ''; ghiDiaChi(); lamLai(); $('q').blur(); toiKho(); });
  document.querySelector('.goi').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    $('q').value = b.getAttribute('data-q'); muc = ''; ghiDiaChi(); lamLai(); toiKho();
  });
  $('lv').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    muc = b.getAttribute('data-k'); ghiDiaChi(); lamLai();
    var n = $('lv').querySelector('[data-k="' + muc + '"]'); if (n) n.focus({ preventScroll: true });
    $('kho').scrollIntoView();
  });
  $('mo-lv').addEventListener('click', function () {
    var mo = $('lv').classList.toggle('du');
    this.setAttribute('aria-expanded', String(mo)); this.textContent = mo ? 'Thu gọn' : 'Xem thêm lĩnh vực';
  });
  $('xep').addEventListener('change', lamLai);
  $('thu').addEventListener('change', lamLai);
  $('them').addEventListener('click', function () { gioiHan += BUOC; ve(); });
  $('bo-loc').addEventListener('click', function () { muc = ''; $('q').value = ''; $('thu').checked = false; ghiDiaChi(); lamLai(); });
  $('den').addEventListener('click', function () {
    var v = r.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    r.setAttribute('data-theme', v);
    try { localStorage.setItem('pho-nen', v); } catch (e) {}
  });
  window.addEventListener('hashchange', function () { if (location.hash !== '#kho') theoDiaChi(); });

  var co = window.DU_LIEU ? Promise.resolve(window.DU_LIEU) : fetch('/vibe-code/du-lieu.json').then(function (a) { if (!a.ok) throw 0; return a.json(); });
  co.then(function (d) { nap(d); theoDiaChi(); if (/^#nhom=/.test(location.hash)) $('kho').scrollIntoView(); })
    .catch(function () { $('so').textContent = 'Danh sách chưa tải được. Mời bạn tải lại trang.'; });
})();
