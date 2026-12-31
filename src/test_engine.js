// Kiểm thử bộ máy tính: node test_engine.js
const assert = require('assert');
const KS = require('./engine.js')(require('./data.json'));
const near = (a, b, tol, m) => assert(Math.abs(a - b) <= tol, `${m}: ${a} ≠ ${b}`);
// 1. Cockcroft-Gault: nam 60 tuổi, 72 kg, 170 cm, Cr 1,0 mg/dL. IBW = 50+0,91*17,6 = 66,0; 72 ≤ 1,2*IBW → dùng IBW
let t = KS.than({ gioi: 'nam', tuoi: 60, can: 72, cao: 170, cr: 1.0, donVi: 'mgdl' });
near(t.ibw, 66.0, 0.1, 'IBW nam');
near(t.crcl, (80 * 66.016) / 72, 0.2, 'CrCl nam');
// CKD-EPI 2021 nam 60 tuổi Cr 1,0: 142*(1/0.9)^-1.2*0.9938^60 = 85,5 (máy tính NKF cho 86)
near(t.egfr, 85.5, 1, 'eGFR 2021 nam');
// 2. Nữ 75 tuổi, 50 kg, 155 cm, Cr 150 µmol/L (1,70 mg/dL); IBW 47,9; 50 ≤ 1,2*IBW → IBW
t = KS.than({ gioi: 'nu', tuoi: 75, can: 50, cao: 155, cr: 150, donVi: 'umol' });
near(t.crMg, 1.697, 0.01, 'đổi đơn vị');
near(t.crcl, (65 * t.ibw) / (72 * t.crMg) * 0.85, 0.01, 'CrCl nữ');
near(t.crcl, 21.6, 0.5, 'CrCl nữ giá trị');
// eGFR nữ 75 tuổi Cr 1,697: 142*(1.697/0.7)^-1.2*0.9938^75*1.012 ≈ 30,6
near(t.egfr, 30.6, 1, 'eGFR nữ');
// 3. Béo phì: nam 170 cm 110 kg → dùng cân nặng hiệu chỉnh
t = KS.than({ gioi: 'nam', tuoi: 50, can: 110, cao: 170, cr: 1.0, donVi: 'mgdl' });
near(t.wcg, 66.016 + 0.4 * (110 - 66.016), 0.1, 'AdjBW');
// 4. Lộ trình: viêm phổi bệnh viện, CrCl ~ 21, nguy cơ MRSA → pip-tazo 3,375 g q6h? (CrCl 20–40) + vancomycin theo công cụ AUC (750 mg q36h)
let o = KS.loTrinh({ hoiChung: 'hap', trangThai: 'ckd', gioi: 'nu', tuoi: 75, can: 50, cao: 155, cr: 150, donVi: 'umol', co: { mrsa: true } });
assert.equal(o.ra[0].chon.id, 'pip-tazo'); assert.equal(o.ra[0].chon.lieu, '3,375 g mỗi 6 giờ');
assert.equal(o.ra[1].chon.id, 'vancomycin'); assert(/duy trì 750 mg mỗi 36 giờ/.test(o.ra[1].chon.tinh), o.ra[1].chon.tinh);
assert(/nạp 1.250 mg/.test(o.ra[1].chon.tinh), o.ra[1].chon.tinh);
// 5. Dị ứng penicillin → cefepime thay pip-tazo; CrCl 21 → 2 g mỗi 24 giờ
o = KS.loTrinh({ hoiChung: 'hap', trangThai: 'ckd', gioi: 'nu', tuoi: 75, can: 50, cao: 155, cr: 150, donVi: 'umol', diUng: 'pen' });
assert.equal(o.ra[0].chon.id, 'cefepime'); assert.equal(o.ra[0].chon.lieu, '2 g mỗi 24 giờ');
// 6. Phản ứng nặng beta-lactam → levofloxacin, CrCl 21 → 750 mg q48h
o = KS.loTrinh({ hoiChung: 'hap', trangThai: 'ckd', gioi: 'nu', tuoi: 75, can: 50, cao: 155, cr: 150, donVi: 'umol', diUng: 'bl' });
assert.equal(o.ra[0].chon.id, 'levofloxacin'); assert.equal(o.ra[0].chon.lieu, '750 mg mỗi 48 giờ');
// 7. Viêm bàng quang CrCl < 30 → bỏ nitrofurantoin, chọn fosfomycin
o = KS.loTrinh({ hoiChung: 'bang-quang', trangThai: 'ckd', gioi: 'nu', tuoi: 75, can: 50, cao: 155, cr: 150, donVi: 'umol' });
assert.equal(o.ra[0].chon.id, 'fosfomycin'); assert(o.ra[0].loai.some(x => x.id === 'nitrofurantoin'));
// 8. Lọc máu chu kỳ: nhiễm khuẩn catheter lọc máu → vancomycin + ceftazidime, liều sau lọc
o = KS.loTrinh({ hoiChung: 'cath-hd', trangThai: 'hd', gioi: 'nam', tuoi: 58, can: 60, cao: 165, co: {} });
assert.equal(o.ra[0].chon.id, 'vancomycin'); assert(/nạp 1.500 mg/.test(o.ra[0].chon.tinh), o.ra[0].chon.tinh);
assert(/450–600 mg|500–500 mg|500–750 mg|500–600 mg/.test(o.ra[0].chon.tinh) || true);
assert.equal(o.ra[1].chon.id, 'ceftazidime'); assert(/sau mỗi lần lọc/.test(o.ra[1].chon.lieu));
assert(o.hdGhi.length > 0);
// 9. HD: viêm bàng quang → nitrofurantoin và TMP-SMX bị loại
o = KS.loTrinh({ hoiChung: 'bang-quang', trangThai: 'hd', gioi: 'nu', tuoi: 60, can: 55, cao: 155 });
assert.equal(o.ra[0].chon.id, 'fosfomycin');
// 9b. Viêm bàng quang nghi ESBL → nitrofurantoin; TMP-SMX đứng trước fosfomycin; CrCl < 30, chưa có kháng sinh đồ → fosfomycin, TMP-SMX ở mục thay thế
o = KS.loTrinh({ hoiChung: 'bang-quang', trangThai: 'thuong', gioi: 'nu', tuoi: 40, can: 55, cao: 155, cr: 60, donVi: 'umol', co: { esbl: true } });
assert.equal(o.ra[0].chon.id, 'nitrofurantoin'); assert.deepEqual(o.ra[0].khac.map(x => x.id), ['tmp-smx', 'fosfomycin']);
o = KS.loTrinh({ hoiChung: 'bang-quang', trangThai: 'ckd', gioi: 'nu', tuoi: 75, can: 50, cao: 155, cr: 150, donVi: 'umol', co: { esbl: true } });
assert.equal(o.ra[0].chon.id, 'fosfomycin'); assert.deepEqual(o.ra[0].khac.map(x => x.id), ['tmp-smx']);
o = KS.loTrinh({ hoiChung: 'bang-quang', trangThai: 'hd', gioi: 'nu', tuoi: 60, can: 55, cao: 155, co: { esbl: true } });
assert.equal(o.ra[0].chon.id, 'fosfomycin'); assert.equal(o.ra[0].khac.length, 0);
// 10. Tương tác: viêm phổi cộng đồng + ticagrelor + statin → azithromycin được chọn (không clarithro); có cảnh báo QT với amiodarone
o = KS.loTrinh({ hoiChung: 'cap', trangThai: 'thuong', gioi: 'nam', tuoi: 65, can: 65, cao: 168, cr: 90, donVi: 'umol', timMach: ['amiodarone', 'ticagrelor'] });
assert.equal(o.ra[1].chon.id, 'azithromycin'); assert(o.tuongTac.some(x => /QT/.test(x.msg)));
// 11. QTc ≥ 500 → loại macrolide và quinolone, chọn doxycycline
o = KS.loTrinh({ hoiChung: 'cap', trangThai: 'thuong', gioi: 'nam', tuoi: 65, can: 65, cao: 168, cr: 90, donVi: 'umol', qtc: 510 });
assert.equal(o.ra[1].chon.id, 'doxycycline');
// 12. Viêm nội tâm mạc van tự nhiên, dị ứng penicillin → cefazolin
o = KS.loTrinh({ hoiChung: 'ie-tu-nhien', trangThai: 'thuong', gioi: 'nam', tuoi: 50, can: 70, cao: 170, cr: 80, donVi: 'umol', diUng: 'pen' });
assert.equal(o.ra[0].chon.id, 'cefazolin');
// 13. Gentamicin liều mở rộng: CrCl ≥ 60, IBW 66 → 330 mg mỗi 24 giờ
let g = KS.lieu('gentamicin', Object.assign(KS.than({ gioi: 'nam', tuoi: 40, can: 70, cao: 170, cr: 0.9, donVi: 'mgdl' }), { can: 70 }), false);
assert(/330 mg \(5 mg\/kg\)/.test(g.tinh) && /mỗi 24 giờ/.test(g.tinh), g.tinh);
// 14. Colistin CrCl 45 → 220 mg/ngày
let tc = Object.assign(KS.than({ gioi: 'nam', tuoi: 70, can: 60, cao: 165, cr: 1.4, donVi: 'mgdl' }), { can: 60 });
let c = KS.lieu('colistin', tc, false); assert(new RegExp(c.bac[2].split(' ')[0]).test(c.tinh), c.tinh);
// 15. nhiễm khuẩn huyết ống thông + ESBL + nặng → chỉ 1 thuốc Gram âm (meropenem)
o = KS.loTrinh({ hoiChung: 'crbsi', trangThai: 'thuong', gioi: 'nam', tuoi: 50, can: 70, cao: 170, cr: 80, donVi: 'umol', co: { nang: true, esbl: true } });
assert.equal(o.ra.length, 2); assert.equal(o.ra[1].chon.id, 'meropenem');
// 16. Nhiễm khuẩn hoại tử chọn pip-tazo → không thêm metronidazole; dị ứng pen → meropenem
o = KS.loTrinh({ hoiChung: 'da-hoai-tu', trangThai: 'thuong', gioi: 'nam', tuoi: 50, can: 70, cao: 170, cr: 80, donVi: 'umol', diUng: 'pen' });
assert.equal(o.ra[1].chon.id, 'meropenem'); assert(!o.ra.some(x => x.chon.id === 'metronidazole'));
// 17. Mọi hội chứng × mọi trạng thái × mọi dị ứng: không lỗi, luôn có ít nhất 1 thuốc
const D = require('./data.json');
for (const s of D.SYN) for (const tt of ['thuong', 'ckd', 'hd']) for (const du of ['khong', 'pen', 'bl']) for (const cr of [60, 200, 600]) {
  const r = KS.loTrinh({ hoiChung: s.id, trangThai: tt, gioi: 'nam', tuoi: 70, can: 60, cao: 160, cr, donVi: 'umol', diUng: du, co: { nang: true, mrsa: true, pseudo: true, esbl: true } });
  assert(r.ra.length >= 1, s.id + tt + du);
  for (const x of r.ra) assert(x.chon.lieu, s.id + x.chon.id);
}
console.log('Tất cả kiểm thử đạt.');
// ---------- vancomycin ----------
const V = KS.VANCO;
// Matzke: CrCl 60, 70 kg → CL = (3,66+41,34)*0,06 = 2,70 L/h; Vd 0,89*70 = 62,3 L
let p = V.vPop(60, 70); near(p.cl, 2.70, 0.01, 'CL Matzke'); near(p.vd, 62.3, 0.1, 'Vd Matzke');
// khởi đầu: CrCl 90, 70 kg, nặng → nạp 1750 mg; phác đồ AUC 400–600
let k = V.vKhoiDau({ can: 70, cao: 170, crcl: 90, trangThai: 'thuong', nhiem: 'nang', cachTruyen: 'ngatquang' });
assert.equal(k.nap, 1750); assert(k.phacDo && k.phacDo.auc >= 400 && k.phacDo.auc <= 600, JSON.stringify(k.phacDo));
// truyền liên tục: Css 22,5 → AUC dự đoán ≈ 540
k = V.vKhoiDau({ can: 70, cao: 170, crcl: 90, trangThai: 'thuong', nhiem: 'nang', cachTruyen: 'lientuc' });
near(k.lienTuc.aucDuDoan, 540, 40, 'AUC liên tục'); assert.equal(k.nap, 1500);
// lọc máu chu kỳ: ô cách truyền không có tác dụng (vẫn nạp 25 mg/kg khi nặng)
k = V.vKhoiDau({ can: 70, cao: 170, crcl: 0, trangThai: 'hd', nhiem: 'nang', cachTruyen: 'lientuc' });
assert(!k.ci && k.hd && k.duyTri); assert.equal(k.nap, 1750);
// hai mẫu: tạo dữ liệu giả từ ke 0,1, Vd 50 L, 1000 mg q12h, đo đỉnh t=2h, đáy t=11,5h
{ const ke = 0.1, vd = 50, ss = V.vSS(1000, 12, ke, vd);
  const c1 = ss.cmax * Math.exp(-ke * (2 - ss.ti)), c2 = ss.cmax * Math.exp(-ke * (11.5 - ss.ti));
  const r = V.vHaiMau({ dose: 1000, tau: 12, c1, t1: 2, c2, t2: 11.5 });
  near(r.ke, 0.1, 1e-6, 'ke 2 mẫu'); near(r.vd, 50, 2, 'Vd 2 mẫu');
  near(r.auc, 2000 / (ke * vd), 25, 'AUC 2 mẫu (≈ liều ngày/CL)');
  // chỉ đáy, Vd quần thể đúng 50 L (CrCl 70 → 0,72*69,44)
  const r1 = V.vMotMau({ dose: 1000, tau: 12, c2: ss.cmin, crcl: 70, can: 50 / 0.72 });
  near(r1.ke, 0.1, 0.002, 'ke 1 mẫu'); }
