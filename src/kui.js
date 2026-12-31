/* Công cụ đọc kháng sinh đồ từng bệnh nhân (trình duyệt). Ảnh xử lý ngay trên máy, không gửi đi, không lưu. Dùng KS.docPhieu, KS.ksd. */
(function () {
  const $ = s => document.querySelector(s);
  const root = $('#ktool'); if (!root) return;
  const K = KS.D.KSD;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const ket = {}, mic = {}, dong = {};
  let hienTatCa = false, worker = null, text = '';

  // ---------- lưới S/I/R ----------
  function veLuoi() {
    const vk = $('#k-vk').value, V = K.VK[vk];
    const co = Object.keys(ket).filter(k => ket[k]);
    let ds = hienTatCa ? Object.keys(K.THUOC) : [...new Set([...co, ...(V ? V.uu : []), ...(V && V.gram === '+' ? ['oxacillin', 'cefoxitin', 'penicillin', 'erythromycin', 'genta-hl'] : [])])];
    ds = ds.filter(k => K.THUOC[k]);
    if (V && !hienTatCa) ds = ds.filter(k => co.includes(k) || !(V.gram === '+' ? ['aztreonam', 'colistin', 'polymyxin-b', 'ceftazidime'] : ['oxacillin', 'vancomycin', 'teicoplanin', 'linezolid', 'daptomycin', 'clindamycin', 'rifampicin', 'cefoxitin', 'penicillin', 'erythromycin', 'genta-hl']).includes(k));
    ds.sort((a, b) => (co.includes(b) - co.includes(a)));
    $('#k-luoi').innerHTML = ds.length ? ds.map(k => `<div class="kr${dong[k] ? ' ocr' : ''}"><div><b>${esc(K.THUOC[k].ten)}</b>${mic[k] ? ` <span class="mic">MIC ${esc(mic[k])}</span>` : ''}${dong[k] ? `<small>Phiếu: ${esc(dong[k])}</small>` : ''}</div>
<div class="sir" data-k="${k}">${['S', 'I', 'R'].map(v => `<button type="button" data-v="${v}" class="${ket[k] === v ? 'on' : ''}">${v}</button>`).join('')}<button type="button" data-v="" class="x${!ket[k] ? ' on' : ''}" aria-label="Chưa làm">–</button></div></div>`).join('')
      : '<p class="hint">Chọn vi khuẩn hoặc chụp ảnh phiếu để hiện danh sách thuốc.</p>';
    $('#k-them').textContent = hienTatCa ? 'Chỉ hiện thuốc liên quan' : 'Hiện tất cả thuốc';
  }
  $('#k-luoi').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const k = b.parentElement.dataset.k; ket[k] = b.dataset.v || null;
    b.parentElement.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
  });
  $('#k-them').addEventListener('click', () => { hienTatCa = !hienTatCa; veLuoi(); });
  $('#k-vk').addEventListener('change', veLuoi);

  // ---------- đọc chữ ----------
  function apDung(t) {
    const r = KS.docPhieu(t);
    for (const k in ket) delete ket[k]; for (const k in mic) delete mic[k]; for (const k in dong) delete dong[k];
    let n = 0;
    for (const k in r.ket) { if (k.startsWith('_')) continue; ket[k] = r.ket[k].sir; mic[k] = r.ket[k].mic; dong[k] = r.ket[k].dong; n++; }
    if (r.vk) { $('#k-vk').value = r.vk; $('#k-loai').value = r.loai; }
    if (r.ket._mrsa) $('#k-loai').value = 'MRSA';
    veLuoi();
    const thieu = Object.keys(ket).filter(k => !ket[k]).length;
    $('#k-tt').innerHTML = n ? `Đọc được <b>${n}</b> thuốc${r.vk ? ', vi khuẩn <b>' + esc(K.VK[r.vk].ten) + '</b>' : ', <b>chưa nhận ra vi khuẩn: chọn ở mục 2</b>'}.${thieu ? ` <b>${thieu}</b> thuốc chưa đọc được S/I/R (ô “–”).` : ''} <b>Soát từng dòng với phiếu gốc</b> trước khi bấm Phân tích.`
      : 'Không nhận ra tên thuốc. Chụp lại thẳng, đủ sáng, cả bảng trong khung; hoặc bấm S/I/R trực tiếp ở mục 2.';
  }
  $('#k-doc').addEventListener('click', () => apDung($('#k-txt').value));

  function taiScript(src) { return new Promise((ok, loi) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = () => loi(new Error('Không tải được ' + src)); document.head.appendChild(s); }); }
  async function layWorker(bao) {
    if (worker) return worker;
    if (!window.Tesseract) await taiScript('ocr/tesseract.min.js');
    worker = await Tesseract.createWorker('eng', 1, { workerPath: 'ocr/worker.min.js', corePath: 'ocr/core', langPath: 'ocr', gzip: true,
      logger: m => { if (m.status && m.progress != null) bao((m.status.includes('recogn') ? 'Đang đọc chữ' : 'Đang chuẩn bị bộ đọc chữ') + ' ' + Math.round(m.progress * 100) + '%'); } });
    await worker.setParameters({ tessedit_pageseg_mode: '6', preserve_interword_spaces: '1' });
    return worker;
  }
  // Tiền xử lý: thu/phóng về ~2000 px, nhị phân hóa theo vùng (Sauvola), xóa đường kẻ bảng
  function tienXuLy(img) {
    const W0 = img.naturalWidth || img.width, H0 = img.naturalHeight || img.height;
    const k = Math.min(3, 2000 / Math.max(W0, 1)), W = Math.round(W0 * k), H = Math.round(H0 * k);
    const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d');
    x.imageSmoothingQuality = 'high'; x.drawImage(img, 0, 0, W, H);
    const d = x.getImageData(0, 0, W, H), p = d.data, g = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) g[i] = (p[4 * i] * 299 + p[4 * i + 1] * 587 + p[4 * i + 2] * 114) / 1000 | 0;
    const W1 = W + 1, I = new Float64Array(W1 * (H + 1)), I2 = new Float64Array(W1 * (H + 1));
    for (let y = 0; y < H; y++) { let s = 0, s2 = 0; for (let x2 = 0; x2 < W; x2++) { const v = g[y * W + x2]; s += v; s2 += v * v; I[(y + 1) * W1 + x2 + 1] = I[y * W1 + x2 + 1] + s; I2[(y + 1) * W1 + x2 + 1] = I2[y * W1 + x2 + 1] + s2; } }
    const r = Math.round(Math.max(15, W / 60)), b = new Uint8Array(W * H);
    for (let y = 0; y < H; y++) { const y0 = Math.max(0, y - r), y1 = Math.min(H, y + r + 1);
      for (let x2 = 0; x2 < W; x2++) { const x0 = Math.max(0, x2 - r), x1 = Math.min(W, x2 + r + 1), n = (y1 - y0) * (x1 - x0);
        const s = I[y1 * W1 + x1] - I[y0 * W1 + x1] - I[y1 * W1 + x0] + I[y0 * W1 + x0], s2 = I2[y1 * W1 + x1] - I2[y0 * W1 + x1] - I2[y1 * W1 + x0] + I2[y0 * W1 + x0];
        const m = s / n, sd = Math.sqrt(Math.max(0, s2 / n - m * m)); b[y * W + x2] = g[y * W + x2] < m * (1 + 0.2 * (sd / 128 - 1)) ? 1 : 0; } }
    const L = Math.round(W / 12), LV = Math.max(40, Math.round(H / 25));
    for (let y = 0; y < H; y++) { let s = -1; for (let x2 = 0; x2 <= W; x2++) { const on = x2 < W && b[y * W + x2] === 1; if (on && s < 0) s = x2; if (!on && s >= 0) { if (x2 - s > L) for (let q = s; q < x2; q++) b[y * W + q] = 2; s = -1; } } }
    for (let x2 = 0; x2 < W; x2++) { let s = -1; for (let y = 0; y <= H; y++) { const on = y < H && b[y * W + x2] >= 1; if (on && s < 0) s = y; if (!on && s >= 0) { if (y - s > LV) for (let q = s; q < y; q++) b[q * W + x2] = 2; s = -1; } } }
    for (let i = 0; i < W * H; i++) { const v = b[i] === 1 ? 0 : 255; p[4 * i] = p[4 * i + 1] = p[4 * i + 2] = v; p[4 * i + 3] = 255; }
    x.putImageData(d, 0, 0); return c;
  }
  async function docAnh(file) {
    if (!file) return;
    const tt = $('#k-tt'), bao = s => { tt.textContent = s; };
    const url = URL.createObjectURL(file);
    try {
      bao('Đang xử lý ảnh…');
      const img = new Image(); img.src = url; await img.decode();
      const c = tienXuLy(img);
      const w = await layWorker(bao);
      const r = await w.recognize(c);
      $('#k-txt').value = r.data.text; apDung(r.data.text);
      $('#k-xem').hidden = false; $('#k-xem').src = url;
    } catch (e) {
      tt.textContent = 'Không đọc được ảnh (' + e.message + '). Lần đầu cần có mạng để tải bộ đọc chữ. Có thể bấm S/I/R trực tiếp ở mục 2.';
      URL.revokeObjectURL(url);
    }
  }
  ['#k-cam', '#k-file'].forEach(id => $(id).addEventListener('change', e => { docAnh(e.target.files[0]); e.target.value = ''; }));

  // ---------- phân tích ----------
  const lieuTxt = x => { if (!x.lieu) return ''; const l = x.lieu; return (l.chot ? l.chot.lieu : l.lieu) + (l.tinh ? '. ' + l.tinh : '') + (l.muc ? ' (' + l.muc + ')' : ''); };
  function tinh() {
    const out = $('#k-out'), vk = $('#k-vk').value;
    if (!vk) { out.innerHTML = '<div class="card bad">Chọn vi khuẩn ở mục 2.</div>'; return; }
    if (!Object.values(ket).some(Boolean)) { out.innerHTML = '<div class="card bad">Chưa có kết quả S/I/R nào.</div>'; return; }
    const hd = $('#k-hd').checked;
    const inp = { vk, loai: $('#k-loai').value, ket: { ...ket }, mic: { ...mic }, o: $('#k-o').value, nang: $('#k-nang').checked, diUng: $('#k-du').value,
      mrsa: /mrsa/i.test($('#k-loai').value), trangThai: hd ? 'hd' : 'thuong', gioi: root.querySelector('input[name=kgioi]:checked').value,
      tuoi: +$('#k-tuoi').value, can: +$('#k-can').value, cao: +$('#k-cao').value, cr: +$('#k-cr').value, donVi: $('#k-dv').value };
    // Số đã gõ mà ngoài khoảng, sai đơn vị: báo, không ra liều
    const loi = [], co1 = id => $(id).value.trim() !== '';
    if (co1('#k-can') && !(inp.can >= 25 && inp.can <= 250)) loi.push('Cân nặng 25–250 kg.');
    if (co1('#k-cao') && !(inp.cao >= 120 && inp.cao <= 220)) loi.push('Chiều cao 120–220 cm.');
    if (!hd && co1('#k-tuoi') && !(inp.tuoi >= 18 && inp.tuoi <= 110)) loi.push('Tuổi 18–110.');
    if (!hd && co1('#k-cr')) { const e = KS.kiemCr(inp.cr, inp.donVi); if (e) loi.push(e); }
    if (loi.length) { text = ''; out.innerHTML = '<div class="card bad">' + loi.map(esc).join('<br>') + '</div>'; return; }
    if (!(inp.can > 0 && inp.cao > 0 && (hd || (inp.cr > 0 && inp.tuoi > 0)))) { delete inp.can; delete inp.cr; }
    let o; try { o = KS.ksd(inp); } catch (e) { out.innerHTML = '<div class="card bad">' + esc(e.message) + '</div>'; return; }
    const co = Object.entries({ mrsa: 'MRSA', mssa: 'MSSA', esbl: 'Nghi ESBL', cre: 'Kháng carbapenem', dtr: 'Pseudomonas khó điều trị', crab: 'CRAB', vre: 'VRE' }).filter(([k]) => o.co[k]).map(([, v]) => `<span class="tag">${v}</span>`).join(' ');
    const muc = x => `<li><b>${esc(x.ten)}</b> <span class="tag s">${x.sir}${x.suy ? ' (suy luận)' : ''}</span>${x.mic ? ' <span class="mic">MIC ' + esc(x.mic) + '</span>' : ''}${x.lieu ? '<br><span class="lk">' + esc(lieuTxt(x)) + '</span>' : ''}${x.ly && x.ly.length ? '<br><span class="small">' + esc(x.ly.join('; ')) + '</span>' : ''}</li>`;
    const nhom = {}; for (const x of o.khong) (nhom[x.ly] = nhom[x.ly] || []).push(x.ten);
    let h = `<div class="card"><h3>${esc(o.vk)}</h3><p class="small">${esc(o.o)}${o.nang ? ' · coi là nặng (chọn mức liều cao)' : ''}${o.than ? ` · CrCl ${Math.round(o.than.crcl)} mL/phút` : hd ? ' · lọc máu chu kỳ' : ''}</p>${co}</div>`;
    if (o.canhBao.length) h += `<div class="card bad"><h3>Cảnh báo</h3><ul>${o.canhBao.map(x => '<li>' + esc(x) + '</li>').join('')}</ul></div>`;
    h += o.de.length ? `<div class="card ok"><h3>Đề nghị (phổ hẹp, phù hợp ổ nhiễm)</h3><ol>${o.de.map(muc).join('')}</ol>${o.khac.length ? '<p class="small">Lựa chọn khác còn nhạy: ' + esc(o.khac.map(x => x.ten).join(', ')) + '</p>' : ''}</div>` : '';
    if (o.han.length) h += `<div class="card"><h3>Còn nhạy nhưng không ưu tiên</h3><ul>${o.han.map(muc).join('')}</ul></div>`;
    if (o.ghi.length) h += `<div class="card"><h3>Lưu ý</h3><ul>${o.ghi.map(x => '<li>' + esc(x) + '</li>').join('')}</ul></div>`;
    if (o.khong.length) h += `<div class="card"><h3>Không dùng</h3><ul>${Object.entries(nhom).map(([ly, ds]) => `<li><b>${esc(ds.join(', '))}</b>: ${esc(ly)}</li>`).join('')}</ul></div>`;
    if (o.chuaLam.length) h += `<p class="small">Phiếu chưa có: ${esc(o.chuaLam.join(', '))}. Cần thì hỏi phòng vi sinh làm thêm.</p>`;
    h += '<div class="box warn"><span class="lab">Công cụ hỗ trợ</span>Gợi ý dựa trên S/I/R anh đã soát, quy tắc EUCAST và IDSA 2026. Đối chiếu phiếu gốc, lâm sàng, phác đồ bệnh viện; ca đa kháng nên hội chẩn truyền nhiễm, dược lâm sàng.</div>';
    out.innerHTML = h;
    text = [o.vk + ' – ' + o.o, ...o.canhBao.map(x => '! ' + x), 'Đề nghị:', ...o.de.map(x => '- ' + x.ten + (x.lieu ? ': ' + lieuTxt(x) : '')),
      ...(o.han.length ? ['Còn nhạy, không ưu tiên: ' + o.han.map(x => x.ten).join(', ')] : []), ...o.ghi.map(x => '* ' + x)].join('\n');
    out.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  // đổi đầu vào sau khi phân tích: xóa kết quả cũ
  const xoaCu = () => { if ($('#k-out').innerHTML) $('#k-out').innerHTML = '<p class="hint">Đầu vào đã đổi. Bấm nút phân tích để tính lại.</p>'; text = ''; };
  root.addEventListener('input', xoaCu);
  $('#k-luoi').addEventListener('click', e => { if (e.target.closest('button')) xoaCu(); });
  $('#k-go').addEventListener('click', tinh);
  $('#k-cp').addEventListener('click', () => { if (text && navigator.clipboard) navigator.clipboard.writeText(text); });
  $('#k-xoa').addEventListener('click', () => {
    for (const o of [ket, mic, dong]) for (const k in o) delete o[k];
    root.querySelectorAll('input[type=number],input[data-so]').forEach(x => x.value = ''); $('#k-txt').value = ''; $('#k-loai').value = ''; $('#k-vk').value = '';
    $('#k-out').innerHTML = ''; $('#k-tt').textContent = ''; $('#k-xem').hidden = true; $('#k-xem').removeAttribute('src'); text = ''; veLuoi();
  });
  $('#k-hd').addEventListener('change', () => { $('#kw-cr').hidden = $('#k-hd').checked; });
  veLuoi();
})();
