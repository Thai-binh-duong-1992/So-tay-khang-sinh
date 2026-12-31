/* Giao diện công cụ tính lộ trình (trình duyệt). Dùng window.KS từ engine.js. */
(function () {
  const $ = s => document.querySelector(s), D = KSDATA, RN = KSRN;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const refs = s => String(s).replace(/\[\[([\w,]+)\]\]/g, (m, g) => '<sup>' + g.split(',').filter(k => RN[k]).map(k => `<a href="#ref-${RN[k]}">${RN[k]}</a>`).join(',') + '</sup>');
  const f1 = x => (Math.round(x * 10) / 10).toLocaleString('vi-VN');
  const f0 = x => Math.round(x).toLocaleString('vi-VN');
  const form = $('#tool'); if (!form) return;
  function veCo() {
    const s = D.SYN.find(x => x.id === $('#t-hc').value);
    const cu = {}; document.querySelectorAll('#t-co input').forEach(i => cu[i.value] = i.checked);
    $('#t-co').innerHTML = (s.co || []).map(k => `<label class="ck"><input type="checkbox" value="${k}"${cu[k] ? ' checked' : ''}>${esc(D.CO[k])}</label>`).join('');
  }
  function veThan() {
    const hd = $('#t-tt').value === 'hd';
    $('#w-cr').hidden = hd; $('#w-od').hidden = hd; $('#h-hd').hidden = !hd;
  }
  function doc() {
    const co = {}; document.querySelectorAll('#t-co input').forEach(i => co[i.value] = i.checked);
    return {
      tuoi: $('#t-tuoi').value, gioi: form.querySelector('input[name=gioi]:checked').value, can: $('#t-can').value, cao: $('#t-cao').value,
      trangThai: $('#t-tt').value, cr: $('#t-cr').value, donVi: $('#t-dv').value, khongOnDinh: $('#t-od').checked,
      hoiChung: $('#t-hc').value, co, diUng: $('#t-du').value, qtc: $('#t-qtc').value,
      timMach: [...document.querySelectorAll('#t-tm input:checked')].map(i => i.value)
    };
  }
  function kiem(i) {
    const loi = [];
    if (!(i.tuoi >= 18 && i.tuoi <= 110)) loi.push('Tuổi từ 18 đến 110.');
    if (!(i.can >= 25 && i.can <= 250)) loi.push('Cân nặng từ 25 đến 250 kg.');
    if (!(i.cao >= 120 && i.cao <= 220)) loi.push('Chiều cao từ 120 đến 220 cm.');
    if (i.trangThai !== 'hd') {
      const e = KS.kiemCr(i.cr, i.donVi); if (e) loi.push(e);
    }
    if (i.qtc !== '' && !(i.qtc >= 250 && i.qtc <= 800)) loi.push('QTc tính bằng ms, từ 250 đến 800 (0,44 giây thì gõ 440); không có thì để trống.');
    return loi;
  }
  let lastText = '';
  function tinh() {
    const i = doc();
    const loi = kiem(i), out = $('#t-out');
    if (loi.length) { lastText = ''; out.innerHTML = '<div class="wa"><b>Cần bổ sung:</b><ul>' + loi.map(x => '<li>' + esc(x) + '</li>').join('') + '</ul></div>'; return; }
    const r = KS.loTrinh(i), t = r.than;
    let h = '<div class="card"><h3>Chức năng thận và cân nặng</h3><div class="kv">';
    h += `<div><small>BMI</small><b>${f1(t.bmi)}</b><small>kg/m²</small></div><div><small>Cân nặng lý tưởng</small><b>${f1(t.ibw)} kg</b><small>diện tích da ${f1(t.bsa)} m²</small></div>`;
    if (!r.hd) h += `<div><small>CrCl Cockcroft-Gault</small><b>${f0(t.crcl)} mL/phút</b><small>dùng ${esc(t.wcgTen)} ${f1(t.wcg)} kg</small></div><div><small>eGFR CKD-EPI 2021</small><b>${f0(t.egfr)}</b><small>mL/phút/1,73 m² · tuyệt đối ${f0(t.egfrAbs)} mL/phút</small></div>`;
    else h += '<div><small>Thận</small><b>Lọc máu chu kỳ</b><small>liều theo lọc máu</small></div>';
    h += '</div>' + (r.hd ? '' : '<p class="m" style="font-size:13px;color:var(--mut);margin:8px 0 0">Liều bên dưới chỉnh theo CrCl Cockcroft-Gault.</p>');
    h += r.canhBao.map(x => '<div class="in">' + esc(x) + '</div>').join('') + '</div>';
    h += `<div class="card"><h3>${esc(r.syn.ten)}</h3><p style="margin:0 0 6px;color:var(--mut);font-size:14px">${esc(r.nguon)}${r.syn.dc ? ' · <span class="ck">ĐỐI CHIẾU</span>' : ''}</p>`;
    for (const x of r.ra) {
      const c = x.chon;
      h += `<div class="rx${x.them ? ' them' : ''}"><div class="v">${x.them ? 'Thêm · ' : ''}${esc(x.vai)}</div><div class="n">${esc(c.ten)} <span class="m">(${esc(c.duong)})</span></div>`;
      h += c.chot ? `<div class="d">${esc(c.chot.lieu)}</div><div class="m">${esc(c.muc)} · ${esc(c.chot.ghi)}</div>` : `<div class="d">${esc(c.lieu)}</div><div class="m">${esc(c.muc)}</div>`;
      if (c.tinh) h += `<div class="c">→ ${esc(c.tinh)}</div>`;
      if (x.ghi) h += `<div class="m">${esc(x.ghi)}</div>`;
      if (x.khac.length || x.loai.length) {
        h += '<details><summary>Lựa chọn khác' + (x.loai.length ? ' và thuốc đã loại' : '') + '</summary><ul>';
        h += x.khac.map(k => `<li><b>${esc(k.ten)}</b>: ${esc(k.lieu)}${k.tinh ? ' → ' + esc(k.tinh) : ''}</li>`).join('');
        h += x.loai.map(k => `<li>Đã loại <b>${esc(k.ten)}</b>: ${esc(k.ly)}</li>`).join('');
        h += '</ul></details>';
      }
      h += '</div>';
    }
    h += '</div>';
    if (r.hd) h += '<div class="card"><h3>Bệnh nhân lọc máu chu kỳ</h3><p style="margin:0 0 8px">Xếp giờ cho từng liều theo lịch chạy thận trong 7 ngày, kèm cách pha.</p><button class="gotool" id="t-lich" type="button">Lập lịch 7 ngày theo lịch lọc →</button></div>';
    if (r.ra.some(x => x.chon.id === 'vancomycin')) h += '<div class="card"><h3>Có vancomycin trong phác đồ</h3><p style="margin:0 0 8px">Tính liều nạp, liều duy trì theo AUC, cách pha và lịch đo nồng độ cho bệnh nhân này.</p><button class="gotool" id="t-vanco" type="button">Tính chi tiết vancomycin →</button></div>';
    if (r.hdGhi.length) h += '<div class="card"><h3>Lọc máu chu kỳ: thời điểm cho thuốc</h3><ul>' + r.hdGhi.map(x => '<li>' + esc(x) + '</li>').join('') + '</ul></div>';
    if (r.tuongTac.length) h += '<div class="card"><h3>Tương tác với thuốc tim mạch</h3>' + r.tuongTac.map(x => `<div class="wa"><b>${esc(x.thuoc)} × ${esc(x.timMach)}</b><br>${esc(x.msg)}</div>`).join('') + '</div>';
    if (r.tdp && r.tdp.length) h += '<div class="card"><h3>Tác dụng phụ cần theo dõi</h3>' + r.tdp.map(x => `<div class="rx them"><div class="n" style="font-size:16px">${esc(x.ten)}${x.tg ? ` <span class="m">· truyền ${esc(x.tg)}</span>` : ''}</div><div class="c">${refs(esc(x.tdp))}</div>${x.theo ? `<div class="m"><b>Theo dõi:</b> ${refs(esc(x.theo))}</div>` : ''}</div>`).join('') + '<p style="font-size:14px"><a href="#tdp-1">Bảng tác dụng phụ đầy đủ →</a></p></div>';
    h += '<div class="card"><h3>Thời gian và theo dõi</h3><p style="margin:0 0 6px"><b>Thời gian:</b> ' + esc(r.syn.tg) + '</p><ul>' + r.theoDoi.map(x => '<li>' + esc(x) + '</li>').join('') + '</ul></div>';
    h += '<div class="card"><h3>Lưu ý theo hội chứng</h3><ul>' + r.syn.ghi.map(x => '<li>' + refs(x) + '</li>').join('') + '</ul>' + (r.syn.cb ? '<div class="wa">' + esc(r.syn.cb) + '</div>' : '') + `<p style="font-size:14px"><a href="#${r.syn.id}">Xem trang đầy đủ của hội chứng →</a> · Nguồn: ${refs('[[' + r.syn.ref.join(',') + ']]')}</p></div>`;
    h += '<p class="disc">Công cụ hỗ trợ, không thay thế quyết định của bác sĩ điều trị. Đối chiếu kháng sinh đồ, phác đồ và danh mục thuốc của bệnh viện; đánh giá lại sau 48–72 giờ.</p>';
    out.innerHTML = h;
    // văn bản để chép vào bệnh án
    const L = [];
    L.push(`Lộ trình kháng sinh: ${r.syn.ten}`);
    L.push(r.hd ? 'Thận: lọc máu chu kỳ.' : `CrCl (Cockcroft-Gault) ${f0(t.crcl)} mL/phút; eGFR CKD-EPI 2021 ${f0(t.egfr)} mL/phút/1,73 m².`);
    for (const x of r.ra) L.push(`- ${x.vai}: ${x.chon.ten}: ${x.chon.lieu}${x.chon.tinh ? ' (' + x.chon.tinh + ')' : ''}`);
    L.push('Thời gian: ' + r.syn.tg);
    r.tuongTac.forEach(x => L.push(`Tương tác: ${x.thuoc} × ${x.timMach}: ${x.msg}`));
    L.push('Đánh giá lại sau 48–72 giờ theo kết quả cấy.');
    lastText = L.join('\n');
  }
  $('#t-hc').addEventListener('change', () => { veCo(); if ($('#t-out').innerHTML) tinh(); });
  $('#t-tt').addEventListener('change', veThan);
  $('#t-go').addEventListener('click', () => { tinh(); $('#t-out').scrollIntoView({ behavior: 'smooth', block: 'start' }); });
  form.addEventListener('change', e => { if (e.target.id !== 't-hc' && $('#t-out').innerHTML) tinh(); });
  $('#t-cp').addEventListener('click', () => {
    if (!lastText) tinh();
    if (!lastText) return;
    const b = $('#t-cp'), ok = () => { b.textContent = 'Đã sao chép'; setTimeout(() => b.textContent = 'Sao chép kết quả', 1500); };
    if (navigator.clipboard) navigator.clipboard.writeText(lastText).then(ok, () => {}); else ok();
  });
  $('#t-rs').addEventListener('click', () => { form.reset(); $('#t-out').innerHTML = ''; lastText = ''; veCo(); veThan(); });
  document.addEventListener('click', e => {
    if (e.target.closest('#t-lich')) {
      const i = doc();
      location.hash = '#d-lich';
      setTimeout(() => window.dispatchEvent(new CustomEvent('lich-prefill', { detail: { gioi: i.gioi, can: i.can, cao: i.cao, hoiChung: i.hoiChung, diUng: i.diUng, co: i.co } })), 50);
      return;
    }
    if (e.target.closest('#t-vanco')) {
      const i = doc();
      location.hash = '#vanco-1';
      setTimeout(() => window.dispatchEvent(new CustomEvent('vanco-prefill', { detail: { tuoi: i.tuoi, gioi: i.gioi, can: i.can, cao: i.cao, cr: i.cr, donVi: i.donVi, trangThai: i.trangThai, nang: KS.VANCO.vNhiem(i.hoiChung, i.co && i.co.nang) === 'nang' } })), 50);
      return;
    }
    const b = e.target.closest('.gotool'); if (!b || !b.dataset.hc) return;
    $('#t-hc').value = b.dataset.hc; veCo(); location.hash = '#cong-cu';
  });
  veCo();
  veThan();
})();