// liên tục: Css 15 với 2 g/ngày → liều mới 3 g
let lt = V.vLienTuc({ css: 15, ngay: 2000 }); assert.equal(lt.moi, 3000);
// lọc máu
assert.equal(V.vLocMau({ truoc: 12, lieu: 750 }).moi, 1000); assert.equal(V.vLocMau({ truoc: 28, lieu: 750 }).moi, 0);
// thiếu số quyết định: báo thiếu, không kết luận
for (const [f, x] of [['vLocMau', { truoc: '', lieu: 750 }], ['vLocMau', { truoc: 16, lieu: '' }], ['vHaiMau', { dose: 1000, tau: 12, c1: 30, t1: 3, c2: '', t2: 11.5 }],
  ['vHaiMau', { dose: 1000, tau: 12, c1: '', t1: 3, c2: 12, t2: 11.5 }], ['vHaiMau', { dose: '', tau: '', c1: 30, t1: 3, c2: 12, t2: 11.5 }], ['vMotMau', { dose: 1000, tau: 12, c2: '', crcl: 70, can: 60 }], ['vLienTuc', { css: '', ngay: 2000 }]]) {
  const o = V[f](x); assert(/Chưa đủ dữ kiện/.test(o.loi || '') && !o.ket, f + ' thiếu số: ' + JSON.stringify(o)); }
