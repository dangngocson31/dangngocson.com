(function () {
  var r = document.documentElement, mot = function (s) { return document.querySelector(s); }, ds = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var hoi = new URLSearchParams(location.search);
  function doc(k) { try { return JSON.parse(localStorage.getItem(k)) || {}; } catch (e) { return {}; } }
  function ghi(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  // ---- Chữ và nền
  var toi = window.matchMedia && matchMedia('(prefers-color-scheme:dark)').matches;
  var cd = Object.assign({ nen: toi ? 'toi' : 'nga', co: 19, phong: 'thang', dong: '1.75', rong: '38', nghi: 'tat' }, doc('doc-cai-dat'));
  cd.co = Math.min(30, Math.max(15, parseInt(cd.co, 10) || 19));
  function ap() {
    r.setAttribute('data-nen', cd.nen); r.setAttribute('data-phong', cd.phong);
    r.style.setProperty('--co', cd.co + 'px'); r.style.setProperty('--dong', cd.dong); r.style.setProperty('--rong', cd.rong + 'rem');
    mot('#co').textContent = cd.co;
    ds('[data-k]').forEach(function (b) { b.setAttribute('aria-pressed', String(cd[b.getAttribute('data-k')]) === b.getAttribute('data-v')); });
    ghi('doc-cai-dat', cd); henNghi();
  }
  var hen = null, henCho = null;
  function henNghi() {
    if (henCho === cd.nghi) return;
    henCho = cd.nghi; clearTimeout(hen); mot('#nghi').hidden = true;
    if (cd.nghi === 'bat') hen = setTimeout(function () { mot('#nghi').hidden = false; }, 20 * 60 * 1000);
  }
  mot('#nghi-xong').onclick = function () { henCho = null; henNghi(); };
  ds('[data-k]').forEach(function (b) { b.onclick = function () { cd[b.getAttribute('data-k')] = b.getAttribute('data-v'); ap(); }; });
  mot('#nho').onclick = function () { cd.co = Math.max(15, cd.co - 1); ap(); };
  mot('#to').onclick = function () { cd.co = Math.min(30, cd.co + 1); ap(); };
  ap();

  // ---- Ba ngăn: mục lục, nghe, chữ và nền
  var nutNgan = [['#b-muc', '#muc'], ['#b-nghe', '#nghe'], ['#b-caidat', '#caidat']];
  function mo(id) {
    nutNgan.forEach(function (x) {
      var mo_ = x[1] === id && mot(x[1]).hidden;
      mot(x[1]).hidden = !mo_; mot(x[0]).setAttribute('aria-expanded', mo_);
    });
    r.style.setProperty('--cao', mot('.thanh').offsetHeight + 'px');
  }
  nutNgan.forEach(function (x) { mot(x[0]).onclick = function () { mo(x[1]); }; });
  // chạm ra ngoài hoặc bấm Esc thì đóng ngăn
  document.addEventListener('click', function (e) { if (!e.target.closest('.ngan, .thanh')) mo(null); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') mo(null); });

  // ---- Đọc to bằng giọng có sẵn trên máy
  var may = window.speechSynthesis, dangDoc = 0, nn = 'en';
  function ngung() {
    dangDoc = 0; if (may) may.cancel();
    mot('#doc-to').textContent = 'Đọc to chương này'; mot('#ngung-doc').hidden = true;
    ds('.dang-doc').forEach(function (x) { x.classList.remove('dang-doc'); });
  }
  function docTo() {
    if (dangDoc) return ngung();
    var giong = may.getVoices().filter(function (g) { return g.lang.toLowerCase().indexOf(nn) === 0; })[0];
    if (!giong && may.getVoices().length) { mot('#khong-giong').hidden = false; return; }
    var muc = ds('article p, article li, article h2, article h3').filter(function (x) { return !x.querySelector('p'); }), lan = dangDoc = Date.now(), i = 0;
    mot('#doc-to').textContent = 'Ngừng đọc'; mot('#ngung-doc').hidden = false; mo(null);
    (function tiep() {
      if (dangDoc !== lan) return;
      ds('.dang-doc').forEach(function (x) { x.classList.remove('dang-doc'); });
      var p = muc[i++];
      if (!p) return ngung();
      p.classList.add('dang-doc'); p.scrollIntoView({ block: 'center' });
      // cắt câu: nhiều trình duyệt tự ngắt khi đoạn quá dài
      var cau = p.textContent.match(/[^.!?;:]+[.!?;:]*/g) || [''], j = 0;
      (function noi() {
        if (dangDoc !== lan) return;
        if (j >= cau.length) return tiep();
        var u = new SpeechSynthesisUtterance(cau[j++]);
        u.lang = nn === 'vi' ? 'vi-VN' : 'en-US'; if (giong) u.voice = giong;
        u.onend = noi; u.onerror = ngung; may.speak(u);
      })();
    })();
  }
  mot('#ngung-doc').onclick = ngung;
  if (may) mot('#doc-to').onclick = docTo; else mot('#may-doc').hidden = true;
  window.addEventListener('pagehide', ngung);

  // ---- Sách
  function lay(u, kieu) { return fetch(u).then(function (t) { if (!t.ok) throw new Error(u); return t[kieu](); }); }
  function diaChi(c, n) { return '?s=' + encodeURIComponent(sach.id) + '&c=' + c + (n === 'vi' ? '&n=vi' : ''); }
  var sach, ml, c;
  lay('/tu-sach/sach/danh-muc.json', 'json').then(function (dm) {
    sach = dm.filter(function (x) { return x.id === hoi.get('s'); })[0];
    if (!sach) throw new Error('không có sách');
    return lay('/tu-sach/sach/' + sach.id + '/muc-luc.json', 'json');
  }).then(function (m) {
    ml = m;
    var nho = doc('doc-vi-tri')[hoi.get('s')];
    c = parseInt(hoi.get('c'), 10) || parseInt(nho && nho.c, 10) || (hoi.get('n') === 'en' ? 1 : sach.vi[0]) || 1;
    c = Math.min(Math.max(c, 1), ml.length);
    nn = sach.vi.indexOf(c) >= 0 && hoi.get('n') !== 'en' && (hoi.get('n') === 'vi' || !hoi.get('c')) ? 'vi' : 'en';
    ngheSach();
    mot('#muc ol').innerHTML = '';
    ml.forEach(function (x, i) {
      var li = document.createElement('li'), a = document.createElement('a');
      a.href = diaChi(i + 1, sach.vi.indexOf(i + 1) >= 0 ? 'vi' : 'en'); a.lang = 'en';
      a.textContent = x.t + (sach.vi.indexOf(i + 1) >= 0 ? ' (có tiếng Việt)' : '');
      if (i + 1 === c) a.setAttribute('aria-current', 'page');
      a.onclick = function () { luu(i + 1); };
      li.appendChild(a); mot('#muc ol').appendChild(li);
    });
    return chuong();
  }).then(function () {
    if (hoi.get('nghe')) mo('#nghe');
  }).catch(function () {
    mot('h1').textContent = 'Chưa mở được sách này';
    mot('article').textContent = 'Bạn về Kho sách chọn lại, hoặc tải lại trang khi có mạng.';
  });

  // Chỗ đang đọc dở chỉ đổi khi người đọc chuyển chương hoặc thực sự đọc tiếp,
  // mở thử một chương từ trang chủ thì không ghi đè
  function luu(so) { var vt = doc('doc-vi-tri'); vt[sach.id] = { c: so }; ghi('doc-vi-tri', vt); }
  window.addEventListener('scroll', function () { if (sach && ml && window.scrollY > 800 && (doc('doc-vi-tri')[sach.id] || {}).c !== c) luu(c); }, { passive: true });
  ['#truoc', '#sau'].forEach(function (s) { mot(s).onclick = function () { luu(c + (s === '#sau' ? 1 : -1)); }; });

  function chuong() {
    ngung(); mot('#khong-giong').hidden = true;
    return lay('/tu-sach/sach/' + sach.id + '/' + (nn === 'vi' ? 'vi-' : '') + c + '.html', 'text').then(function (h) {
      mot('article').innerHTML = h; mot('article').lang = nn;
      document.title = sach.ten + ': ' + ml[c - 1].t;
      mot('.dau-sach').textContent = sach.ten + ' · ' + sach.tg;
      mot('h1').textContent = ml[c - 1].t; mot('h1').lang = 'en';
      var coVi = sach.vi.indexOf(c) >= 0, ghiChu = mot('.ghi');
      mot('.chuyen').hidden = !coVi;
      ds('[data-n]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-n') === nn); });
      ghiChu.hidden = false;
      if (nn === 'vi') ghiChu.textContent = 'Bản dịch máy phần mở đầu chương. Đọc trọn chương ở bản tiếng Anh.';
      else if (sach.vi.length && !coVi) {
        ghiChu.textContent = 'Chương này chưa có tiếng Việt. ';
        var a = document.createElement('a'); a.href = diaChi(sach.vi[0], 'vi'); a.textContent = 'Xem chương đã dịch'; ghiChu.appendChild(a);
      } else ghiChu.hidden = true;
      [['#truoc', c - 1], ['#sau', c + 1]].forEach(function (x) {
        var a = mot(x[0]); a.hidden = x[1] < 1 || x[1] > ml.length;
        if (!a.hidden) a.href = diaChi(x[1], sach.vi.indexOf(x[1]) >= 0 && nn === 'vi' ? 'vi' : 'en');
      });
      var ng = mot('.nguon'), a2 = document.createElement('a');
      ng.textContent = 'Sách đã hết bản quyền. Toàn văn lấy từ '; a2.href = 'https://' + sach.nguon; a2.textContent = sach.nguon; ng.appendChild(a2);
      if (!doc('doc-vi-tri')[sach.id]) luu(c);
    });
  }
  ds('[data-n]').forEach(function (b) {
    b.onclick = function () { nn = b.getAttribute('data-n'); history.replaceState(null, '', diaChi(c, nn)); chuong(); };
  });

  // Trình phát của Internet Archive chỉ tải khi người đọc bấm
  function ngheSach() {
    if (!sach.nghe.length) return;
    mot('#sach-noi').hidden = false;
    sach.nghe.forEach(function (ma, i) {
      var b = document.createElement('button'); b.type = 'button';
      b.textContent = sach.nghe.length > 1 ? 'Phần ' + (i + 1) : 'Mở sách nói';
      b.onclick = function () {
        ngung();
        var f = document.createElement('iframe');
        f.src = 'https://archive.org/embed/' + encodeURIComponent(ma) + '?playlist=1';
        f.title = 'Sách nói: ' + sach.goc; f.allow = 'autoplay';
        mot('#khung').innerHTML = ''; mot('#khung').appendChild(f);
      };
      mot('#tap').appendChild(b);
    });
  }
})();
