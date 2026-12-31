/* Công cụ vancomycin chi tiết (trình duyệt). Dùng KS.VANCO và KS.than từ engine.js. */
(function () {
  const $ = s => document.querySelector(s);
  const root = $('#vtool'); if (!root) return;
  const V = KS.VANCO;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const f0 = x => Math.round(x).toLocaleString('vi-VN'), f1 = x => (Math.round(x * 10) / 10).toLocaleString('vi-VN');
  const val = id => $(id).value;
  // tab
  root.addEventListener('click', e => {
    const b = e.target.closest('[data-vtab]'); if (!b) return;
    root.querySelectorAll('[data-vtab]').forEach(x => x.setAttribute('aria-selected', x === b));
    root.querySelectorAll('.vpane').forEach(p => p.hidden = p.id !== b.dataset.vtab);
  });
  const veThan = () => { const hd = val('#v-tt') === 'hd', nhap = $('#v-nhapcrcl').checked;
    $('#vw-cr').hidden = hd || nhap; $('#vw-crcl').hidden = hd || !nhap; $('#vw-nhap').hidden = hd; };
  $('#v-tt').addEventListener('change', veThan); $('#v-nhapcrcl').addEventListener('change', veThan);
  const veMode = () => { const m = val('#h-mode'); root.querySelectorAll('[data-m]').forEach(x => x.hidden = !x.dataset.m.split(' ').includes(m)); };
  $('#h-mode').addEventListener('change', veMode);

  // giọt/phút = mL/giờ × số giọt/mL ÷ 60
  const giot = mlGio => { const h = +(($('#v-day') || {}).value || 20); return { gp: Math.round(mlGio * h / 60), h }; };
  const giotTxt = mlGio => { const g = giot(mlGio); return `<b>${g.gp} giọt/phút</b> (dây ${g.h} giọt/mL)`; };
  function phaTxt(dose, duong) {
    const p = V.vPha(dose, duong);
    return `${f0(dose)} mg: ${p.lo1g > 0 && dose % 1000 === 0 ? p.lo1g + ' lọ 1 g' : p.lo500 + ' lọ 500 mg'}, hoàn nguyên rồi pha vào <b>${p.the} mL</b> NaCl 0,9% hoặc G5% (${f1(p.nongDo)} mg/mL); truyền <b>${p.phut} phút</b> = <b>${f0(p.mlGio)} mL/giờ</b> (bơm tiêm điện, máy truyền) ≈ ${giotTxt(p.mlGio)} nếu truyền tay.`;
  }
  const GIAITHICH = `<details class="gt" open><summary>Các chỉ số trên nghĩa là gì?</summary><ul>
<li><b>AUC₂₄</b> (diện tích dưới đường cong nồng độ–thời gian trong 24 giờ, đơn vị mg·giờ/L): tổng lượng vancomycin cơ thể “tiếp xúc” trong một ngày, bằng tổng liều 24 giờ chia cho độ thanh thải. Đây là chỉ số dự báo hiệu quả và độc thận tốt nhất. <b>Đích 400–600</b>: dưới 400 dễ thất bại điều trị MRSA; trên 600 tăng nguy cơ tổn thương thận cấp.</li>
<li><b>Đỉnh (Cmax)</b>: nồng độ cao nhất, đo 1–2 giờ sau khi <b>truyền xong</b>. Không chỉnh liều theo đỉnh đơn độc; dùng cùng đáy để tính AUC của chính bệnh nhân.</li>
<li><b>Đáy (Cmin)</b>: nồng độ thấp nhất, lấy máu <b>ngay trước liều kế tiếp</b> (trong 30 phút). Đáy 10–15 mg/L thường tương ứng AUC 400–600; không còn nhắm đáy 15–20 vì tăng độc thận.</li>
<li><b>Bình nguyên (trạng thái ổn định)</b>: lúc lượng thuốc vào bằng lượng thải ra, nồng độ lặp lại giống nhau mỗi liều; đạt sau khoảng 4–5 lần thời gian bán thải. Đo nồng độ lúc này mới phản ánh đúng phác đồ.</li>
<li><b>Thời gian bán thải (t½)</b>: thời gian để nồng độ giảm một nửa. Thận càng kém, t½ càng dài, khoảng cách liều càng xa.</li>
<li><b>Độ thanh thải (CL)</b>: lượng máu được “làm sạch” thuốc mỗi giờ, phụ thuộc chủ yếu vào CrCl. <b>Thể tích phân bố (Vd)</b>: quyết định liều nạp, tính theo cân nặng.</li></ul></details>`;
  function benhNhan() {
    const i = { tuoi: +val('#v-tuoi'), gioi: root.querySelector('input[name=vgioi]:checked').value, can: +val('#v-can'), cao: +val('#v-cao'),
      trangThai: val('#v-tt'), cr: +val('#v-cr'), donVi: val('#v-dv'), nhiem: val('#v-nhiem'), cachTruyen: val('#v-ct'), duong: val('#v-duong') };
    const loi = [];
    if (!(i.can >= 25 && i.can <= 250)) loi.push('Cân nặng 25–250 kg.');
    if (!(i.cao >= 120 && i.cao <= 220)) loi.push('Chiều cao 120–220 cm.');
    if (i.trangThai !== 'hd') {
      if ($('#v-nhapcrcl').checked) { i.crcl = +val('#v-crcl'); if (!(i.crcl >= 1 && i.crcl <= 250)) loi.push('CrCl 1–250 mL/phút.'); }
      else {
        if (!(i.tuoi >= 18 && i.tuoi <= 110)) loi.push('Tuổi 18–110.');
        const e = KS.kiemCr(i.cr, i.donVi); if (e) loi.push(+i.cr > 0 ? e : 'Nhập creatinin (hoặc chọn nhập CrCl trực tiếp).');
        if (!loi.length) { const t = KS.than(i); i.crcl = t.crcl; i.t = t; }
      }
    }
    return { i, loi };
  }
  function khoiDau() {
    const { i, loi } = benhNhan(), out = $('#v-out1');
    if (loi.length) { out.innerHTML = '<div class="wa">' + loi.map(esc).join('<br>') + '</div>'; return; }
    const k = V.vKhoiDau(i);
    const p = k.pop;
    let h = '<div class="card"><h3>Ước tính động học (mô hình quần thể Matzke)</h3><div class="kv">';
    h += i.trangThai === 'hd' ? '<div><small>Thận</small><b>Lọc máu chu kỳ</b></div>' : `<div><small>CrCl dùng để tính</small><b>${f0(i.crcl)} mL/phút</b>${i.t ? '<small>Cockcroft-Gault, ' + esc(i.t.wcgTen) + '</small>' : '<small>nhập trực tiếp</small>'}</div>`;
    if (i.trangThai !== 'hd') h += `<div><small>Độ thanh thải vancomycin</small><b>${f1(p.cl)} L/giờ</b></div><div><small>Thể tích phân bố</small><b>${f0(p.vd)} L</b><small>${f1(p.vdkg)} L/kg</small></div><div><small>Thời gian bán thải</small><b>${f1(p.thalf)} giờ</b><small>bình nguyên sau ≈ ${f0(k.ssGio)} giờ</small></div>`;
    h += '</div>' + k.canhBao.map(x => '<div class="in">' + esc(x) + '</div>').join('') + GIAITHICH + '</div>';
    h += `<div class="rx"><div class="v">Liều nạp · ${k.napMgkg} mg/kg cân nặng thực, tối đa 3 g</div><div class="n">${f0(k.nap)} mg TM, cho ngay</div><div class="c">${phaTxt(k.nap, i.duong)}</div></div>`;
    if (k.hd) {
      h += `<div class="rx them"><div class="v">Duy trì · lọc máu chu kỳ</div><div class="n">${f0(k.duyTri.lo)}${k.duyTri.hi > k.duyTri.lo ? '–' + f0(k.duyTri.hi) : ''} mg sau mỗi buổi lọc</div><div class="c">${phaTxt(k.duyTri.lo, i.duong)}</div></div>`;
    } else if (k.ci) {
      const L = k.lienTuc, tui = V.vPha(L.ngay / 2, i.duong);
      h += `<div class="rx them"><div class="v">Duy trì · truyền liên tục (Css đích 20–25 mg/L)</div><div class="n">${f0(L.ngay)} mg/24 giờ = ${f1(L.mgGio)} mg/giờ</div>`;
      h += `<div class="c">Bắt đầu ngay sau khi truyền xong liều nạp. Chia 2 túi mỗi 12 giờ: mỗi túi ${f0(L.ngay / 2)} mg trong ${tui.the} mL, chạy <b>${f1(tui.the / 12)} mL/giờ</b> (≈ ${giotTxt(tui.the / 12)}). AUC dự đoán ≈ ${f0(L.aucDuDoan)} mg·h/L.</div></div>`;
    } else if (k.phacDo) {
      const d = k.phacDo;
      h += `<div class="rx them"><div class="v">Duy trì · truyền ngắt quãng, đích AUC 400–600</div><div class="n">${k.theoNongDo ? 'Theo nồng độ, không cho liều cố định' : f0(d.dose) + ' mg mỗi ' + d.tau + ' giờ'}</div>`;
      if (k.theoNongDo) h += `<div class="c">Đo nồng độ 24 giờ sau liều nạp; chỉ nhắc liều khi &lt; 15–20 mg/L. Tham khảo từ mô hình (không dùng làm y lệnh): ${f0(d.dose)} mg mỗi ${d.tau} giờ.</div></div>`;
      else {
      h += `<div class="m">Liều đầu duy trì: ${d.tau} giờ sau khi bắt đầu liều nạp. Dự đoán ở bình nguyên: AUC₂₄ ≈ ${f0(d.auc)}, đỉnh ≈ ${f1(d.cmax)}, đáy ≈ ${f1(d.cmin)} mg/L.</div><div class="c">${phaTxt(d.dose, i.duong)}</div>`;
      if (k.khac.length) h += '<details><summary>Phác đồ thay thế</summary><ul>' + k.khac.map(x => `<li>${f0(x.dose)} mg mỗi ${x.tau} giờ: AUC ≈ ${f0(x.auc)}, đáy ≈ ${f1(x.cmin)}</li>`).join('') + '</ul></details>';
      h += '</div>';
      }
    }
    h += `<div class="card"><h3>Lịch theo dõi</h3><ul><li><b>Nồng độ:</b> ${esc(k.mau)}</li>`;
    h += '<li><b>Creatinin:</b> trước khi bắt đầu, sau đó mỗi 24 giờ khi nặng hoặc dùng cùng thuốc độc thận, mỗi 48–72 giờ khi ổn định.</li>';
    h += '<li><b>Đổi liều:</b> đo lại khi đạt bình nguyên mới; creatinin tăng ≥ 0,3 mg/dL (27 µmol/L) hoặc ≥ 50%: đo nồng độ ngay.</li>';
    h += '<li><b>Ngừng:</b> cấy âm sau 48–72 giờ (viêm phổi: PCR mũi họng MRSA âm) hoặc đã có vi khuẩn nhạy beta-lactam (MSSA → cefazolin/oxacillin).</li>';
    h += '<li>Công thức máu mỗi tuần nếu dùng &gt; 7 ngày.</li></ul><p class="m">Nhập kết quả nồng độ ở thẻ “Hiệu chỉnh theo nồng độ”.</p></div>';
    out.innerHTML = h;
    // điền sẵn thẻ hiệu chỉnh
    if (k.phacDo && !k.theoNongDo) { $('#h-dose').value = k.phacDo.dose; $('#h-tau').value = k.phacDo.tau; $('#h-t2').value = k.phacDo.tau - 0.5; }
    if (k.ci) { $('#h-ngay').value = k.lienTuc.ngay; $('#h-mode').value = 'lt'; veMode(); }
    if (k.hd) { $('#h-hdlieu').value = k.duyTri.lo; $('#h-mode').value = 'hd'; veMode(); }
  }
  function hieuChinh() {
    const m = val('#h-mode'), out = $('#v-out2');
    const duong = val('#v-duong');
    let r, h = '';
    if (m === 'lt') {
      r = V.vLienTuc({ css: val('#h-css'), ngay: val('#h-ngay') });
      if (r.loi) { out.innerHTML = '<div class="wa">' + esc(r.loi) + '</div>'; return; }
      const tui = V.vPha(r.moi / 2, duong);
      h = `<div class="card"><h3>Kết quả</h3><div class="kv"><div><small>AUC₂₄ = 24 × Css</small><b>${f0(r.auc)}</b></div><div><small>Độ thanh thải</small><b>${f1(r.cl)} L/giờ</b></div></div><div class="${+val('#h-css') >= 20 && +val('#h-css') <= 25 ? 'in' : 'wa'}">${esc(r.ket)}</div>`;
      h += `<div class="rx"><div class="v">Liều ngày mới (Css đích 22,5)</div><div class="n">${f0(r.moi)} mg/24 giờ = ${f1(r.mgGio)} mg/giờ</div><div class="c">2 túi mỗi 12 giờ, mỗi túi ${f0(r.moi / 2)} mg trong ${tui.the} mL, chạy ${f1(tui.the / 12)} mL/giờ. Đo lại Css sau 24 giờ.</div></div></div>`;
      out.innerHTML = h; return;
    }
    if (m === 'hd') {
      r = V.vLocMau({ truoc: val('#h-truoc'), lieu: val('#h-hdlieu') });
      if (r.loi) { out.innerHTML = '<div class="wa">' + esc(r.loi) + '</div>'; return; }
      h = `<div class="card"><h3>Kết quả</h3><div class="${+val('#h-truoc') >= 15 && +val('#h-truoc') <= 20 ? 'in' : 'wa'}">${esc(r.ket)}</div>` + (r.moi ? `<div class="rx"><div class="v">Liều sau buổi lọc</div><div class="n">${f0(r.moi)} mg</div><div class="c">${phaTxt(r.moi, duong)}</div></div>` : '') + '<p class="m">Đo lại trước buổi lọc kế tiếp nếu đổi liều; ổn định thì mỗi tuần.</p></div>';
      out.innerHTML = h; return;
    }
    const inp = { dose: val('#h-dose'), tau: val('#h-tau'), c1: val('#h-c1'), t1: val('#h-t1'), c2: val('#h-c2'), t2: val('#h-t2'), muc: 500 };
    if (m === 'mot') {
      const b = benhNhan();
      if (b.i.trangThai === 'hd') { out.innerHTML = '<div class="wa">Bệnh nhân lọc máu chu kỳ: chọn loại mẫu “nồng độ trước lọc”.</div>'; return; }
      if (b.loi.length) { out.innerHTML = '<div class="wa">Cần thông tin bệnh nhân ở thẻ “Liều khởi đầu”:<br>' + b.loi.map(esc).join('<br>') + '</div>'; return; }
      inp.crcl = b.i.crcl; inp.can = b.i.can;
      r = V.vMotMau(inp);
    } else r = V.vHaiMau(inp);
    if (r.loi) { out.innerHTML = '<div class="wa">' + esc(r.loi) + '</div>'; return; }
    h = `<div class="card"><h3>Động học của chính bệnh nhân${r.uocTinh ? ' (ước tính từ 1 mẫu)' : ''}</h3><div class="kv">`;
    h += `<div><small>AUC₂₄</small><b>${f0(r.auc)}</b><small>đích 400–600 mg·h/L</small></div><div><small>Đỉnh / đáy (bình nguyên)</small><b>${f1(r.cmax)} / ${f1(r.cmin)}</b><small>mg/L</small></div><div><small>t½ · ke</small><b>${f1(r.thalf)} giờ</b><small>ke ${r.ke.toFixed(3).replace(".", ",")} /giờ</small></div><div><small>CL · Vd</small><b>${f1(r.cl)} L/giờ</b><small>Vd ${f0(r.vd)} L</small></div></div>`;
    h += `<div class="${r.auc >= 400 && r.auc <= 600 ? 'in' : 'wa'}">${esc(r.ket)}</div>${GIAITHICH}</div>`;
    if (r.deXuat.length) {
      h += '<div class="card"><h3>Phác đồ mới đề xuất (AUC đích 500)</h3>';
      r.deXuat.forEach((x, j) => { h += `<div class="rx${j ? ' them' : ''}"><div class="v">${j ? 'Thay thế' : 'Ưu tiên'}</div><div class="n">${f0(x.dose)} mg mỗi ${x.tau} giờ</div><div class="m">AUC ≈ ${f0(x.auc)}, đỉnh ≈ ${f1(x.cmax)}, đáy ≈ ${f1(x.cmin)} mg/L</div><div class="c">${phaTxt(x.dose, duong)}</div></div>`; });
      h += '<p class="m">Đổi khoảng cách liều: liều mới bắt đầu khi nồng độ dự đoán về mức đáy. AUC &gt; 800 hoặc creatinin đang tăng: bỏ 1 liều, đo lại. Đo lại 2 mẫu khi đạt bình nguyên với liều mới.</p></div>';
    }
    out.innerHTML = h;
  }
  // đổi đầu vào sau khi tính: xóa kết quả cũ (thẻ 2 dùng cả thông tin ở thẻ 1)
  root.addEventListener('input', e => { if (e.target.closest('#vp1')) $('#v-out1').innerHTML = ''; $('#v-out2').innerHTML = ''; });
  $('#v-go').addEventListener('click', khoiDau);
  $('#h-go').addEventListener('click', hieuChinh);
  // nhận dữ liệu từ công cụ lộ trình
  window.addEventListener('vanco-prefill', e => {
    const d = e.detail; if (!d) return;
    $('#v-tuoi').value = d.tuoi || ''; $('#v-can').value = d.can || ''; $('#v-cao').value = d.cao || ''; $('#v-cr').value = d.cr || '';
    $('#v-dv').value = d.donVi || 'umol'; $('#v-tt').value = d.trangThai || 'thuong';
    root.querySelector(`input[name=vgioi][value=${d.gioi === 'nu' ? 'nu' : 'nam'}]`).checked = true;
    $('#v-nhiem').value = d.nang ? 'nang' : 'vua'; veThan(); khoiDau();
  });
  veThan(); veMode();
})();