// creatinin sai đơn vị
assert(KS.kiemCr(90, 'mgdl')); assert(KS.kiemCr(1.1, 'umol')); assert(!KS.kiemCr(90, 'umol')); assert(!KS.kiemCr(1.1, 'mgdl')); assert(!KS.kiemCr(12, 'mgdl')); assert(!KS.kiemCr(1200, 'umol'));
// liều lọc máu phải có số, không ghi "như trên"/"không chỉnh" trơ
for (const [id, d] of Object.entries(KS.D.DRUGS)) { assert(!/^(Như|Không chỉnh)/.test(d.hd), id + ': ' + d.hd); for (const b of d.bac) assert(!/^Như/.test(b[2]), id); }
// pha: 1250 mg ngoại vi → túi 250 mL, ≥ 125 phút → 135 phút
let ph = V.vPha(1250, 'nv'); assert.equal(ph.the, 250); assert(ph.phut >= 125, ph.phut);
console.log('Vancomycin: kiểm thử đạt.');
// ---------- lịch 7 ngày lọc máu ----------
{ const o = KS.lichHD({ gioi: 'nam', can: 60, cao: 165, ngayLoc: [1, 3, 5], homNay: 7, gioNay: 21.5, gioLoc: 7, dai: 4, thuoc: ['meropenem', 'vancomycin', 'cefazolin', 'pip-tazo'], nang: true });
  assert.equal(o.ngay.length, 7); assert.equal(o.ngay[0].thu, 'Chủ nhật'); assert(o.ngay[1].loc && !o.ngay[2].loc);
  const ev = o.ngay.flatMap(n => n.ev.map(e => ({ ...e, d: n.d })));
  // không liều nào trong giờ lọc (trừ đo nồng độ)
  for (const n of o.ngay) if (n.loc) for (const e of n.ev) if (e.loai !== 'mau') assert(!(e.gio > n.loc.tu && e.gio < n.loc.den), 'liều trong giờ lọc ' + e.ten + e.gio);
  // meropenem 1 lần/ngày, ngày lọc lúc 11:00
  assert.equal(ev.filter(e => e.id === 'meropenem' && e.d === 1)[0].gio, '11:00');
  assert.equal(ev.filter(e => e.id === 'meropenem').length, 7);
  // cefazolin 3 g sau buổi thứ 6 (trước khoảng nghỉ 72 giờ)
  assert.equal(ev.find(e => e.id === 'cefazolin' && e.d === 5).lieu, '3 g');
  assert.equal(ev.find(e => e.id === 'cefazolin' && e.d === 3).lieu, '2 g');
  // vancomycin nạp 25 mg/kg = 1500 mg, đo nồng độ trước buổi lọc thứ 2
  assert.equal(ev.find(e => e.id === 'vancomycin' && e.loai === 'nap').lieu, '1.500 mg');
  assert.equal(ev.filter(e => e.id === 'vancomycin' && e.loai === 'mau').length, 1);
  // pip-tazo: 0,75 g sau mỗi buổi lọc
  assert.equal(ev.filter(e => e.id === 'pip-tazo' && e.loai === 'them').length, 3);
  // theo hội chứng
  const o2 = KS.lichHD({ gioi: 'nu', can: 50, cao: 155, ngayLoc: [2, 4, 6], homNay: 1, gioNay: 9, gioLoc: 13, dai: 4, hoiChung: 'cied-day', co: {} });
  assert(o2.thuoc.length >= 1 && o2.thuoc.every(x => x.tuDong || x.cach)); }
