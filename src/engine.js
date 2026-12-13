/* Bộ máy tính lộ trình kháng sinh. Dùng chung cho trình duyệt (window.KS) và Node (kiểm thử).
   Dữ liệu (DRUGS, SYN, TUONG_TAC...) sinh từ data.py + syn.py, không gõ tay ở đây. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory;
  else root.KS = factory(root.KSDATA);
})(typeof self !== 'undefined' ? self : this, function (D) {
  'use strict';
  const r = (x, step) => Math.round(x / step) * step;
  const f1 = x => (Math.round(x * 10) / 10).toLocaleString('vi-VN');
  const f0 = x => Math.round(x).toLocaleString('vi-VN');

  // ---------- 1. Chức năng thận ----------
  function than(i) {
    const out = { canhBao: [] };
    const nam = i.gioi === 'nam';
    const can = +i.can, cao = +i.cao, tuoi = +i.tuoi;
    out.ibw = (nam ? 50 : 45.5) + 0.91 * (cao - 152.4);
    out.bmi = can / Math.pow(cao / 100, 2);
    out.bsa = Math.sqrt(cao * can / 3600);
    out.adj = out.ibw + 0.4 * (can - out.ibw);
    if (can < out.ibw) { out.wcg = can; out.wcgTen = 'cân nặng thực (thấp hơn cân nặng lý tưởng)'; }
    else if (can > 1.2 * out.ibw) { out.wcg = out.adj; out.wcgTen = 'cân nặng hiệu chỉnh (thực > 120% lý tưởng)'; }
    else { out.wcg = out.ibw; out.wcgTen = 'cân nặng lý tưởng'; }
    out.wam = out.wcg; // cân nặng tính liều aminoglycoside: cùng quy tắc
    if (i.trangThai === 'hd') { out.crcl = null; out.egfr = null; return out; }
    let cr = +i.cr;
    out.crMg = i.donVi === 'mgdl' ? cr : cr / 88.4;
    out.crUmol = i.donVi === 'mgdl' ? cr * 88.4 : cr;
    out.crcl = (140 - tuoi) * out.wcg / (72 * out.crMg) * (nam ? 1 : 0.85);
    const k = nam ? 0.9 : 0.7, a = nam ? -0.302 : -0.241, s = out.crMg / k;
    out.egfr = 142 * Math.pow(Math.min(s, 1), a) * Math.pow(Math.max(s, 1), -1.2) * Math.pow(0.9938, tuoi) * (nam ? 1 : 1.012);
    out.egfrAbs = out.egfr * out.bsa / 1.73;
    if (i.khongOnDinh) out.canhBao.push('Creatinin đang thay đổi (tổn thương thận cấp hoặc đang hồi phục): Cockcroft-Gault và CKD-EPI đều không chính xác. Liều đầu cho đủ; từ liều sau chỉnh theo diễn tiến creatinin và nước tiểu, đo lại mỗi 24 giờ.');
    if (out.crMg < 0.7 && tuoi >= 65) out.canhBao.push('Creatinin thấp ở người cao tuổi (khối cơ ít): CrCl có thể bị ước tính quá cao.');
    if (out.bmi >= 40) out.canhBao.push('BMI ≥ 40: CrCl theo cân nặng hiệu chỉnh vẫn có thể sai lệch; ưu tiên đo nồng độ thuốc khi có thể.');
    if (out.bmi < 18.5) out.canhBao.push('BMI < 18,5 (suy kiệt): creatinin thấp do ít cơ, chức năng thận thật có thể kém hơn ước tính.');
    if (Math.abs(out.crcl - out.egfrAbs) / out.egfrAbs > 0.3) out.canhBao.push('CrCl và eGFR tuyệt đối chênh > 30% ở mức có ý nghĩa: với thuốc phạm vi điều trị hẹp, chọn giá trị phù hợp lâm sàng và theo dõi nồng độ.');
    return out;
  }

  // ---------- 2. Liều một thuốc ----------
  function mucCrcl(d, crcl) {
    for (const b of d.bac) if (crcl >= b[0]) return b;
    return d.bac[d.bac.length - 1];
  }
  function lieu(id, t, hd) {
    const d = D.DRUGS[id];
    const o = { id, ten: d.ten, duong: d.duong };
    if (hd) { o.muc = 'Lọc máu chu kỳ'; o.lieu = d.hd; }
    else { const b = mucCrcl(d, t.crcl); o.muc = 'CrCl ' + b[1]; o.lieu = b[2]; o.bac = b; }
    if (d.tinh && CALC[d.tinh]) o.tinh = CALC[d.tinh](t, hd, o.bac);
    return o;
  }
  const CALC = {
    vanco(t, hd, b) {
      const w = t.can, nap = Math.min(3000, r(25 * w, 250));
      if (hd) { const lo = Math.max(500, r(7.5 * w, 250)), hi = Math.min(1500, Math.ceil(10 * w / 250) * 250);
        return `Cân nặng thực ${f0(w)} kg: nạp ${f0(nap)} mg; duy trì ${f0(lo)}${hi > lo ? '–' + f0(hi) : ''} mg sau mỗi lần lọc. Nồng độ trước lọc mục tiêu 15–20 mg/L.`; }
      const m = Math.min(2000, r(15 * w, 250));
      const kc = b[0] >= 90 ? 'mỗi 12 giờ (mỗi 8 giờ nếu bệnh nặng, người trẻ)' : b[0] >= 50 ? 'mỗi 12 giờ' : b[0] >= 20 ? 'mỗi 24 giờ' : null;
      return `Cân nặng thực ${f0(w)} kg: nạp ${f0(nap)} mg (25 mg/kg, tối đa 3 g)` + (kc ? `; duy trì ${f0(m)} mg ${kc}.` : '; không cho liều duy trì cố định, đo nồng độ sau 24 giờ và nhắc lại khi < 15–20 mg/L.') + ' Chỉnh theo AUC 400–600 (Bayes) hoặc nồng độ đáy.';
    },
    genta(t, hd, b) {
      const w = t.wam;
      if (hd) return `Cân nặng tính liều ${f0(w)} kg: nạp ${f0(r(2 * w, 10))} mg; duy trì ${f0(r(1 * w, 10))}–${f0(r(1.5 * w, 10))} mg sau mỗi lần lọc. Đo nồng độ trước lọc.`;
      if (b[0] < 20) return `Cân nặng tính liều ${f0(w)} kg: tránh dùng; nếu bắt buộc ${f0(r(2 * w, 10))} mg rồi nhắc lại theo nồng độ.`;
      const kc = b[0] >= 60 ? 24 : b[0] >= 40 ? 36 : 48;
      return `Cân nặng tính liều ${f0(w)} kg: ${f0(r(5 * w, 10))} mg (5 mg/kg) đến ${f0(r(7 * w, 10))} mg (7 mg/kg) mỗi ${kc} giờ. Đo nồng độ theo toán đồ Hartford hoặc nồng độ đáy < 1 mg/L.`;
    },
    gentaie(t, hd, b) {
      const w = t.wam;
      if (hd) return `Cân nặng tính liều ${f0(w)} kg: ${f0(r(w, 10))} mg sau mỗi lần lọc, theo nồng độ.`;
      if (b[0] < 30) return 'Tránh; hội chẩn Endocarditis Team.';
      return `Cân nặng tính liều ${f0(w)} kg: ${f0(r(3 * w, 10))} mg/ngày (3 mg/kg) 1 lần, hoặc ${f0(r(w, 10))} mg mỗi 8 giờ. Nồng độ đáy < 1 mg/L.`;
    },
    amik(t, hd, b) {
      const w = t.wam;
      if (hd) return `Cân nặng tính liều ${f0(w)} kg: ${f0(r(5 * w, 50))}–${f0(r(7.5 * w, 50))} mg sau mỗi lần lọc.`;
      if (b[0] < 20) return `Cân nặng tính liều ${f0(w)} kg: tránh dùng; nếu bắt buộc ${f0(r(7.5 * w, 50))} mg rồi theo nồng độ.`;
      const kc = b[0] >= 60 ? 24 : b[0] >= 40 ? 36 : 48;
      return `Cân nặng tính liều ${f0(w)} kg: ${f0(r(15 * w, 50))} mg (15 mg/kg)` + (kc === 24 ? `–${f0(r(20 * w, 50))} mg (20 mg/kg)` : '') + ` mỗi ${kc} giờ.`;
    },
    dapto(t, hd, b) {
      const w = t.can, kc = hd || b[0] < 30 ? '48 giờ' : '24 giờ';
      return `Cân nặng thực ${f0(w)} kg: ${f0(r(6 * w, 50))} mg (6 mg/kg); nhiễm khuẩn huyết, viêm nội tâm mạc ${f0(r(8 * w, 50))}–${f0(r(10 * w, 50))} mg (8–10 mg/kg); mỗi ${kc}` + (hd ? ', cho sau lọc.' : '.');
    },
    teico(t, hd, b) {
      const w = t.can, lo = r(6 * w, 100), hi = r(12 * w, 100);
      let dt = 'liều đầy đủ';
      if (hd || b[0] < 30) dt = 'từ ngày 4 còn 1/3 liều';
      else if (b[0] <= 80) dt = 'từ ngày 4 còn 1/2 liều';
      return `Cân nặng thực ${f0(w)} kg: nạp ${f0(lo)}–${f0(hi)} mg mỗi 12 giờ × 3 liều, sau đó ${f0(lo)}–${f0(hi)} mg mỗi 24 giờ; ${dt}.`;
    },
    colis(t, hd, b) {
      if (hd) return 'Nạp 300 mg CBA (≈ 9 triệu IU), sau đó 130 mg CBA/ngày (≈ 3,9 triệu IU); ngày lọc thêm 50 mg CBA (≈ 1,5 triệu IU) sau lọc.';
      const m = { 90: 360, 80: 340, 70: 300, 60: 275, 50: 245, 40: 220, 30: 195, 20: 175, 10: 160, 5: 145, 0: 130 }[b[0]];
      return `Nạp 300 mg CBA (≈ 9 triệu IU); duy trì ${m} mg CBA/ngày (≈ ${f1(m / 33)} triệu IU)` + (b[0] >= 30 ? ' chia 2 lần mỗi 12 giờ' : ', có thể cho 1 lần/ngày') + (b[0] < 40 ? '; bắt đầu duy trì sau liều nạp 24 giờ.' : '; bắt đầu duy trì sau liều nạp 12 giờ.');
    },
    polyb(t) {
      const w = t.can;
      return `Cân nặng thực ${f0(w)} kg: nạp ${f0(r(2.5 * w, 5))} mg (≈ ${f0(r(25000 * w, 50000))} IU), sau đó ${f0(r(1.5 * w, 5))} mg mỗi 12 giờ. Không chỉnh theo thận.`;
    },
    cefdp(t) { return t.can >= 120 ? 'Cân nặng ≥ 120 kg: 3 g.' : '2 g.'; },
    vancodp(t) { return `Cân nặng thực ${f0(t.can)} kg: ${f0(Math.min(2000, r(15 * t.can, 250)))} mg.`; },
  };

  // ---------- 3. Lọc thuốc ----------
  function biLoai(id, ctx) {
    const d = D.DRUGS[id];
    if (ctx.diUng === 'pen' && d.lop === 'pen') return 'dị ứng penicillin';
    if (ctx.diUng === 'bl' && ['pen', 'ceph', 'carb'].includes(d.lop)) return 'phản ứng nặng với beta-lactam';
    if (d.tranh) {
      if (ctx.hd && d.tranh.hd) return 'tránh ở bệnh nhân lọc máu';
      if (!ctx.hd && d.tranh.crcl_duoi != null && ctx.t.crcl < d.tranh.crcl_duoi) return 'tránh khi CrCl < ' + d.tranh.crcl_duoi;
    }
    if (ctx.qtc >= 500 && d.tt && d.tt.includes('qt')) return 'QTc ≥ 500 ms';
    return null;
  }
  function khop(dk, ctx, daChon) {
    for (const k in dk) {
      if (k === 'chon') { if (!daChon.includes(dk.chon)) return false; continue; }
      if (!!ctx.co[k] !== dk[k]) return false;
    }
    return true;
  }

  // ---------- 4. Lộ trình ----------
  function loTrinh(inp) {
    const s = D.SYN.find(x => x.id === inp.hoiChung);
    if (!s) throw new Error('Không có hội chứng ' + inp.hoiChung);
    const hd = inp.trangThai === 'hd';
    const t = than(inp); t.can = +inp.can;
    const ctx = { t, hd, diUng: inp.diUng || 'khong', co: inp.co || {}, qtc: +inp.qtc || 0 };
    let items = s.base, nguon = 'Phác đồ chuẩn';
    for (const [dk, alt] of s.bien) if (khop(dk, ctx, [])) { items = alt; nguon = 'Theo yếu tố nguy cơ: ' + Object.keys(dk).map(k => D.CO[k] ? D.CO[k].split(' (')[0] : k).join(' + '); break; }
    if (s.du && s.du[ctx.diUng]) { items = s.du[ctx.diUng]; nguon = 'Phác đồ thay thế do dị ứng'; }
    const ra = [], canhBao = [...t.canhBao], daChon = [];
    const xuLy = (vai, ds, ghi, them) => {
      const loai = [], ok = [];
      for (const id of ds) { const ly = biLoai(id, ctx); ly ? loai.push({ id, ten: D.DRUGS[id].ten, ly }) : ok.push(id); }
      if (!ok.length) { canhBao.push(`Không còn thuốc phù hợp cho vai trò “${vai}” (đã loại: ${loai.map(x => x.ten + ' – ' + x.ly).join('; ')}). Hội chẩn dược lâm sàng hoặc truyền nhiễm.`); return; }
      if (daChon.includes(ok[0])) return;
      daChon.push(ok[0]);
      ra.push({ vai, them: !!them, ghi: ghi || '', chon: lieu(ok[0], t, hd), khac: ok.slice(1).filter(x => !daChon.includes(x)).map(x => lieu(x, t, hd)), loai });
    };
    for (const [vai, ds] of items) xuLy(vai, ds);
    const nhom = {};
    for (const th of s.them) {
      const [dk, it, ghi, g] = th;
      if (g && nhom[g]) continue;
      if (khop(dk, ctx, daChon)) { if (g) nhom[g] = 1; xuLy(it[0], it[1], ghi, true); }
    }
    // tương tác thuốc tim mạch
    const tuongTac = [];
    const tm = inp.timMach || [];
    for (const x of ra) {
      const d = D.DRUGS[x.chon.id];
      for (const code of (d.tt || [])) for (const m of tm) {
        const msg = D.TUONG_TAC[code + '|' + m];
        if (msg) tuongTac.push({ thuoc: d.ten, timMach: (D.TIM_MACH.find(z => z[0] === m) || [m, m])[1], msg });
      }
      if (ctx.qtc >= 470 && ctx.qtc < 500 && (d.tt || []).includes('qt')) tuongTac.push({ thuoc: d.ten, timMach: 'QTc ' + ctx.qtc + ' ms', msg: 'QTc 470–499 ms: cân nhắc thuốc khác; nếu dùng, đo ECG sau 2–3 ngày, bù K⁺/Mg²⁺.' });
    }
    // theo dõi
    const theoDoi = [];
    const ids = ra.map(x => x.chon.id);
    if (ids.includes('vancomycin')) theoDoi.push(hd ? 'Vancomycin: nồng độ trước lọc trước buổi lọc thứ 2–3 sau liều nạp, sau đó hằng tuần.' : 'Vancomycin: AUC 400–600 mg·h/L (2 mẫu nồng độ hoặc Bayes) trong 24–48 giờ đầu; creatinin mỗi 24–48 giờ.');
    if (ids.some(x => ['gentamicin', 'genta-ie', 'amikacin'].includes(x))) theoDoi.push('Aminoglycoside: nồng độ (đáy hoặc 6–14 giờ sau liều theo toán đồ), creatinin mỗi 24–48 giờ, hỏi ù tai, chóng mặt; ngừng sớm nhất có thể.');
    if (ids.includes('linezolid')) theoDoi.push('Linezolid: công thức máu hằng tuần (giảm tiểu cầu), lactat nếu dùng kéo dài.');
    if (ids.includes('daptomycin')) theoDoi.push('Daptomycin: CK hằng tuần; tạm ngừng statin.');
    if (ids.some(x => ['colistin', 'polymyxin-b'].includes(x))) theoDoi.push('Polymyxin: creatinin mỗi ngày, theo dõi yếu cơ, tê quanh miệng.');
    if (ids.includes('cefepime') && (hd || t.crcl < 30)) theoDoi.push('Cefepime ở bệnh thận: theo dõi tri giác, giật cơ (độc thần kinh).');
    if (ids.includes('tmp-smx')) theoDoi.push('TMP-SMX: K⁺ và creatinin sau 2–3 ngày.');
    theoDoi.push('Đánh giá lại sau 48–72 giờ: kết quả cấy, kháng sinh đồ, xuống thang, chuyển đường uống.');
    const hdGhi = hd ? [
      'Ngày lọc: thuốc bị lọc (beta-lactam, aminoglycoside, vancomycin, levofloxacin…) cho SAU khi kết thúc buổi lọc, hoặc trong giờ cuối nếu có phác đồ.',
      'Liều đầu (liều nạp) cho ngay, không chờ buổi lọc.',
      'Màng lọc high-flux làm tăng thải vancomycin, aminoglycoside: dựa vào nồng độ trước lọc.',
      'Còn nước tiểu tồn dư: tránh aminoglycoside kéo dài để giữ chức năng thận tồn dư.'] : [];
    return { syn: { id: s.id, ten: s.ten, mo: s.mo, tg: s.tg, ghi: s.ghi, cb: s.cb, ref: s.ref, dc: !!s.dc }, nguon, than: t, hd, ra, canhBao, tuongTac, theoDoi, hdGhi };
  }

  return { than, lieu, loTrinh, D };
});
