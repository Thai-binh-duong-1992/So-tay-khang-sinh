/* Công cụ lập lịch kháng sinh 7 ngày cho bệnh nhân lọc máu chu kỳ (trình duyệt). Dùng KS.lichHD. */
(function () {
  const $ = s => document.querySelector(s);
  const root = $('#ltool'); if (!root) return;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const val = id => $(id).value;
  const pad = n => String(n).padStart(2, '0');
  // mặc định: hôm nay, giờ hiện tại
  const now = new Date();
  $('#l-homnay').value = String(now.getDay() === 0 ? 7 : now.getDay());
  $('#l-gionay').value = pad(now.getHours()) + ':' + pad(now.getMinutes());
  const datLich = v => { const m = { '246': [1, 3, 5], '357': [2, 4, 6] }[v]; if (m) root.querySelectorAll('#l-ngay input').forEach(x => x.checked = m.includes(+x.value)); };
  root.querySelectorAll('input[name=llich]').forEach(x => x.addEventListener('change', () => datLich(x.value)));
  root.querySelectorAll('#l-ngay input').forEach(x => x.addEventListener('change', () => { root.querySelector('input[name=llich][value=khac]').checked = true; }));
  datLich('246');
  const veThuoc = () => { $('#lw-thuoc').hidden = val('#l-hc') !== '_tu'; $('#lw-hc').hidden = val('#l-hc') === '_tu'; };
  $('#l-hc').addEventListener('change', veThuoc); veThuoc();
  const gio = s => { const [h, m] = String(s || '').split(':').map(Number); return h + (m || 0) / 60; };

  let text = '';
  function tinh() {
    const out = $('#l-out'), loi = [];
    const can = +val('#l-can'), cao = +val('#l-cao');
    if (!(can >= 25 && can <= 250)) loi.push('Cân nặng 25–250 kg.');
    if (!(cao >= 120 && cao <= 220)) loi.push('Chiều cao 120–220 cm.');
    const ngayLoc = [...root.querySelectorAll('#l-ngay input:checked')].map(x => +x.value);
    if (!ngayLoc.length) loi.push('Chọn ngày lọc.');
    const tu = val('#l-hc') === '_tu';
    const thuoc = tu ? [...root.querySelectorAll('#l-thuoc input:checked')].map(x => x.value) : null;
    if (tu && !thuoc.length) loi.push('Chọn ít nhất 1 kháng sinh.');
    if (!val('#l-gionay') || !val('#l-gioloc')) loi.push('Nhập giờ hiện tại và giờ bắt đầu lọc.');
    if (loi.length) { text = ''; out.innerHTML = '<div class="wa">' + loi.map(esc).join('<br>') + '</div>'; return; }
    const co = {}; root.querySelectorAll('#l-co input').forEach(x => co[x.value] = x.checked);
    const inp = { gioi: root.querySelector('input[name=lgioi]:checked').value, can, cao, tuoi: 60, ngayLoc, homNay: +val('#l-homnay'),
      gioNay: gio(val('#l-gionay')), gioLoc: gio(val('#l-gioloc')), dai: +val('#l-dai'), thuoc, hoiChung: tu ? null : val('#l-hc'),
      co, diUng: tu ? 'khong' : val('#l-du'), nang: tu ? $('#l-nang').checked : undefined };
    let o;
    try { o = KS.lichHD(inp); } catch (e) { out.innerHTML = '<div class="wa">' + esc(e.message) + '</div>'; return; }
    const d0 = new Date(); d0.setHours(0, 0, 0, 0);
    const dmy = k => { const x = new Date(d0.getTime() + k * 864e5); return pad(x.getDate()) + '/' + pad(x.getMonth() + 1); };
    const homNayThat = (now.getDay() === 0 ? 7 : now.getDay()) === inp.homNay;
    let h = `<div class="card"><h3>Lịch 7 ngày</h3><p class="m" style="margin:0 0 8px">${esc(o.nguon)}</p>`;
    text = 'LỊCH KHÁNG SINH 7 NGÀY (lọc máu chu kỳ)\n' + o.nguon + '\n';
    for (const n of o.ngay) {
      const nhan = n.thu + (homNayThat ? ' ' + dmy(n.d) : '') + (n.d === 0 ? ' (hôm nay)' : '');
      h += `<div class="ld${n.loc ? ' loc' : ''}"><div class="lh"><b>${esc(nhan)}</b>${n.loc ? `<span class="tag">LỌC ${n.loc.tu}–${n.loc.den}</span>` : '<span class="tag n">Không lọc</span>'}</div>`;
      text += '\n' + nhan + (n.loc ? ' – LỌC ' + n.loc.tu + '–' + n.loc.den : '') + '\n';
      if (!n.ev.length) h += '<p class="m" style="margin:4px 0">Không có liều.</p>';
      for (const e of n.ev) {
        h += `<div class="le ${e.loai}"><span class="lg">${e.gio}</span><span>${e.loai === 'mau' ? '<b>' + esc(e.ghi) + '</b>' : `<b>${esc(e.ten)}</b> ${esc(e.lieu)}${e.ghi ? ` <small>· ${esc(e.ghi)}</small>` : ''}`}</span></div>`;
        text += '  ' + e.gio + '  ' + (e.loai === 'mau' ? e.ghi : e.ten + ' ' + e.lieu + (e.ghi ? ' (' + e.ghi + ')' : '')) + '\n';
      }
      h += '</div>';
    }
    h += '</div><div class="card"><h3>Liều và cách pha từng thuốc</h3><p class="m">Truyền tay: giọt/phút = mL/giờ × số giọt/mL ÷ 60. Dây 20 giọt/mL: giọt/phút = mL/giờ ÷ 3 (ví dụ 100 mL trong 30 phút = 200 mL/giờ ≈ 67 giọt/phút).</p>';
    for (const x of o.thuoc) {
      h += `<div class="rx"><div class="n">${esc(x.ten)}${x.dc ? ' <span class="ck">ĐỐI CHIẾU</span>' : ''}</div><div class="d">${esc(x.cach)}</div>`;
      if (x.pha) h += `<ul style="margin:6px 0 0"><li><b>Dạng:</b> ${esc(x.pha.lo)}</li><li><b>Hoàn nguyên:</b> ${esc(x.pha.hn)}</li><li><b>Pha loãng:</b> ${esc(x.pha.pha)}</li><li><b>Thời gian truyền:</b> ${esc(x.pha.tg)}</li>${x.pha.kv ? `<li><b>Lưu ý:</b> ${esc(x.pha.kv)}</li>` : ''}</ul>`;
      if (x.tdp) h += `<div class="m" style="margin-top:6px"><b>Tác dụng phụ:</b> ${esc(x.tdp[0])}${x.tdp[1] ? '<br><b>Theo dõi:</b> ' + esc(x.tdp[1].replace(/\[\[[^\]]*\]\]/g, '')) : ''}</div>`;
      if (x.id === 'vancomycin') h += '<p class="m">Chi tiết liều theo nồng độ trước lọc: <a href="#vanco-1">công cụ vancomycin</a>.</p>';
      h += '</div>';
      text += '\n' + x.ten + ': ' + x.cach + (x.pha ? '. Pha: ' + x.pha.hn + '; ' + x.pha.pha + '; truyền ' + x.pha.tg : '');
    }
    h += '</div>';
    if (o.kq && o.kq.tuongTac.length) h += '<div class="card"><h3>Tương tác với thuốc tim mạch</h3>' + o.kq.tuongTac.map(x => `<div class="wa"><b>${esc(x.thuoc)} × ${esc(x.timMach)}</b><br>${esc(x.msg)}</div>`).join('') + '</div>';
    h += '<div class="card"><h3>Ghi chú</h3><ul>' + o.ghiChu.map(x => '<li>' + esc(x) + '</li>').join('') + '</ul><p class="disc">Gợi ý cho người lớn lọc máu 3 lần/tuần. Bác sĩ điều trị quyết định; đối chiếu dược lâm sàng và biệt dược tại khoa.</p></div>';
    out.innerHTML = h;
  }
  // đổi đầu vào sau khi lập lịch: xóa lịch cũ
  root.addEventListener('input', () => { if ($('#l-out').innerHTML) $('#l-out').innerHTML = ''; text = ''; });
  $('#l-go').addEventListener('click', tinh);
  $('#l-cp').addEventListener('click', () => { if (!text) tinh(); if (text && navigator.clipboard) navigator.clipboard.writeText(text).then(() => { $('#l-cp').textContent = 'Đã sao chép'; setTimeout(() => $('#l-cp').textContent = 'Sao chép lịch', 1500); }, () => {}); });
  $('#l-in').addEventListener('click', () => { if (!$('#l-out').innerHTML) tinh(); window.print(); });
  window.addEventListener('lich-prefill', e => {
    const d = e.detail || {};
    $('#l-can').value = d.can || ''; $('#l-cao').value = d.cao || '';
    root.querySelector(`input[name=lgioi][value=${d.gioi === 'nu' ? 'nu' : 'nam'}]`).checked = true;
    if (d.hoiChung) $('#l-hc').value = d.hoiChung;
    if (d.diUng) $('#l-du').value = d.diUng;
    if (d.co) root.querySelectorAll('#l-co input').forEach(x => x.checked = !!d.co[x.value]);
    $('#l-nang').checked = !!(d.co && d.co.nang);
    veThuoc();
  });
})();