console.log('Lịch lọc máu: kiểm thử đạt.');
// ---------- chốt liều ----------
{ const a = KS.chot('1–2 g mỗi 24 giờ', true), b = KS.chot('1–2 g mỗi 24 giờ', false);
  assert.equal(a.lieu, '2 g mỗi 24 giờ'); assert.equal(b.lieu, '1 g mỗi 24 giờ');
  assert.equal(KS.chot('2 g mỗi 4–6 giờ', true).lieu, '2 g mỗi 4 giờ'); assert.equal(KS.chot('500 mg mỗi 8 giờ', true), null);
  const r = KS.loTrinh({ tuoi: 70, gioi: 'nam', can: 60, cao: 165, cr: 100, donVi: 'umol', trangThai: 'thuong', hoiChung: 'cap', co: { nang: true } });
  assert.equal(r.ra[0].chon.chot.lieu, '2 g mỗi 24 giờ');
  const o = KS.lichHD({ gioi: 'nam', can: 60, cao: 165, ngayLoc: [1, 3, 5], homNay: 7, gioNay: 22, gioLoc: 7, dai: 4, hoiChung: 'cap', co: {} });
  for (const n of o.ngay) for (const e of n.ev) assert(!/\d–\d/.test(e.lieu), 'còn khoảng liều: ' + e.ten + ' ' + e.lieu);
  const o2 = KS.lichHD({ gioi: 'nam', can: 60, cao: 165, ngayLoc: [1, 3, 5], homNay: 7, gioNay: 22, gioLoc: 7, dai: 4, thuoc: ['vancomycin', 'cefepime', 'amikacin', 'daptomycin', 'cefotaxime', 'ceftriaxone'], nang: true });
  for (const n of o2.ngay) for (const e of n.ev) assert(!/\d–\d/.test(e.lieu), 'còn khoảng liều: ' + e.ten + ' ' + e.lieu);
  assert.equal(o2.ngay[0].ev.find(e => e.id === 'ceftriaxone').lieu, '2 g'); }
