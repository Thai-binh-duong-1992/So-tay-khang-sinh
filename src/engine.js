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

  // Creatinin ngoài khoảng của đơn vị đang chọn: trả câu báo, nơi gọi không được ra liều
  function kiemCr(cr, donVi) {
    const c = +cr;
    if (!(c > 0)) return 'Nhập creatinin.';
    if (donVi === 'mgdl') return c > 20 ? 'Kiểm lại đơn vị creatinin: ' + f1(c) + ' mg/dL là quá cao. Nếu kết quả là µmol/L thì đổi đơn vị (= ' + (c / 88.4).toFixed(2).replace('.', ',') + ' mg/dL).' : c < 0.2 ? 'Kiểm lại creatinin: nhận từ 0,2 đến 20 mg/dL.' : '';
    return c < 20 ? 'Kiểm lại đơn vị creatinin: ' + f1(c) + ' µmol/L là quá thấp. Nếu kết quả là mg/dL thì đổi đơn vị (= ' + f0(c * 88.4) + ' µmol/L).' : c > 2000 ? 'Kiểm lại creatinin: nhận từ 20 đến 2000 µmol/L.' : '';
  }

  // ---------- 2. Liều một thuốc ----------
  function mucCrcl(d, crcl) {
    for (const b of d.bac) if (crcl >= b[0]) return b;
    return d.bac[d.bac.length - 1];
  }
  // Hội chứng luôn coi là nặng khi chốt liều
  const LUON_NANG = ['nkh', 'ie-tu-nhien', 'ie-nhan-tao', 'cied-day', 'da-hoai-tu', 'bung-nang', 'crbsi', 'graft', 'hap'];
  // Chốt một liều cụ thể từ khoảng liều: nặng → liều cao / khoảng cách ngắn; không nặng → liều thấp / khoảng cách dài.
  function chot(txt, nang) {
    if (!txt) return null;
    let s = String(txt), doi = false, lyDo = [];
    s = s.replace(/(\d+(?:,\d+)?)–(\d+(?:,\d+)?)\s*(mg\/kg|mg|g|triệu đơn vị)(?!\p{L}|\/L)/u, (m, a, b, u) => { doi = true; lyDo.push((nang ? b : a) + ' ' + u + ' (khoảng ' + a + '–' + b + ' ' + u + ')'); return (nang ? b : a) + ' ' + u; });
    s = s.replace(/mỗi (\d+)–(\d+) giờ/, (m, a, b) => { doi = true; lyDo.push('mỗi ' + (nang ? a : b) + ' giờ'); return 'mỗi ' + (nang ? a : b) + ' giờ'; });
    if (!doi) return null;
    return { lieu: s, ghi: (nang ? 'Chọn mức cao vì nhiễm khuẩn nặng' : 'Chọn mức thấp vì không nặng') + '; khoảng liều gốc: ' + txt.split(';')[0] };
  }
  function lieu(id, t, hd) {
    const d = D.DRUGS[id];
    const o = { id, ten: d.ten, duong: d.duong };
    if (hd) { o.muc = 'Lọc máu chu kỳ'; o.lieu = d.hd; }
    else { const b = mucCrcl(d, t.crcl); o.muc = 'CrCl ' + b[1]; o.lieu = b[2]; o.bac = b; }
    if (d.tinh && CALC[d.tinh]) o.tinh = CALC[d.tinh](t, hd, o.bac);
    // Vancomycin: dòng liều chính lấy từ công cụ AUC, không lấy khoảng liều chung của bảng
    if (d.tinh === 'vanco' && t.can) {
      const k = vancoAUC(t, hd), y = k.duyTri;
      if (hd) o.lieu = 'Nạp ' + f0(k.nap) + ' mg, sau đó ' + f0(y.lo) + (y.hi > y.lo ? '–' + f0(y.hi) : '') + ' mg sau mỗi lần lọc; nồng độ trước lọc 15–20 mg/L';
      else o.lieu = k.theoNongDo ? 'Nạp ' + f0(k.nap) + ' mg, sau đó theo nồng độ' : 'Nạp ' + f0(k.nap) + ' mg, sau đó ' + f0(k.phacDo.dose) + ' mg mỗi ' + k.phacDo.tau + ' giờ';
    }
    return o;
  }
  // Vancomycin ở công cụ lộ trình, kháng sinh đồ: gọi đúng hàm khởi đầu của công cụ AUC (mục 5) để hai nơi cho cùng liều
  const vancoAUC = (t, hd) => VANCO.vKhoiDau({ can: t.can, crcl: t.crcl, trangThai: hd ? 'hd' : 'thuong', nhiem: t.nhiem || 'nang' });
  const CALC = {
    vanco(t, hd) {
      const w = t.can, k = vancoAUC(t, hd), nap = k.nap;
      if (hd) { const lo = k.duyTri.lo, hi = k.duyTri.hi;
        return `Cân nặng thực ${f0(w)} kg: nạp ${f0(nap)} mg; duy trì ${f0(lo)}${hi > lo ? '–' + f0(hi) : ''} mg sau mỗi lần lọc. Nồng độ trước lọc mục tiêu 15–20 mg/L.`; }
      return `Cân nặng thực ${f0(w)} kg: nạp ${f0(nap)} mg (${k.napMgkg} mg/kg, tối đa 3 g)` + (k.theoNongDo ? '; không cho liều duy trì cố định, đo nồng độ sau 24 giờ và nhắc lại khi < 15–20 mg/L.' : `; duy trì ${f0(k.phacDo.dose)} mg mỗi ${k.phacDo.tau} giờ, AUC dự đoán ≈ ${f0(k.phacDo.auc)} (cùng cách tính với công cụ vancomycin).`) + ' Chỉnh theo AUC đích 400–600 hoặc nồng độ đo được.';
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
    vancodp(t) { return `Cân nặng thực ${f0(t.can)} kg: cấy máy ${f0(Math.min(2000, r(20 * t.can, 250)))} mg; thủ thuật khác ${f0(Math.min(2000, r(15 * t.can, 250)))} mg.`; },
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
    const ctx = { t, hd, diUng: inp.diUng || 'khong', co: Object.assign({}, inp.co), qtc: +inp.qtc || 0 };
    if (s.id === 'cdi' && ctx.co.nang) ctx.co.toicap = true; // cờ “sốc, hồi sức” chung = C. difficile thể tối cấp
    t.nhiem = VANCO.vNhiem(s.id, ctx.co.nang);
    ctx.nang = !!ctx.co.nang || LUON_NANG.includes(s.id);
    let items = s.base, nguon = 'Phác đồ chuẩn';
    for (const [dk, alt] of s.bien) if (khop(dk, ctx, [])) { items = alt; nguon = 'Theo yếu tố nguy cơ: ' + Object.keys(dk).map(k => D.CO[k] ? D.CO[k].split(' (')[0] : k).join(' + '); break; }
    if (s.du && s.du[ctx.diUng]) { items = s.du[ctx.diUng]; nguon = 'Phác đồ thay thế do dị ứng'; }
    const ra = [], canhBao = [...t.canhBao], daChon = [];
    const xuLy = (vai, ds, ghi, them) => {
      const loai = [], ok = [];
      for (const id of ds) { const ly = biLoai(id, ctx); ly ? loai.push({ id, ten: D.DRUGS[id].ten, ly }) : ok.push(id); }
      if (!ok.length) { canhBao.push(`Không còn thuốc phù hợp cho vai trò “${vai}” (đã loại: ${loai.map(x => x.ten + ' – ' + x.ly).join('; ')}). Hội chẩn dược lâm sàng hoặc truyền nhiễm.`); return; }
      // thuốc chỉ dùng khi đã biết còn nhạy (s.nhay): chưa có kháng sinh đồ thì nhường thuốc sau, vẫn liệt kê ở mục thay thế
      if (nguon !== 'Phác đồ chuẩn' && (s.nhay || []).includes(ok[0]) && ok.length > 1) ok.push(ok.shift());
      if (daChon.includes(ok[0])) return;
      daChon.push(ok[0]);
      const c = lieu(ok[0], t, hd); c.chot = chot(c.lieu, ctx.nang);
      if (c.tinh) { const k = chot(c.tinh, ctx.nang); if (k) c.tinh = k.lieu; }
      ra.push({ vai, them: !!them, ghi: ghi || '', chon: c, khac: ok.slice(1).filter(x => !daChon.includes(x)).map(x => lieu(x, t, hd)), loai });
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
    const tdp = ids.filter(x => D.TDP && D.TDP[x]).map(x => ({ id: x, ten: D.DRUGS[x].ten, tdp: D.TDP[x][0], theo: D.TDP[x][1], tg: D.PHA && D.PHA[x] ? D.PHA[x].tg : '' }));
    return { syn: { id: s.id, ten: s.ten, mo: s.mo, tg: s.tg, ghi: s.ghi, cb: s.cb, ref: s.ref, dc: !!s.dc }, nguon, than: t, hd, ra, canhBao, tuongTac, theoDoi, hdGhi, tdp };
  }


  // ---------- 5. Vancomycin chi tiết ----------
  // Mô hình quần thể Matzke 1984: CL (mL/phút) = 3,66 + 0,689 × CrCl; Vd = 0,72 L/kg (CrCl > 60), 0,89 (10–60), 0,90 (< 10).
  // Động học 1 ngăn, truyền ngắt quãng (Sawchuk-Zaske).
  const r250 = x => Math.round(x / 250) * 250;
  function vPop(crcl, can) {
    const clMl = 3.66 + 0.689 * Math.max(0, crcl);
    const vdkg = crcl > 60 ? 0.72 : crcl >= 10 ? 0.89 : 0.90;
    const cl = clMl * 0.06, vd = vdkg * can, ke = cl / vd;
    return { cl, vd, vdkg, ke, thalf: Math.LN2 / ke };
  }
  const phutTruyen = dose => Math.max(60, Math.ceil(dose / 10 / 15) * 15); // ≤ 10 mg/phút, không dưới 60 phút, làm tròn lên 15 phút
  const tTruyen = dose => phutTruyen(dose) / 60;
  function vSS(dose, tau, ke, vd) { // nồng độ đỉnh (cuối truyền) và đáy ở trạng thái ổn định
    const ti = tTruyen(dose), k0 = dose / ti;
    const cmax = k0 / (ke * vd) * (1 - Math.exp(-ke * ti)) / (1 - Math.exp(-ke * tau));
    const cmin = cmax * Math.exp(-ke * (tau - ti));
    return { cmax, cmin, ti };
  }
  const NHIEM = {
    nang: { ten: 'Nặng: khuẩn huyết, VNTM, viêm phổi, viêm xương tủy, nhiễm khuẩn thần kinh trung ương, sốc', nap: 25, auc: [400, 600] },
    vua: { ten: 'Không nặng: da mô mềm, nhiễm khuẩn khác ổn định', nap: 20, auc: [400, 600] },
  };
  // Chỉ nhiễm khuẩn da mô mềm không nặng mới nạp 20 mg/kg; các hội chứng còn lại nạp 25 mg/kg
  const vNhiem = (hoiChung, nang) => !nang && ['da-khong-mu', 'da-mu'].includes(hoiChung) ? 'vua' : 'nang';
  function vKhoiDau(i) {
    const can = +i.can, hd = i.trangThai === 'hd', ci = !hd && i.cachTruyen === 'lientuc';
    const loai = NHIEM[i.nhiem] || NHIEM.nang;
    const crcl = hd ? 5 : +i.crcl;
    const p = vPop(crcl, can);
    const o = { pop: p, loai, canhBao: [], hd, ci, crcl };
    o.napMgkg = ci ? 20 : loai.nap;
    o.nap = Math.min(3000, r250(o.napMgkg * can));
    o.ssGio = 4.5 * p.thalf;
    const target = 500;
    if (hd) {
      o.duyTri = { lo: Math.max(500, r250(7.5 * can)), hi: Math.min(1500, Math.ceil(10 * can / 250) * 250) };
      o.mau = 'Đo nồng độ trước buổi lọc thứ 2 sau liều nạp (trước khi lọc), mục tiêu 15–20 mg/L; sau đó trước lọc mỗi tuần và sau mỗi lần đổi liều.';
      return o;
    }
    if (ci) {
      const css = 22.5, ngay = Math.min(4500, r250(css * p.cl * 24));
      o.lienTuc = { css, ngay, mgGio: ngay / 24, aucDuDoan: ngay / p.cl };
      o.mau = `Đo nồng độ bình nguyên (Css) sau khi bắt đầu truyền liên tục 24 giờ, mục tiêu 20–25 mg/L (AUC ≈ 24 × Css = 480–600). Đo lại 24 giờ sau mỗi lần đổi tốc độ, sau đó 2–3 lần/tuần (ví dụ ngày 4, ngày 7).`;
      if (crcl < 30) o.canhBao.push('CrCl < 30: truyền liên tục khó đạt ổn định nhanh, nồng độ dễ tích lũy; đo Css ở 24 giờ và mỗi 24–48 giờ.');
      return o;
    }
    // ngắt quãng: chọn khoảng cách cho đáy ≈ 10–15 mg/L, AUC ≈ 500
    const ds = [];
    for (const tau of [8, 12, 24, 36, 48]) {
      const dose = r250(target * p.cl * tau / 24);
      if (dose < 500 || dose > 2500 || dose * 24 / tau > 4500) continue;
      const ss = vSS(dose, tau, p.ke, p.vd);
      const auc = dose * 24 / tau / p.cl;
      if (auc < 380 || auc > 650 || ss.cmax > 50) continue;
      ds.push({ tau, dose, auc, ...ss, diem: Math.abs(ss.cmin - 12) + (tau === 8 ? 1.5 : 0) });
    }
    ds.sort((a, b) => a.diem - b.diem);
    o.phacDo = ds[0] || null; o.khac = ds.slice(1, 3);
    o.theoNongDo = crcl < 20 || !o.phacDo;
    if (crcl < 20) o.canhBao.push('CrCl < 20 mL/phút không lọc máu: dùng liều nạp, đo nồng độ sau 24 giờ, chỉ nhắc liều khi nồng độ < 15–20 mg/L (liều theo nồng độ). Phác đồ dự đoán bên dưới chỉ để tham khảo.');
    if (!o.phacDo) o.canhBao.push('Không tìm được phác đồ ngắt quãng hợp lý theo mô hình quần thể: liều theo nồng độ, hội chẩn dược lâm sàng.');
    const ssh = o.ssGio, tau = o.phacDo ? o.phacDo.tau : 24;
    const lieuThu = Math.max(3, Math.ceil(ssh / tau) + 1);
    o.lieuDoMau = lieuThu;
    o.mau = `Trạng thái ổn định (bình nguyên) sau khoảng ${Math.round(ssh)} giờ (≈ 4,5 × t½ = ${f1(p.thalf)} giờ). Đo 2 mẫu quanh liều thứ ${lieuThu}: đỉnh 1–2 giờ sau khi truyền xong, đáy ngay trước liều kế tiếp. Nhiễm khuẩn nặng: có thể đo sớm 24–48 giờ (ước tính kém chính xác hơn).`;
    if (can / Math.pow((+i.cao || 170) / 100, 2) >= 30) o.canhBao.push('Béo phì: mô hình theo cân nặng thực có thể ước tính quá Vd; tổng liều ngày thường không quá 4,5 g; đo nồng độ sớm.');
    return o;
  }
  function vPha(dose, duong) {
    const max = duong === 'tt' ? 10 : 5; // mg/mL
    const tui = [100, 250, 500];
    const can = dose / max;
    const the = tui.find(v => v >= can) || Math.ceil(can / 50) * 50;
    const phut = phutTruyen(dose);
    return { lo500: Math.ceil(dose / 500), lo1g: Math.ceil(dose / 1000), the, nongDo: dose / the, phut, mlGio: the / (phut / 60) };
  }
  // Thiếu hoặc sai một số quyết định thì trả câu báo; không để NaN đi tới kết luận "trong đích"
  function vThieu(ds) { // [tên, giá trị, thấp nhất, cao nhất, đơn vị]
    const so = x => x === '' || x == null ? NaN : +x;
    const thieu = ds.filter(x => !Number.isFinite(so(x[1]))).map(x => x[0]);
    if (thieu.length) return 'Chưa đủ dữ kiện, chưa kết luận. Cần nhập: ' + thieu.join(', ') + '.';
    const sai = ds.filter(x => so(x[1]) < x[2] || so(x[1]) > x[3]).map(x => x[0] + ' ' + so(x[1]).toLocaleString('vi-VN') + ' ' + x[4] + ' (nhận ' + x[2].toLocaleString('vi-VN') + '–' + x[3].toLocaleString('vi-VN') + ')');
    return sai.length ? 'Kiểm lại số và đơn vị, chưa kết luận: ' + sai.join('; ') + '.' : '';
  }
  function vHaiMau(i) { // i: dose, tau, c1, t1, c2, t2 (giờ tính từ lúc BẮT ĐẦU truyền), muc
    const th = vThieu([['liều đang dùng', i.dose, 250, 4000, 'mg'], ['khoảng cách liều', i.tau, 6, 96, 'giờ'], ['nồng độ 1 (đỉnh)', i.c1, 1, 150, 'mg/L'], ['giờ lấy mẫu 1', i.t1, 0, 96, 'giờ'], ['nồng độ 2 (đáy)', i.c2, 0.5, 100, 'mg/L'], ['giờ lấy mẫu 2', i.t2, 0, 96, 'giờ']]);
    if (th) return { loi: th };
    const dose = +i.dose, tau = +i.tau, ti = tTruyen(dose);
    const c1 = +i.c1, c2 = +i.c2, t1 = +i.t1, t2 = +i.t2;
    if (!(c1 > c2 && t2 > t1 && t1 >= ti)) return { loi: 'Cần đỉnh > đáy, giờ lấy đỉnh sau khi truyền xong (công cụ tính truyền ≤ 10 mg/phút: liều này ' + phutTruyen(dose) + ' phút), giờ lấy đáy sau giờ lấy đỉnh.' };
    const ke = Math.log(c1 / c2) / (t2 - t1);
    const cmax = c1 * Math.exp(ke * (t1 - ti)), cmin = c2 * Math.exp(-ke * (tau - t2));
    const aucTau = ti * (cmax + cmin) / 2 + (cmax - cmin) / ke;
    const auc = aucTau * 24 / tau;
    const cl = dose * 24 / tau / auc, vd = cl / ke;
    return Object.assign({ ke, thalf: Math.LN2 / ke, cmax, cmin, auc, cl, vd }, deXuat(cl, ke, vd, +i.muc || 500, auc));
  }
  function vMotMau(i) { // chỉ có đáy ở trạng thái ổn định + Vd quần thể
    const th = vThieu([['liều đang dùng', i.dose, 250, 4000, 'mg'], ['khoảng cách liều', i.tau, 6, 96, 'giờ'], ['nồng độ đáy', i.c2, 0.5, 100, 'mg/L'], ['CrCl', i.crcl, 1, 250, 'mL/phút'], ['cân nặng', i.can, 25, 250, 'kg']]);
    if (th) return { loi: th };
    const dose = +i.dose, tau = +i.tau, cmin = +i.c2, crcl = +i.crcl, can = +i.can, ti = tTruyen(dose);
    const vd = vPop(crcl, can).vd;
    const f = ke => vSS(dose, tau, ke, vd).cmin - cmin;
    let lo = 0.003, hi = 1.5;
    if (f(lo) < 0 || f(hi) > 0) return { loi: 'Nồng độ đáy không phù hợp với liều đang dùng theo mô hình; cần đo 2 mẫu.' };
    for (let k = 0; k < 80; k++) { const m = (lo + hi) / 2; f(m) > 0 ? lo = m : hi = m; }
    const ke = (lo + hi) / 2, cl = ke * vd, auc = dose * 24 / tau / cl;
    const ss = vSS(dose, tau, ke, vd);
    return Object.assign({ ke, thalf: Math.LN2 / ke, cmax: ss.cmax, cmin, auc, cl, vd, uocTinh: true }, deXuat(cl, ke, vd, +i.muc || 500, auc));
  }
  function deXuat(cl, ke, vd, target, aucNay) {
    const ds = [];
    for (const tau of [8, 12, 24, 36, 48]) {
      const dose = r250(target * cl * tau / 24);
      if (dose < 250 || dose > 2500 || dose * 24 / tau > 4500) continue;
      const ss = vSS(dose, tau, ke, vd), auc = dose * 24 / tau / cl;
      if (ss.cmax > 50) continue;
      ds.push({ tau, dose, auc, cmax: ss.cmax, cmin: ss.cmin, diem: Math.abs(auc - target) / 50 + Math.abs(ss.cmin - 12) / 4 });
    }
    ds.sort((a, b) => a.diem - b.diem);
    let ket = aucNay < 400 ? 'AUC thấp hơn đích: tăng liều.' : aucNay > 600 ? 'AUC cao hơn đích: giảm liều (AUC > 800 hoặc creatinin tăng: tạm ngừng 1 liều, đo lại).' : 'AUC trong đích 400–600: giữ liều, đo lại mỗi tuần hoặc khi chức năng thận thay đổi.';
    return { deXuat: ds.slice(0, 3), ket };
  }
  function vLienTuc(i) { // Css đo được, liều ngày hiện tại
    const th = vThieu([['Css đo được', i.css, 1, 100, 'mg/L'], ['liều đang truyền', i.ngay, 250, 6000, 'mg/24 giờ']]);
    if (th) return { loi: th };
    const css = +i.css, ngay = +i.ngay;
    const cl = ngay / 24 / css, auc = css * 24;
    const moi = Math.min(4500, r250(22.5 * cl * 24));
    const ket = css < 20 ? 'Css < 20 mg/L: tăng liều ngày.' : css > 25 ? (css > 30 ? 'Css > 30 mg/L: ngừng truyền 4–6 giờ (hoặc đến khi < 25), rồi chạy lại liều mới; kiểm creatinin.' : 'Css > 25 mg/L: giảm liều ngày.') : 'Css 20–25 mg/L: giữ tốc độ, đo lại sau 48–72 giờ.';
    return { cl, auc, moi, mgGio: moi / 24, ket };
  }
  function vLocMau(i) {
    const th = vThieu([['nồng độ trước lọc', i.truoc, 0.5, 100, 'mg/L'], ['liều sau lọc đang dùng', i.lieu, 250, 3000, 'mg']]);
    if (th) return { loi: th };
    const c = +i.truoc, lieu = +i.lieu;
    if (c < 10) return { ket: 'Nồng độ trước lọc < 10 mg/L: cho thêm liều bổ sung ngay sau buổi lọc (ví dụ 500–750 mg) và tăng liều duy trì 250–500 mg.', moi: lieu + 500 };
    if (c < 15) return { ket: 'Nồng độ trước lọc 10–14,9 mg/L: tăng liều sau lọc thêm 250 mg.', moi: lieu + 250 };
    if (c <= 20) return { ket: 'Nồng độ trước lọc 15–20 mg/L: giữ liều.', moi: lieu };
    if (c <= 25) return { ket: 'Nồng độ trước lọc 20,1–25 mg/L: giảm liều sau lọc 250 mg.', moi: Math.max(250, lieu - 250) };
    return { ket: 'Nồng độ trước lọc > 25 mg/L: không cho liều sau buổi lọc này, đo lại trước buổi lọc sau.', moi: 0 };
  }
  const VANCO = { vNhiem, vPop, vSS, vKhoiDau, vPha, vHaiMau, vMotMau, vLienTuc, vLocMau, NHIEM };


  // ---------- 6. Lịch 7 ngày cho bệnh nhân lọc máu chu kỳ ----------
  const THU = ['', 'Thứ 2', 'Thứ 3', 'Thứ 4', 'Thứ 5', 'Thứ 6', 'Thứ 7', 'Chủ nhật'];
  const hhmm = t => { const h = ((t % 24) + 24) % 24, m = Math.round((h % 1) * 60); return String(Math.floor(h) + (m === 60 ? 1 : 0)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); };
  const MOC = { 4: 2, 6: 6, 8: 6, 12: 8, 24: 8 };
  function lichHD(i) {
    const soNgay = 7, now = +i.gioNay, bd = +i.gioLoc, dai = +i.dai || 4;
    const ngayLoc = (i.ngayLoc || []).map(Number), homNay = +i.homNay;
    const can = +i.can, t = than({ ...i, trangThai: 'hd' });
    const nang = i.nang != null ? !!i.nang : (!!(i.co && i.co.nang) || LUON_NANG.includes(i.hoiChung));
    const C = x => { const k = chot(x, nang); return k ? k.lieu : x; };
    const lyDo = nang ? 'chọn mức cao vì nhiễm khuẩn nặng' : 'chọn mức thấp vì không nặng';
    const loc = [];
    for (let d = 0; d < soNgay + 4; d++) { const w = ((homNay - 1 + d) % 7) + 1; if (ngayLoc.includes(w)) loc.push({ d, s: 24 * d + bd, e: 24 * d + bd + dai }); }
    const trongLoc = x => loc.find(L => x >= L.s - 2 && x < L.e);
    const ketThuc = 24 * soNgay;
    // chọn thuốc
    let ds = [], nguon = '', kq = null;
    if (i.thuoc && i.thuoc.length) { ds = i.thuoc.slice(); nguon = 'Thuốc do bác sĩ chọn'; }
    else { kq = loTrinh({ ...i, trangThai: 'hd' }); ds = kq.ra.map(x => x.chon.id); nguon = kq.syn.ten + ' · ' + kq.nguon; }
    const ev = [], thuoc = [], ghiChu = [];
    const add = (tt, id, lieu, loai, ghi) => { if (tt >= now - 0.01 && tt < ketThuc) ev.push({ t: tt, id, ten: D.DRUGS[id].ten, lieu, loai, ghi: ghi || '' }); };
    for (const id of ds) {
      const d = D.DRUGS[id], P = (D.HDLICH || {})[id], pha = (D.PHA || {})[id] || null;
      if (!P) { thuoc.push({ id, ten: d.ten, cach: d.hd || '', pha, tuDong: false }); ghiChu.push(d.ten + ': chưa lập lịch tự động, dùng theo ghi chú: ' + (d.hd || '')); continue; }
      let cach = d.hd;
      if (P.kieu === 'sauLoc') {
        let nap, lo, hi, l72 = null;
        if (P.vanco) {
          const k = VANCO.vKhoiDau({ can, cao: i.cao, trangThai: 'hd', nhiem: i.thuoc && i.thuoc.length ? (nang ? 'nang' : 'vua') : VANCO.vNhiem(i.hoiChung, i.co && i.co.nang) });
          nap = f0(k.nap) + ' mg'; lo = k.duyTri.lo; hi = k.duyTri.hi;
        } else if (P.mgkg) {
          const w = id === 'daptomycin' ? can : t.wam, st = id.startsWith('genta') ? 10 : 50;
          lo = r(P.mgkg[0] * w, st); hi = r(P.mgkg[1] * w, st);
          nap = P.napkg ? f0(r(P.napkg * w, st)) + ' mg' : null;
        }
        const txt = P.lieu ? C(P.lieu) : f0(nang ? hi : lo) + ' mg', khoang = !P.lieu && hi > lo ? ' (khoảng ' + f0(lo) + '–' + f0(hi) + ' mg; chọn mức ' + (nang ? 'cao vì nặng' : 'thấp vì không nặng') + ')' : '';
        if (nap || P.nap) add(now, id, nap || P.nap, 'nap', 'Liều nạp, cho ngay');
        else add(now, id, txt, 'nap', 'Liều đầu, cho ngay');
        loc.forEach((L, k) => {
          if (L.s <= now) return;
          const sau = loc[k + 1], gap = sau ? sau.s - L.e : 99;
          const lieu72 = P.l72 && gap >= 60 ? P.l72 : null;
          add(L.e, id, lieu72 || txt, 'duy', lieu72 ? 'Sau lọc, trước khoảng nghỉ 72 giờ' : 'Ngay sau buổi lọc');
        });
        if (P.mau) {
          const sau = loc.filter(L => L.s > now);
          const chon = id === 'vancomycin' ? sau.slice(1, 2) : sau.slice(1);
          chon.forEach(L => add(L.s - 0.25, id, '', 'mau', P.mau));
        }
        cach = (nap || P.nap ? 'Nạp ' + (nap || P.nap) + ', sau đó ' : '') + txt + ' sau mỗi buổi lọc' + khoang + (P.l72 ? ' (' + P.l72 + ' sau buổi trước khoảng nghỉ 72 giờ)' : '');
      } else if (P.kieu === 'q' || P.kieu === 'khong') {
        const h = P.h, moc = MOC[h] != null ? MOC[h] : 8;
        const L0 = C(P.lieu);
        add(now, id, P.nap || L0, P.nap ? 'nap' : 'duy', P.nap ? 'Liều nạp, cho ngay' : 'Liều đầu, cho ngay');
        const goc = P.kieu === 'khong' && h >= 24 ? now : moc;
        for (let x = goc; x < ketThuc; x += h) {
          if (x < now + h / 2) continue;
          const L = P.kieu === 'q' && !P.them ? trongLoc(x) : null;
          if (L) add(L.e, id, L0, 'duy', 'Dời ra sau lọc (giờ thường ' + hhmm(x) + ')');
          else add(x, id, L0, 'duy', '');
        }
        if (P.them) loc.forEach(L => { if (L.s > now) add(L.e, id, P.them, 'them', 'Liều bổ sung sau lọc'); });
        cach = (P.nap ? 'Nạp ' + P.nap + ', sau đó ' : '') + L0 + (L0 !== P.lieu ? ' (khoảng ' + P.lieu + '; ' + lyDo + ')' : '') + ' mỗi ' + h + ' giờ' + (P.them ? '; thêm ' + P.them + ' sau mỗi buổi lọc' : P.kieu === 'q' ? '; liều rơi vào giờ lọc (hoặc trong 2 giờ trước lọc) dời ra sau lọc' : ' (không chỉnh theo lọc máu)');
      } else if (P.kieu === 'ngay') {
        const T = (bd + dai) % 24, L0 = C(P.lieu);
        add(now, id, P.nap || L0, P.nap ? 'nap' : 'duy', P.nap ? 'Liều nạp, cho ngay' : 'Liều đầu, cho ngay');
        for (let dd = 0; dd < soNgay; dd++) {
          const x = 24 * dd + T; if (x < now + 12) continue;
          const L = loc.find(L => L.d === dd);
          add(x, id, L0, 'duy', L ? 'Ngay sau buổi lọc' : '');
        }
        if (P.them) loc.forEach(L => { if (L.s > now) add(L.e + 0.01, id, P.them, 'them', 'Liều bổ sung sau lọc'); });
        cach = (P.nap ? 'Nạp ' + P.nap + ', sau đó ' : '') + L0 + (L0 !== P.lieu ? ' (khoảng ' + P.lieu + '; ' + lyDo + ')' : '') + ' mỗi 24 giờ, ngày lọc cho ngay sau lọc' + (P.them ? '; thêm ' + P.them + ' sau lọc' : '');
      } else if (P.kieu === 'q48') {
        add(now, id, P.nap || P.lieu, P.nap ? 'nap' : 'duy', P.nap ? 'Liều nạp, cho ngay' : 'Liều đầu, cho ngay');
        for (let x = now + 48; x < ketThuc; x += 48) { const L = trongLoc(x); add(L ? L.e : x, id, P.lieu, 'duy', L ? 'Dời ra sau lọc' : ''); }
        cach = (P.nap ? 'Nạp ' + P.nap + ', sau đó ' : '') + P.lieu + ' mỗi 48 giờ; rơi vào giờ lọc thì cho sau lọc';
      }
      thuoc.push({ id, ten: d.ten, cach, pha, tuDong: true, dc: !!d.dc, tdp: D.TDP && D.TDP[id] ? D.TDP[id] : null });
    }
    ev.sort((a, b) => a.t - b.t);
    const ngay = [];
    for (let dd = 0; dd < soNgay; dd++) {
      const w = ((homNay - 1 + dd) % 7) + 1, L = loc.find(x => x.d === dd);
      ngay.push({ d: dd, thu: THU[w], loc: L ? { tu: hhmm(L.s), den: hhmm(L.e) } : null,
        ev: ev.filter(e => e.t >= 24 * dd && e.t < 24 * dd + 24).map(e => ({ ...e, gio: hhmm(e.t) })) });
    }
    if (!ngayLoc.length) ghiChu.push('Chưa chọn ngày lọc.');
    if (ds.includes('rifampicin')) ghiChu.push('Rifampicin: lịch xếp từ giờ đã nhập, nhưng chỉ bắt đầu sau 3–5 ngày khi cấy máu đã sạch khuẩn.');
    ghiChu.push('Liều duy trì theo Sanford/tờ hướng dẫn cho lọc máu 3 lần/tuần; nếu buổi lọc dời giờ, cho thuốc ngay khi kết thúc buổi lọc thực tế.');
    return { ngay, thuoc, ghiChu, nguon, kq };
  }
    // ---------- 7. Kháng sinh đồ từng bệnh nhân ----------
  const boDau = x => String(x).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
  const chiChu = x => boDau(x).replace(/[^a-z]/g, '');
  // khoảng cách sửa nhỏ nhất giữa mẫu p và một đoạn con bất kỳ của chuỗi t (Sellers)
  function khopGan(p, t) {
    const m = p.length; let prev = new Array(m + 1), cur = new Array(m + 1), best = { d: m, end: -1 };
    for (let i = 0; i <= m; i++) prev[i] = i;
    for (let j = 1; j <= t.length; j++) {
      cur[0] = 0;
      for (let i = 1; i <= m; i++) cur[i] = Math.min(prev[i] + 1, cur[i - 1] + 1, prev[i - 1] + (p[i - 1] === t[j - 1] ? 0 : 1));
      if (cur[m] < best.d) best = { d: cur[m], end: j };
      [prev, cur] = [cur, prev];
    }
    return best;
  }
  function timTen(dong, bang, toiThieu) {
    const t = chiChu(dong); let tot = null;
    for (const [ma, ds] of bang) for (const a of ds) {
      const p = chiChu(a); if (p.length < (toiThieu || 3)) continue;
      let d;
      if (p.length <= 4) { const re = new RegExp('(^|[^a-z])' + a.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '([^a-z]|$)'); d = re.test(boDau(dong)) ? { d: 0 } : null; }
      else { const k = khopGan(p, t); const cho = p.length >= 12 ? 3 : p.length >= 8 ? 2 : 1; d = k.d <= cho ? k : null; }
      if (d && (!tot || p.length - 2 * d.d > tot.diem)) tot = { ma, ten: a, diem: p.length - 2 * d.d };
    }
    return tot;
  }
  const SIR = { s: 'S', ss: 'S', '5': 'S', '$': 'S', 'sensitive': 'S', 'susceptible': 'S', 'nhay': 'S', 'r': 'R', 'rr': 'R', 'resistant': 'R', 'khang': 'R', 'i': 'I', '1': 'I', 'l': 'I', 'i]': 'I', 'intermediate': 'I', 'sdd': 'I', 'trung': 'I' };
  function docPhieu(text) {
    const K = D.KSD, bangT = Object.entries(K.THUOC).map(([k, v]) => [k, v.ten_en]), bangV = Object.entries(K.VK).map(([k, v]) => [k, v.ten_en]);
    const ket = {}, dong = String(text || '').split(/\r?\n/);
    let vk = null, loai = '';
    for (const l of dong) {
      if (!vk) { const v = timTen(l, bangV, 4); if (v && v.diem >= 8) { vk = v.ma; loai = v.ten; } }
      const h = timTen(l, bangT, 3); if (!h || h.diem < 5) continue;
      if (vk === null && /vi khu|organism|isolate/i.test(boDau(l))) continue;
      // tách từ; bỏ số thứ tự đầu dòng (trước từ chữ đầu tiên) và các từ thuộc tên thuốc
      const all = boDau(l).replace(/[|]/g, ' ').split(/\s+/).map(x => x.replace(/^[^a-z0-9<>=≤≥$]+|[^a-z0-9\]$]+$/g, '')).filter(Boolean);
      const dau = all.findIndex(x => /[a-z]{3,}/.test(x));
      const tk = all.slice(dau + 1).filter(x => !/[a-z]{3,}/.test(x) || SIR[x]);
      let mic = null, sir = null;
      const laMic = x => /^(<=|>=|<|>|≤|≥)?\d+([.,]\d+)?$/.test(x);
      for (let k = 0; k < tk.length; k++) {
        const x = tk[k];
        if (SIR[x] && !(x === '1' && mic === null && !tk.slice(k + 1).some(y => SIR[y] && y !== '1'))) sir = SIR[x];
        else if (laMic(x) && mic === null) mic = x.replace(',', '.');
      }
      if (h.ma === 'erythromycin' || !ket[h.ma] || (!ket[h.ma].sir && sir)) ket[h.ma] = { sir, mic, dong: l.trim() };
    }
    if (/\bmrsa\b/i.test(text)) { vk = vk || 'sau'; ket._mrsa = true; }
    return { vk, loai, ket };
  }
  function ksd(inp) {
    const K = D.KSD, V = K.VK[inp.vk]; if (!V) throw new Error('Chưa chọn vi khuẩn');
    const o = inp.o || 'mau', loai = boDau(inp.loai || '');
    const kq = {}; for (const k in inp.ket || {}) if (inp.ket[k]) kq[k] = { sir: inp.ket[k], suy: '' };
    const g = k => kq[k] && kq[k].sir;
    const dat = (k, v, ly) => { if (!g(k)) kq[k] = { sir: v, suy: ly }; else if (v === 'R' && g(k) !== 'R') kq[k] = { sir: 'R', suy: ly }; };
    const co = {}, ghi = [], canhBao = [];
    const nang = !!inp.nang || ['mau', 'ie'].includes(o);
    const tn = new Set(V.tn); for (const ten in K.TN_LOAI) if (loai.includes(ten)) K.TN_LOAI[ten].forEach(x => tn.add(x));
    const BL = K.BL, cep3 = ['ceftriaxone', 'cefotaxime', 'ceftazidime'], carb = ['ertapenem', 'meropenem', 'imipenem'];
    // --- quy tắc chuyên gia (chỉ suy luận chắc chắn) ---
    if (inp.vk === 'sau' || inp.vk === 'cons') {
      if (g('oxacillin') === 'R' || g('cefoxitin') === 'R' || inp.mrsa) { co.mrsa = true; BL.forEach(k => dat(k, 'R', 'Kháng methicillin (oxacillin/cefoxitin R): kháng mọi beta-lactam trong danh sách')); }
      else if (g('oxacillin') === 'S' || g('cefoxitin') === 'S') { co.mssa = true; ['cefazolin', 'oxacillin'].forEach(k => dat(k, 'S', 'Suy từ oxacillin/cefoxitin nhạy (MSSA)')); }
      if (g('penicillin') === 'R') dat('ampicillin', 'R', 'Suy từ penicillin kháng (tụ cầu sinh penicillinase)');
      if (g('erythromycin') === 'R' && g('clindamycin') === 'S') canhBao.push('Erythromycin R, clindamycin S: hỏi phòng vi sinh kết quả D-test (kháng clindamycin cảm ứng); D-test dương thì không dùng clindamycin.');
      if (inp.vk === 'cons') ghi.push('Tụ cầu coagulase âm thường là vi khuẩn nhiễm bẩn: chỉ điều trị khi ≥ 2 chai cấy máu dương tính, có catheter/thiết bị/van nhân tạo. S. lugdunensis xử trí như S. aureus.');
      if (inp.vk === 'sau') ghi.push('Khuẩn huyết S. aureus: cấy máu lại mỗi 24–48 giờ đến khi âm tính, siêu âm tim, tìm và loại bỏ ổ nhiễm, hội chẩn truyền nhiễm (xem trang Khuẩn huyết S. aureus).');
    }
    if (inp.vk === 'efa' || inp.vk === 'efm') {
      if (g('ampicillin') === 'S') ['ampi-sul', 'pip-tazo'].forEach(k => dat(k, 'S', 'Suy từ ampicillin nhạy'));
      if (g('ampicillin') === 'R') ['amox-clav', 'ampi-sul', 'pip-tazo', 'imipenem', 'meropenem'].forEach(k => dat(k, 'R', 'Suy từ ampicillin kháng'));
      if (g('vancomycin') === 'R') { co.vre = true; canhBao.push('Enterococcus kháng vancomycin (VRE): linezolid hoặc daptomycin liều cao (10–12 mg/kg) nếu nhạy; hội chẩn truyền nhiễm, báo kiểm soát nhiễm khuẩn.'); }
      if (g('genta-hl') === 'R') ghi.push('Kháng gentamicin nồng độ cao: mất hiệp đồng aminoglycoside.');
      if ((o === 'ie') && g('ampicillin') === 'S' && inp.vk === 'efa') ghi.push('VNTM do E. faecalis nhạy ampicillin: ampicillin + ceftriaxone liều VNTM (ESC 2023), ceftriaxone ở đây để hiệp đồng dù vi khuẩn kháng tự nhiên với cephalosporin.');
    }
    if (inp.vk === 'strep') {
      if (g('penicillin') === 'S') ['ampicillin', 'ceftriaxone', 'cefazolin'].forEach(k => dat(k, 'S', 'Suy từ penicillin nhạy'));
    }
    if (inp.vk === 'ent' || inp.vk === 'ampc') {
      if (cep3.some(k => g(k) === 'R' || g(k) === 'I')) { co.esbl = true; ['cefazolin', 'cefuroxime', 'ceftriaxone', 'cefotaxime'].forEach(k => dat(k, 'R', 'Kháng cephalosporin thế hệ 3')); }
      if (carb.some(k => g(k) === 'R')) { co.cre = true; canhBao.push('Kháng carbapenem (CRE): đề nghị phòng vi sinh xác định carbapenemase (KPC, OXA-48, NDM). Ceftazidime-avibactam nếu nhạy; men NDM: aztreonam-avibactam hoặc cefiderocol, không có thì ceftazidime-avibactam + aztreonam (IDSA 2026). Hội chẩn truyền nhiễm, cách ly tiếp xúc.'); }
      if (co.esbl && !co.cre) ghi.push('Nghi sinh ESBL (kháng ceftriaxone/ceftazidime): nhiễm khuẩn ngoài bàng quang dùng carbapenem; piperacillin-tazobactam, cefepime không ưu tiên dù phiếu ghi S (MERINO, IDSA 2026). Tiết niệu có biến chứng: ưu tiên TMP-SMX hoặc quinolone nếu nhạy. Ổn định rồi xuống thang đường uống TMP-SMX hoặc quinolone nếu nhạy.'); if (co.esbl && !co.cre && nang) ghi.push('Sốc nhiễm khuẩn hoặc albumin máu thấp (< 2,5 g/dL): chọn meropenem hoặc imipenem thay ertapenem (IDSA 2026).');
      if (inp.vk === 'ampc') ghi.push('Enterobacter cloacae, Klebsiella aerogenes, Citrobacter freundii: có thể bật AmpC trong điều trị; nhiễm khuẩn nặng dùng cefepime (MIC ≤ 8 mg/L, không có ESBL) thay ceftriaxone dù ceftriaxone S (IDSA 2026).');
    }
    if (inp.vk === 'pae') {
      const lo = ['pip-tazo', 'ceftazidime', 'cefepime', 'aztreonam', 'meropenem', 'imipenem', 'ciprofloxacin', 'levofloxacin'];
      const daLam = lo.filter(k => g(k)); if (daLam.length >= 6 && daLam.every(k => g(k) !== 'S')) { co.dtr = true; canhBao.push('P. aeruginosa khó điều trị (DTR): không còn beta-lactam/quinolone nhạy. Ceftazidime-avibactam nếu nhạy, hoặc polymyxin phối hợp; hội chẩn truyền nhiễm.'); }
      if (carb.some(k => g(k) === 'R') && ['pip-tazo', 'cefepime', 'ceftazidime'].some(k => g(k) === 'S')) ghi.push('Kháng carbapenem nhưng còn nhạy beta-lactam khác: dùng beta-lactam đó, truyền kéo dài (IDSA 2026).');
      ghi.push('Beta-lactam với Pseudomonas: truyền kéo dài 3–4 giờ khi nặng.');
    }
    if (inp.vk === 'aba') {
      if (carb.some(k => g(k) === 'R')) { co.crab = true; canhBao.push('A. baumannii kháng carbapenem (CRAB): ampicillin-sulbactam liều cao (sulbactam 9 g/ngày) phối hợp thêm ít nhất 1 thuốc còn nhạy (polymyxin B, minocycline, cefiderocol); không dùng đơn trị. Hội chẩn truyền nhiễm.'); }
    }
    if (inp.vk === 'steno') { ghi.push('S. maltophilia: ưu tiên cefiderocol đơn trị; không có thì phối hợp 2 thuốc còn nhạy (TMP-SMX + levofloxacin hoặc minocycline) (IDSA 2026). Thường là vi khuẩn định cư ở đờm: chỉ điều trị khi có bằng chứng nhiễm khuẩn.'); }
    if (V.gram === '-' && o === 'bung') ghi.push('Ổ bụng: cần phủ kỵ khí. Nếu thuốc chọn không phải piperacillin-tazobactam, carbapenem, amoxicillin-clavulanate hay ampicillin-sulbactam thì thêm metronidazole.');
    // --- xếp loại từng thuốc ---
    const ctx = { t: null, hd: inp.trangThai === 'hd', diUng: inp.diUng || 'khong', qtc: +inp.qtc || 0 };
    let t = null; if (inp.can && (ctx.hd || inp.cr)) { t = than(inp); t.can = +inp.can; t.nhiem = nang || o !== 'da' ? 'nang' : 'vua'; ctx.t = t; }
    const bqEsbl = o === 'bq' && co.esbl ? ['nitrofurantoin', 'tmp-smx'] : []; // IDSA 2026: viêm bàng quang do ESBL
    if (bqEsbl.length) ghi.push('Viêm bàng quang do vi khuẩn nghi sinh ESBL: ưu tiên nitrofurantoin, rồi TMP-SMX nếu nhạy; fosfomycin là thay thế, chỉ cho E. coli (IDSA 2026).');
    const thuTu = [...bqEsbl, ...V.uu.filter(k => !bqEsbl.includes(k)), ...Object.keys(K.THUOC).filter(k => !V.uu.includes(k))];
    const dung = [], han = [], khong = [], chuaLam = [];
    const OL = {}; for (const [k, os, muc, ly] of K.O_LUAT) if (os.includes(o)) OL[k] = [muc, ly];
    const ESBL_HAN = ['pip-tazo', 'cefepime', 'cefop-sul', 'amox-clav', 'ampi-sul'];
    for (const k of thuTu) {
      const T = K.THUOC[k], st = g(k), suy = kq[k] && kq[k].suy;
      if (!T.dt.length) continue;
      if (tn.has(k)) { if (st) khong.push({ k, ten: T.ten, ly: 'Kháng tự nhiên' + (st === 'S' ? ' (phiếu ghi S cũng không dùng)' : '') }); continue; }
      if (V.gram === '+' && ['ceftazidime', 'aztreonam', 'colistin', 'polymyxin-b'].includes(k)) continue;
      if (V.gram === '-' && ['oxacillin', 'vancomycin', 'teicoplanin', 'linezolid', 'daptomycin', 'clindamycin', 'rifampicin'].includes(k)) continue;
      if (!st) { if (V.uu.includes(k)) chuaLam.push(T.ten); continue; }
      if (st === 'R') { khong.push({ k, ten: T.ten, ly: suy || 'Kháng (R)' }); continue; }
      const id = T.dt[0];
      if (ctx.t || ctx.hd) { const ly = biLoai(id, Object.assign({}, ctx, { t: ctx.t || { crcl: 0 } })); if (ly) { khong.push({ k, ten: T.ten, ly: 'Bệnh nhân: ' + ly }); continue; } }
      else if (ctx.diUng !== 'khong') { const ly = biLoai(id, Object.assign({}, ctx, { t: { crcl: 999 } })); if (ly) { khong.push({ k, ten: T.ten, ly: 'Bệnh nhân: ' + ly }); continue; } }
      const ols = OL[k];
      if (ols && ols[0] === 'cam') { khong.push({ k, ten: T.ten, ly: 'Ổ nhiễm: ' + ols[1] }); continue; }
      const lyHan = [];
      if (ols) lyHan.push(ols[1]);
      if (st === 'I') lyHan.push(o === 'bq' ? 'trung gian (I): dùng được cho bàng quang vì thuốc cô đặc trong nước tiểu, dùng liều cao' : 'trung gian (I): chỉ dùng liều cao/truyền kéo dài, ưu tiên thuốc nhạy khác');
      if (co.esbl && o !== 'bq' && ESBL_HAN.includes(k)) lyHan.push('nghi ESBL: không ưu tiên cho nhiễm khuẩn ngoài bàng quang dù S');
      if (inp.vk === 'ampc' && o !== 'bq' && ['ceftriaxone', 'cefotaxime', 'ceftazidime', 'pip-tazo'].includes(k)) lyHan.push('nguy cơ bật AmpC trong điều trị; dùng cefepime');
      if ((inp.vk === 'sau' || inp.vk === 'cons') && !co.mssa && !co.mrsa && carb.includes(k)) lyHan.push('chưa có kết quả oxacillin/cefoxitin: chưa biết có kháng methicillin không, không dùng carbapenem cho tụ cầu');
      if (co.mssa && ['vancomycin', 'teicoplanin', 'daptomycin', 'linezolid'].includes(k)) lyHan.push('MSSA: kém hơn oxacillin/cefazolin, chỉ dùng khi dị ứng beta-lactam');
      if (co.mssa && ['amox-clav', 'ampi-sul', 'pip-tazo', 'ceftriaxone', 'cefuroxime', 'cefotaxime', 'cefepime', 'meropenem', 'imipenem', 'ertapenem', 'cefop-sul'].includes(k)) lyHan.push('MSSA: dùng thuốc phổ hẹp (oxacillin/cefazolin)');
      if (!co.esbl && !co.cre && ['ertapenem', 'meropenem', 'imipenem', 'caz-avi', 'colistin', 'polymyxin-b', 'tigecycline'].includes(k) && (V.gram === '-')) {
        const conHep = V.uu.slice(0, V.uu.indexOf(k)).some(x => g(x) === 'S' && !tn.has(x) && K.THUOC[x].dt.length && !(OL[x] && OL[x][0] === 'cam'));
        if (conHep) lyHan.push('còn thuốc phổ hẹp hơn nhạy: để dành thuốc này');
      }
      if ((inp.vk === 'efa' || inp.vk === 'efm') && g('ampicillin') === 'S' && ['ampi-sul', 'pip-tazo', 'amox-clav', 'imipenem', 'meropenem'].includes(k)) lyHan.push('ampicillin nhạy: dùng ampicillin, không cần phổ rộng hơn');
      if ((inp.vk === 'efa' || inp.vk === 'efm') && g('ampicillin') === 'S' && ['vancomycin', 'teicoplanin', 'linezolid', 'daptomycin'].includes(k)) lyHan.push('ampicillin nhạy: chỉ dùng khi dị ứng penicillin');
      if (inp.vk === 'strep' && (g('penicillin') === 'S' || g('ceftriaxone') === 'S') && ['vancomycin', 'linezolid', 'levofloxacin'].includes(k)) lyHan.push('còn beta-lactam nhạy: chỉ dùng khi dị ứng');
      if ((inp.vk === 'sau' || inp.vk === 'cons') && k === 'tmp-smx' && ['mau', 'phoi'].includes(o)) lyHan.push('kém vancomycin/beta-lactam cho nhiễm khuẩn nặng; dùng cho da mô mềm hoặc xuống thang đường uống theo hội chẩn');
      if (inp.vk === 'steno' && k === 'ceftazidime') lyHan.push('IDSA 2026 không còn khuyến cáo ceftazidime cho S. maltophilia');
      if (co.crab && ['colistin', 'polymyxin-b', 'tigecycline', 'doxycycline', 'amikacin', 'gentamicin', 'levofloxacin', 'tmp-smx'].includes(k)) lyHan.push('CRAB: chỉ dùng phối hợp, không đơn trị');
      const lieuT = t || ctx.hd ? lieu(id, t || { crcl: 0, can: +inp.can || 60 }, ctx.hd) : null;
      if (lieuT) { lieuT.chot = chot(lieuT.lieu, nang); if (lieuT.tinh) { const c = chot(lieuT.tinh, nang); if (c) lieuT.tinh = c.lieu; } }
      const x = { k, id, ten: T.ten, sir: st, suy, mic: inp.mic && inp.mic[k] || null, lieu: lieuT, duong: D.DRUGS[id].duong, ly: lyHan };
      (lyHan.length ? han : dung).push(x);
    }
    if (!dung.length && !han.length) canhBao.push('Không còn thuốc phù hợp trong danh sách: hội chẩn truyền nhiễm, dược lâm sàng; hỏi phòng vi sinh làm thêm kháng sinh mới.');
    if (!t && !ctx.hd) ghi.push('Chưa nhập cân nặng, creatinin: chưa tính liều theo thận.');
    return { vk: V.ten, gram: V.gram, o: (K.O.find(x => x[0] === o) || [o, o])[1], co, de: dung.slice(0, 3), khac: dung.slice(3), han, khong, chuaLam, ghi, canhBao, than: t, nang };
  }
  return { kiemCr, than, lieu, loTrinh, D, VANCO, lichHD, chot, docPhieu, ksd };
});