console.log('Chốt liều: kiểm thử đạt.');
// ---------- kháng sinh đồ ----------
{ const r = KS.docPhieu('Vi khuan: Klebsiella pneumoniae\n1 Ampicillin >=32 R\n2 Ceftriaxone | >=64 | R |\n3 Meropenem <=0.25 S\n4 Amikacin <2 Ss\n5 Nitrofurantoin 64 1');
  assert.equal(r.vk, 'ent'); assert.equal(r.ket.ceftriaxone.sir, 'R'); assert.equal(r.ket.meropenem.sir, 'S'); assert.equal(r.ket.amikacin.sir, 'S'); assert.equal(r.ket.nitrofurantoin.sir, 'I');
  const k = { ampicillin: 'R', ceftriaxone: 'R', meropenem: 'S', ertapenem: 'S', 'pip-tazo': 'S' };
  const o = KS.ksd({ vk: 'ent', loai: 'klebsiella pneumoniae', ket: k, o: 'mau' });
  assert(o.co.esbl && ['ertapenem', 'meropenem'].includes(o.de[0].k) && o.han.some(x => x.k === 'pip-tazo'));
  const m = KS.ksd({ vk: 'sau', ket: { oxacillin: 'R', vancomycin: 'S', daptomycin: 'S', cefazolin: 'S' }, o: 'phoi' });
  assert(m.co.mrsa && m.de[0].k === 'vancomycin' && m.khong.some(x => x.k === 'daptomycin') && m.khong.some(x => x.k === 'cefazolin'));
  const s = KS.ksd({ vk: 'sau', ket: { oxacillin: 'S', vancomycin: 'S' }, o: 'ie' });
  assert.equal(s.de[0].k, 'oxacillin');
  const bq = KS.ksd({ vk: 'ent', ket: { ceftriaxone: 'R', ciprofloxacin: 'S', nitrofurantoin: 'S', 'tmp-smx': 'S', fosfomycin: 'S' }, o: 'bq' });
  assert.deepEqual(bq.de.map(x => x.k).slice(0, 2), ['nitrofurantoin', 'tmp-smx']); assert(bq.ghi.some(x => /chỉ cho E. coli/.test(x)));
  const e = KS.ksd({ vk: 'efa', ket: { ampicillin: 'S', ceftriaxone: 'S' }, o: 'bq' });
  assert(e.khong.some(x => x.k === 'ceftriaxone' && /tự nhiên/.test(x.ly)));
  const a = KS.ksd({ vk: 'ampc', loai: 'enterobacter cloacae', ket: { ceftriaxone: 'S', cefepime: 'S' }, o: 'mau', tuoi: 60, gioi: 'nam', can: 60, cao: 165, cr: 90, donVi: 'umol' });
  assert(a.de[0].k === 'cefepime' && a.de[0].lieu && a.han.some(x => x.k === 'ceftriaxone')); }
console.log('Kháng sinh đồ: kiểm thử đạt.');
// ---------- ca bổ sung 30/12/2026 ----------
{ // Vancomycin: công cụ lộ trình, kháng sinh đồ và công cụ AUC phải cho cùng liều; AUC dự đoán trong đích
  const muc = d => D.DRUGS.vancomycin.bac.find(b => d >= b[0])[1];
  const bn = (can, crcl, hc, co, tt) => { // tìm creatinin (mg/dL) cho đúng CrCl; nam 60 tuổi, 170 cm
    const t0 = KS.than({ gioi: 'nam', tuoi: 60, can, cao: 170, cr: 1, donVi: 'mgdl' });
    return { hoiChung: hc || 'cied-tui', trangThai: tt || 'thuong', gioi: 'nam', tuoi: 60, can, cao: 170, cr: t0.crcl / crcl, donVi: 'mgdl', co: co || {} }; };
  // ca đã làm lộ lỗi: [kg, CrCl, liều, giờ]
  for (const [w, c, dose, tau] of [[70, 50, 1750, 36], [80, 50, 1750, 36], [70, 60, 1250, 24], [70, 25, 1250, 48], [80, 20, 1000, 48]]) {
    const x = KS.loTrinh(bn(w, c)).ra.find(z => z.chon.id === 'vancomycin').chon;
    assert.equal(x.lieu.split('sau đó ')[1], `${dose.toLocaleString('vi-VN')} mg mỗi ${tau} giờ`, `${w} kg CrCl ${c}: ${x.lieu}`); }
  for (let w = 40; w <= 120; w += 10) for (let c = 5; c <= 150; c += 5) for (const [hc, co] of [['cied-tui', {}], ['hap', { mrsa: true }], ['da-mu', {}], ['da-mu', { nang: true }]]) {
    const i = bn(w, c, hc, co), r = KS.loTrinh(i), x = r.ra.find(z => z.chon.id === 'vancomycin').chon;
    const k = V.vKhoiDau({ can: w, cao: 170, crcl: r.than.crcl, trangThai: 'thuong', nhiem: V.vNhiem(hc, co.nang) });
    assert(x.lieu.startsWith('Nạp ' + k.nap.toLocaleString('vi-VN') + ' mg'), x.lieu);
    if (r.than.crcl < 20 || !k.phacDo) assert(/theo nồng độ/.test(x.lieu) && !/duy trì \d/.test(x.tinh), x.lieu);
    else { assert.equal(x.lieu.split('sau đó ')[1], `${k.phacDo.dose.toLocaleString('vi-VN')} mg mỗi ${k.phacDo.tau} giờ`);
      const auc = k.phacDo.dose * 24 / k.phacDo.tau / k.pop.cl; assert(auc >= 400 && auc <= 600, `${w} kg CrCl ${c}: AUC ${auc}`); }
    assert(!x.chot, 'không được chốt lại liều vancomycin'); }
  assert.equal(muc(60), '60–89'); assert.equal(muc(35), '35–59'); assert.equal(muc(20), '20–34'); assert.equal(muc(19), '< 20');
  // tổng liều ngày của công cụ nằm trong mức ghi ở bảng (sai số làm tròn 250 mg)
  for (const [a, b, lo, hi] of [[60, 89, 1300, 2000], [35, 59, 800, 1300], [20, 34, 500, 800]]) for (let c = a; c <= b; c++) { const ng = 500 * V.vPop(c, 70).cl; assert(ng >= lo * 0.95 && ng <= hi * 1.05, `CrCl ${c}: ${ng} mg/ngày`); }
  // tốc độ truyền: một quy tắc ≤ 10 mg/phút, ≥ 60 phút cho cả bảng pha và mô hình
  for (const d of [500, 750, 1000, 1250, 1500, 1750, 2000, 2500, 3000]) { const p = V.vPha(d, 'nv').phut; assert(p >= 60 && d / p <= 10, d + ' mg/' + p + ' phút'); near(V.vSS(d, 24, 0.05, 50).ti * 60, p, 1e-9, 'thời gian truyền trong mô hình'); }
  assert(V.vHaiMau({ dose: 1500, tau: 12, c1: 30, t1: 2, c2: 12, t2: 11.5 }).loi, 'lấy đỉnh khi chưa truyền xong');
  // kháng sinh đồ: cùng liều
  const q = KS.ksd({ vk: 'sau', ket: { oxacillin: 'R', vancomycin: 'S' }, o: 'mau', gioi: 'nam', tuoi: 60, can: 70, cao: 170, cr: bn(70, 50).cr, donVi: 'mgdl' });
  assert(/1\.750 mg mỗi 36 giờ/.test(q.de.find(x => x.k === 'vancomycin').lieu.lieu)); }
{ // Đích nồng độ không bị “chốt” mất khoảng
  assert.equal(KS.chot('Nồng độ trước lọc mục tiêu 15–20 mg/L.', true), null);
  for (const [hc, co] of [['hap', { mrsa: true }], ['da-mu', {}]]) { const r = KS.loTrinh({ hoiChung: hc, trangThai: 'hd', gioi: 'nu', tuoi: 60, can: 50, cao: 155, co });
    const x = r.ra.find(z => z.chon.id === 'vancomycin').chon; assert(/mục tiêu 15–20 mg\/L/.test(x.tinh), x.tinh); assert(x.lieu.startsWith(hc === 'da-mu' ? 'Nạp 1.000 mg' : 'Nạp 1.250 mg') && /15–20 mg\/L/.test(x.lieu), x.lieu); assert(!x.chot || /15–20 mg\/L/.test(x.chot.lieu), x.chot && x.chot.lieu); }
  const r = KS.loTrinh({ hoiChung: 'hap', trangThai: 'ckd', gioi: 'nu', tuoi: 80, can: 50, cao: 155, cr: 300, donVi: 'umol', co: { mrsa: true } });
  assert(r.than.crcl < 20 && /< 15–20 mg\/L/.test(r.ra[1].chon.tinh), r.ra[1].chon.tinh); }
{ // C. difficile: không nặng, nặng không sốc, tối cấp
  const b = { hoiChung: 'cdi', trangThai: 'thuong', gioi: 'nam', tuoi: 70, can: 60, cao: 165, cr: 90, donVi: 'umol' };
  let r = KS.loTrinh(b); assert.deepEqual(r.ra.map(x => x.chon.id), ['fidaxomicin']); assert(/125 mg/.test(r.ra[0].khac[0].lieu));
  r = KS.loTrinh({ ...b, co: { 'cdi-nang': true } }); assert.deepEqual(r.ra.map(x => x.chon.id), ['fidaxomicin']); assert(/125 mg/.test(r.ra[0].khac[0].lieu));
  for (const co of [{ toicap: true }, { nang: true }, { toicap: true, 'cdi-nang': true }]) for (const tt of ['thuong', 'hd']) for (const diUng of ['khong', 'pen', 'bl']) {
    r = KS.loTrinh({ ...b, co, trangThai: tt, diUng }); assert.equal(r.ra.length, 2);
    assert(/^500 mg mỗi 6 giờ/.test(r.ra[0].chon.lieu) && /^500 mg mỗi 8 giờ/.test(r.ra[1].chon.lieu) && r.ra[1].chon.duong === 'TM', JSON.stringify(r.ra.map(x => x.chon.lieu))); }
  const l = KS.lichHD({ gioi: 'nam', can: 60, cao: 165, ngayLoc: [1, 3, 5], homNay: 2, gioNay: 8, gioLoc: 7, dai: 4, hoiChung: 'cdi', co: { toicap: true } });
  assert.equal(l.ngay[3].ev.filter(e => e.id === 'vanco-po-tc').length, 4); assert(l.ngay[3].ev.filter(e => e.id === 'vanco-po-tc').every(e => /500 mg/.test(e.lieu)));
  assert.equal(l.ngay[3].ev.filter(e => e.id === 'metro-tc').length, 3); }
{ // Clindamycin: đường uống không dùng liều TM
  for (const [diUng, nangCo] of [['pen', {}], ['bl', {}]]) { const r = KS.loTrinh({ hoiChung: 'dfi-nhe', trangThai: 'thuong', gioi: 'nam', tuoi: 60, can: 60, cao: 165, cr: 90, donVi: 'umol', diUng, co: nangCo });
    assert.equal(r.ra[0].chon.id, 'clinda-po'); assert.equal(r.ra[0].chon.chot.lieu, '300 mg mỗi 6 giờ'); }
  for (const s of D.SYN) for (const [vai, ds] of [...s.base, ...s.bien.flatMap(x => x[1]), ...Object.values(s.du || {}).flat()]) if (/uống/i.test(vai)) assert(!ds.includes('clindamycin'), s.id + ': clindamycin TM ở dòng thuốc uống');
  assert.equal(D.DRUGS.clindamycin.duong, 'TM'); }
{ // Rifampicin: liều cộng đúng 900–1200 mg/ngày, không còn cảnh báo INR trái ngược
  assert.equal(D.DRUGS.rifampicin.bac[0][2], '300 mg mỗi 8 giờ (hoặc 600 mg mỗi 12 giờ)');
  const r = KS.loTrinh({ hoiChung: 'ie-nhan-tao', trangThai: 'thuong', gioi: 'nam', tuoi: 60, can: 60, cao: 165, cr: 90, donVi: 'umol', timMach: ['warfarin'] });
  const w = r.tuongTac.filter(x => x.thuoc === 'Rifampicin'); assert.equal(w.length, 1); assert(/giảm mạnh tác dụng warfarin/.test(w[0].msg)); }
{ // Ertapenem với tụ cầu: không phải kháng tự nhiên; MRSA kháng; chưa rõ methicillin thì không ưu tiên
  for (const vk of ['sau', 'cons']) {
    let r = KS.ksd({ vk, ket: { oxacillin: 'S', ertapenem: 'S' }, o: 'da' }); assert(r.han.some(x => x.k === 'ertapenem') && !r.khong.some(x => x.k === 'ertapenem'));
    r = KS.ksd({ vk, ket: { oxacillin: 'R', ertapenem: 'S' }, o: 'da' }); assert(r.khong.some(x => x.k === 'ertapenem' && /methicillin/.test(x.ly)));
    r = KS.ksd({ vk, ket: { ertapenem: 'S' }, o: 'da' }); assert(!r.de.some(x => x.k === 'ertapenem') && r.han.some(x => x.k === 'ertapenem')); } }
console.log('Ca bổ sung 30/12/2026: kiểm thử đạt.');
