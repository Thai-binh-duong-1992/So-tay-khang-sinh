# -*- coding: utf-8 -*-
"""Tạo bản web từ cùng nguồn nội dung (chạy sau build.py và node pdf.js)."""
import re, json, html, pathlib, shutil
import build as B
import export
ROOT = B.ROOT; OUT = ROOT/'web'; OUT.mkdir(exist_ok=True)
CACHE = 'sotay-khangsinh-v13'
VAR = {k: f'var(--{k})' for k in ['navy2', 'A', 'B', 'C', 'D', 'E', 'F']}
css = (ROOT/'web.css').read_text()
css += '''
.paper .box-s{display:inline-block;font-size:12px;font-weight:800;padding:0 6px;border-radius:4px}
.paper .warn-s{background:#fdecea;color:#b3261e;border-left:4px solid #b3261e}.paper .key-s{background:#e8eef6;color:#16324f;border-left:4px solid #16324f}
.paper .qrbox{display:grid;grid-template-columns:150px 1fr;gap:16px;align-items:center;border:1px solid var(--ln);border-radius:12px;padding:14px;margin:8px 0 14px}
.paper .qrbox svg{width:150px;height:150px;background:#fff;border-radius:8px}
@media (max-width:600px){.paper .qrbox{grid-template-columns:1fr}}
.paper .fb.fill a.xt{color:#fff}
.paper p.mo{font-style:italic;color:var(--mut)}
.paper .dz{color:var(--mut);font-weight:400}
.paper .alt{color:var(--mut);font-size:.88em;font-weight:400}
.paper tr.grp td{background:var(--hi)!important;font-weight:800;color:var(--c);font-size:.9em}
.gotool{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin:4px 0 12px;padding:0 16px;border-radius:10px;background:var(--F);color:#fff;font-weight:700;text-decoration:none;border:0;cursor:pointer;font-size:15px}
/* ---- công cụ tính ---- */
.view .paper{--card:#fff;--ln:#d5dbe3;--mut:#5b6675;--hi:#e8eef6;--gh:#16324f;--ink:#1b2430;--bg:#f4f6f9;color-scheme:light}
.tool{display:grid;gap:14px}
.tool fieldset{border:1px solid var(--ln);border-radius:12px;padding:12px 14px;margin:0;background:var(--card)}
.tool legend{font-weight:800;color:var(--gh);padding:0 6px;font-size:14px;text-transform:uppercase;letter-spacing:.04em}
.tool .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.tool label.f{display:flex;flex-direction:column;gap:4px;font-size:14px;font-weight:600;color:var(--ink)}
.tool input[type=number],.tool input[data-so],.tool select{height:44px;font-size:16px;border:1px solid var(--ln);border-radius:10px;padding:0 10px;background:var(--bg);color:var(--ink);width:100%}
.tool .row{display:flex;gap:8px}
.tool .row select{max-width:110px}
.tool .ck{display:flex;gap:10px;align-items:flex-start;font-size:14px;line-height:1.4;padding:8px 10px;border:1px solid var(--ln);border-radius:10px;background:var(--bg);color:var(--ink);cursor:pointer}
.tool .ck input{width:20px;height:20px;flex:none;margin:0}
.tool .seg{display:flex;border:1px solid var(--ln);border-radius:10px;overflow:hidden}
.tool .seg label{flex:1;text-align:center;padding:10px 6px;cursor:pointer;font-weight:600;font-size:14px;background:var(--bg);color:var(--ink)}
.tool .seg input{position:absolute;opacity:0;pointer-events:none}
.tool .seg label:has(input:checked){background:var(--F);color:#fff}
.tool .hint{font-size:13px;color:var(--mut);margin:6px 0 0}
.tool .acts{display:flex;flex-wrap:wrap;gap:10px}
.tool button.go{height:48px;padding:0 22px;border-radius:12px;border:0;background:var(--F);color:#fff;font-weight:800;font-size:16px;cursor:pointer}
.tool button.sec{height:48px;padding:0 16px;border-radius:12px;border:1px solid var(--ln);background:var(--card);color:var(--ink);font-weight:600;cursor:pointer}
.out{margin-top:6px}
.out .card{border:1px solid var(--ln);border-radius:12px;padding:12px 14px;margin:12px 0;background:var(--card)}
.out h3{margin:0 0 8px;font-size:17px;color:var(--gh)}
.out .kv{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px}
.out .kv div{background:var(--bg);border-radius:10px;padding:8px 10px}
.out .kv b{display:block;font-size:20px;color:var(--ink)}
.out .kv small{color:var(--mut);font-size:12.5px}
.out .rx{border-left:5px solid var(--F);background:var(--bg);border-radius:10px;padding:10px 12px;margin:10px 0}
.out .rx.them{border-left-color:var(--A)}
.out .rx .v{font-size:12.5px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:var(--mut)}
.out .rx .n{font-size:18px;font-weight:800;color:var(--ink);margin:2px 0}
.out .rx .d{font-weight:600;color:var(--ink)}
.out .rx .c{margin-top:4px;color:var(--ink)}
.out .rx .m{font-size:13px;color:var(--mut)}
.out .rx details{margin-top:6px;font-size:14px;color:var(--ink)}
.out .rx summary{cursor:pointer;color:var(--A);font-weight:600}
.out .wa{background:#fdecea;color:#7a1712!important;border-left:5px solid #b3261e;border-radius:10px;padding:10px 12px;margin:8px 0}
.out .in{background:#fff8e6;color:#5c4300!important;border-left:5px solid #e0a100;border-radius:10px;padding:10px 12px;margin:8px 0}
.out ul{margin:6px 0;padding-left:20px}
.vtabs{display:flex;gap:6px;margin:0 0 12px;border-bottom:2px solid var(--ln)}
.vtabs button{flex:1;min-height:46px;border:0;background:none;color:var(--mut);font-weight:700;font-size:15px;cursor:pointer;border-bottom:3px solid transparent;margin-bottom:-2px}
.vtabs button[aria-selected=true]{color:var(--F);border-bottom-color:var(--F)}
#vtool [hidden],#ltool [hidden],#ktool [hidden]{display:none!important}
.tool input[type=text],.tool textarea{font-size:16px;border:1px solid var(--ln);border-radius:10px;padding:10px;background:var(--bg);color:var(--ink);width:100%;box-sizing:border-box}
.tool input[type=text]{height:44px}
.tool details.gt{margin-top:10px}
.tool details.gt summary{font-weight:700;color:var(--gh);cursor:pointer;padding:6px 0}
.tool label.btnf{display:inline-flex;align-items:center;cursor:pointer}
.tool label.go.btnf{height:48px;padding:0 22px;border-radius:12px;background:var(--F);color:#fff;font-weight:800;font-size:16px}
.tool label.sec.btnf{height:48px;padding:0 16px;border-radius:12px;border:1px solid var(--ln);background:var(--card);color:var(--ink);font-weight:600}
.kst{font-size:14.5px;color:var(--ink);margin:8px 0 0}
.kxem{max-width:100%;max-height:260px;border-radius:10px;border:1px solid var(--ln);margin-top:8px}
.kluoi{margin-top:8px}
.kr{display:flex;justify-content:space-between;gap:10px;align-items:center;padding:8px 6px;border-bottom:1px solid var(--ln);color:var(--ink)}
.kr.ocr{background:#fff8e6}
.kr small{display:block;color:var(--mut);font-size:12px;word-break:break-word}
.kr .mic,.out .mic{font-size:12.5px;color:var(--mut);white-space:nowrap}
.sir{display:flex;flex:none;border:1px solid var(--ln);border-radius:10px;overflow:hidden}
.sir button{width:40px;height:40px;border:0;border-left:1px solid var(--ln);background:var(--bg);color:var(--ink);font-weight:800;font-size:16px;cursor:pointer}
.sir button:first-child{border-left:0}
.sir button.on[data-v=S]{background:#15803d;color:#fff}
.sir button.on[data-v=I]{background:#d97706;color:#fff}
.sir button.on[data-v=R]{background:#b3261e;color:#fff}
.sir button.on.x{background:var(--ln)}
.out .card.ok{border-left:5px solid #15803d}
.out .card.bad{border-left:5px solid #b3261e;background:#fdecea;color:#7a1712}
.out .card.bad h3{color:#7a1712}
.out .tag.s{background:#15803d}
.out ol{margin:6px 0;padding-left:22px}
.out .lk{font-weight:600;color:var(--ink)}
.out ol li,.out .card ul li{margin:6px 0}
.out .ld{border:1px solid var(--ln);border-radius:10px;margin:10px 0;overflow:hidden}
.out .ld .lh{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 12px;background:var(--hi);color:var(--ink)}
.out .ld.loc .lh{background:#e3f1ef}
.out .tag{font-size:12.5px;font-weight:800;padding:2px 8px;border-radius:6px;background:var(--F);color:#fff;white-space:nowrap}
.out .tag.n{background:transparent;color:var(--mut);border:1px solid var(--ln)}
.out .le{display:grid;grid-template-columns:56px 1fr;gap:8px;padding:7px 12px;border-top:1px solid var(--ln);color:var(--ink);font-size:15px}
.out .le .lg{font-weight:800;font-variant-numeric:tabular-nums}
.out .le.nap{background:#fff6e0}.out .le.them{background:#eef4fb}.out .le.mau{background:#fdecea}
.out .le small{color:var(--mut)}
.tool .dn{grid-template-columns:repeat(auto-fit,minmax(100px,1fr))}
.tool input[type=time]{height:44px;font-size:16px;border:1px solid var(--ln);border-radius:10px;padding:0 10px;background:var(--bg);color:var(--ink);width:100%}
.out details.gt{margin-top:10px;background:#f3f7fb;border-radius:10px;padding:8px 12px;color:var(--ink);font-size:14.5px}
.out details.gt summary{font-weight:700;color:var(--gh);cursor:pointer}
.out details.gt li{margin:6px 0}
.out .disc{font-size:13px;color:var(--mut);margin-top:10px}
.out sup a{color:var(--A);font-weight:700}
@media print{.top,.side,.tool,.pn2,.fz,.crumb{display:none!important}.out .card{break-inside:avoid}}
'''
shell = (ROOT/'shell.js').read_text()

def strip(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<(?=[a-zA-Z/!])[^>]+>', ' ', h))).strip()
def nolink(h): return h  # link "trang N" giữ nguyên, định tuyến theo #id

views, idx, seq, tt = [], [], [], {}
def add_view(id, sec, title, body, pdfpage):
    name, c = B.SECS[sec]
    seq.append(id); tt[id] = title
    idx.append({'id': id, 't': title, 'p': name, 'x': strip(body)[:4000]})
    pg = f' <span class="pg-no">· Trang {pdfpage} bản PDF</span>' if pdfpage else ''
    views.append(f'''<article class="view doc" id="v-{id}" data-id="{id}" style="--c:{VAR[c]}" hidden>
  <p class="crumb">{html.escape(name)}{pg}</p>
  <h1 class="vt">{html.escape(title)}</h1>
  <div class="paper">{body}</div>
  <nav class="pn2" data-for="{id}"></nav>
</article>''')

TOOL = '''<div class="box warn"><span class="lab">Công cụ hỗ trợ</span>Gợi ý ban đầu cho người lớn. Không thay thế đánh giá lâm sàng, kháng sinh đồ, phác đồ bệnh viện và ý kiến dược lâm sàng. Dữ liệu chỉ xử lý trên máy anh, không gửi đi đâu.</div>
<form class="tool" id="tool" autocomplete="off" onsubmit="return false">
<fieldset><legend>Bệnh nhân</legend><div class="g">
<label class="f">Tuổi (năm)<input type="number" id="t-tuoi" min="18" max="110" inputmode="numeric" placeholder="65"></label>
<div class="f"><span style="font-size:14px;font-weight:600">Giới</span><div class="seg"><label><input type="radio" name="gioi" value="nam" checked>Nam</label><label><input type="radio" name="gioi" value="nu">Nữ</label></div></div>
<label class="f">Cân nặng (kg)<input type="number" id="t-can" min="25" max="250" step="0.1" inputmode="decimal" placeholder="60"></label>
<label class="f">Chiều cao (cm)<input type="number" id="t-cao" min="120" max="220" inputmode="numeric" placeholder="160"></label>
</div></fieldset>
<fieldset><legend>Thận</legend><div class="g">
<label class="f">Tình trạng thận<select id="t-tt"><option value="thuong">Không bệnh thận mạn / chưa rõ</option><option value="ckd">Bệnh thận mạn chưa lọc máu</option><option value="hd">Lọc máu chu kỳ (HD 3 lần/tuần)</option></select></label>
<label class="f" id="w-cr">Creatinin máu<span class="row"><input type="number" id="t-cr" min="10" step="0.01" inputmode="decimal" placeholder="120"><select id="t-dv"><option value="umol">µmol/L</option><option value="mgdl">mg/dL</option></select></span></label>
</div>
<label class="ck" id="w-od" style="margin-top:10px"><input type="checkbox" id="t-od">Creatinin đang thay đổi (tổn thương thận cấp hoặc đang hồi phục)</label>
<p class="hint" id="h-hd" hidden>Lọc máu chu kỳ: công cụ dùng liều theo lọc máu, không cần creatinin.</p></fieldset>
<fieldset><legend>Vấn đề lâm sàng</legend>
<label class="f">Hội chứng nhiễm khuẩn<select id="t-hc">__OPTS__</select></label>
<div class="g" id="t-co" style="margin-top:10px"></div>
<div class="g" style="margin-top:10px">
<label class="f">Dị ứng<select id="t-du"><option value="khong">Không ghi nhận</option><option value="pen">Dị ứng penicillin (kể cả phản vệ)</option><option value="bl">Phản ứng nặng với beta-lactam (SJS/TEN, DRESS, phản vệ với cephalosporin)</option></select></label>
<label class="f">QTc (ms, nếu có)<input type="number" id="t-qtc" min="300" max="700" inputmode="numeric" placeholder="440"></label></div></fieldset>
<fieldset><legend>Thuốc tim mạch đang dùng</legend><div class="g" id="t-tm">__TM__</div></fieldset>
<div class="acts"><button class="go" id="t-go" type="button">Tính lộ trình</button><button class="sec" id="t-cp" type="button">Sao chép kết quả</button><button class="sec" id="t-rs" type="button">Xóa</button></div>
</form>
<div class="out" id="t-out" aria-live="polite"></div>'''


VTOOL = '''<div class="box warn"><span class="lab">Công cụ hỗ trợ</span>Tính theo mô hình quần thể và nồng độ đo được, cho người lớn. Kiểm lại với dược lâm sàng. Dữ liệu chỉ xử lý trên máy anh.</div>
<div id="vtool">
<div class="vtabs" role="tablist"><button type="button" role="tab" data-vtab="vp1" aria-selected="true">1 · Liều khởi đầu</button><button type="button" role="tab" data-vtab="vp2" aria-selected="false">2 · Hiệu chỉnh theo nồng độ</button></div>
<div class="vpane" id="vp1"><form class="tool" autocomplete="off" onsubmit="return false">
<fieldset><legend>Bệnh nhân</legend><div class="g">
<label class="f">Tuổi (năm)<input type="number" id="v-tuoi" min="18" max="110" inputmode="numeric" placeholder="65"></label>
<div class="f"><span style="font-size:14px;font-weight:600">Giới</span><div class="seg"><label><input type="radio" name="vgioi" value="nam" checked>Nam</label><label><input type="radio" name="vgioi" value="nu">Nữ</label></div></div>
<label class="f">Cân nặng (kg)<input type="number" id="v-can" min="25" max="250" step="0.1" inputmode="decimal" placeholder="60"></label>
<label class="f">Chiều cao (cm)<input type="number" id="v-cao" min="120" max="220" inputmode="numeric" placeholder="160"></label>
</div></fieldset>
<fieldset><legend>Thận</legend><div class="g">
<label class="f">Tình trạng thận<select id="v-tt"><option value="thuong">Không bệnh thận mạn / chưa rõ</option><option value="ckd">Bệnh thận mạn chưa lọc máu</option><option value="hd">Lọc máu chu kỳ (HD 3 lần/tuần)</option></select></label>
<label class="f" id="vw-cr">Creatinin máu<span class="row"><input type="number" id="v-cr" min="10" step="0.01" inputmode="decimal" placeholder="120"><select id="v-dv"><option value="umol">µmol/L</option><option value="mgdl">mg/dL</option></select></span></label>
<label class="f" id="vw-crcl" hidden>CrCl (mL/phút)<input type="number" id="v-crcl" min="1" max="250" inputmode="numeric" placeholder="50"></label>
</div>
<label class="ck" id="vw-nhap" style="margin-top:10px"><input type="checkbox" id="v-nhapcrcl">Tôi đã có CrCl, nhập trực tiếp</label></fieldset>
<fieldset><legend>Nhiễm khuẩn và cách dùng</legend><div class="g">
<label class="f">Tình trạng nhiễm khuẩn<select id="v-nhiem"><option value="nang">Nặng: khuẩn huyết, VNTM, viêm phổi, xương khớp, TKTW, sốc</option><option value="vua">Không nặng: da mô mềm, nhiễm khuẩn khu trú</option></select></label>
<label class="f">Cách truyền<select id="v-ct"><option value="ngatquang">Ngắt quãng (mỗi 8–48 giờ)</option><option value="lientuc">Liên tục 24 giờ</option></select></label>
<label class="f">Đường truyền<select id="v-duong"><option value="nv">Ngoại vi (≤ 5 mg/mL)</option><option value="tt">Tĩnh mạch trung tâm (≤ 10 mg/mL)</option></select></label>
<label class="f">Dây truyền (khi truyền tay)<select id="v-day"><option value="20" selected>20 giọt/mL (dây thường)</option><option value="15">15 giọt/mL</option><option value="60">60 giọt/mL (vi giọt)</option></select></label>
</div></fieldset>
<div class="acts"><button class="go" id="v-go" type="button">Tính liều khởi đầu</button></div>
</form><div class="out" id="v-out1" aria-live="polite"></div></div>
<div class="vpane" id="vp2" hidden><form class="tool" autocomplete="off" onsubmit="return false">
<fieldset><legend>Kết quả nồng độ</legend>
<label class="f">Loại mẫu<select id="h-mode"><option value="hai">2 mẫu (đỉnh + đáy) cùng 1 liều: chính xác nhất</option><option value="mot">1 mẫu đáy (ước tính, cần điền thông tin bệnh nhân ở thẻ 1)</option><option value="lt">Truyền liên tục: Css</option><option value="hd">Lọc máu chu kỳ: nồng độ trước lọc</option></select></label>
<div class="g" data-m="hai mot" style="margin-top:10px">
<label class="f">Liều đang dùng (mg)<input type="number" id="h-dose" min="250" max="3000" step="250" inputmode="numeric" placeholder="1000"></label>
<label class="f">Mỗi (giờ)<input type="number" id="h-tau" min="6" max="72" inputmode="numeric" placeholder="12"></label>
</div>
<div class="g" data-m="hai" style="margin-top:10px">
<label class="f">Nồng độ 1 (mg/L)<input type="number" id="h-c1" step="0.1" inputmode="decimal" placeholder="32"></label>
<label class="f">Lấy lúc (giờ từ khi bắt đầu truyền)<input type="number" id="h-t1" step="0.25" inputmode="decimal" placeholder="3"></label>
</div>
<div class="g" data-m="hai mot" style="margin-top:10px">
<label class="f"><span data-m="hai">Nồng độ 2 (mg/L)</span><span data-m="mot">Nồng độ đáy (mg/L)</span><input type="number" id="h-c2" step="0.1" inputmode="decimal" placeholder="12"></label>
<label class="f">Lấy lúc (giờ từ khi bắt đầu truyền)<input type="number" id="h-t2" step="0.25" inputmode="decimal" placeholder="11.5"></label>
</div>
<p class="hint" data-m="hai mot">Mốc giờ tính từ lúc <b>bắt đầu</b> truyền liều đó. Ví dụ liều 1 g lúc 8 giờ, truyền đến 9 giờ 45, lấy mẫu 11 giờ → 3; mẫu đáy 30 phút trước liều 20 giờ → 11,5. Công cụ tính theo tốc độ ≤ 10 mg/phút.</p>
<div class="g" data-m="lt" style="margin-top:10px">
<label class="f">Css đo được (mg/L)<input type="number" id="h-css" step="0.1" inputmode="decimal" placeholder="18"></label>
<label class="f">Liều đang truyền (mg/24 giờ)<input type="number" id="h-ngay" step="50" inputmode="numeric" placeholder="2000"></label>
</div>
<div class="g" data-m="hd" style="margin-top:10px">
<label class="f">Nồng độ trước lọc (mg/L)<input type="number" id="h-truoc" step="0.1" inputmode="decimal" placeholder="16"></label>
<label class="f">Liều sau lọc đang dùng (mg)<input type="number" id="h-hdlieu" step="250" inputmode="numeric" placeholder="750"></label>
</div></fieldset>
<div class="acts"><button class="go" id="h-go" type="button">Tính hiệu chỉnh</button></div>
</form><div class="out" id="v-out2" aria-live="polite"></div></div>
</div>'''
opts = ''
for sec in 'BCD':
    opts += f'<optgroup label="{html.escape(B.SECS[sec][0])}">' + ''.join(f'<option value="{s["id"]}">{html.escape(s["ten"])}</option>' for s in B.SYN if s['sec'] == sec) + '</optgroup>'
tm = ''.join(f'<label class="ck"><input type="checkbox" value="{k}">{html.escape(v)}</label>' for k, v in B.TIM_MACH)
TOOL = TOOL.replace('__OPTS__', opts).replace('__TM__', tm)

LTOOL = '''<div class="box warn"><span class="lab">Công cụ hỗ trợ</span>Lập lịch theo quy tắc ở trang này, cho người lớn lọc máu chu kỳ. Kiểm lại với dược lâm sàng. Dữ liệu chỉ xử lý trên máy anh.</div>
<form class="tool" id="ltool" autocomplete="off" onsubmit="return false">
<fieldset><legend>Bệnh nhân</legend><div class="g">
<div class="f"><span style="font-size:14px;font-weight:600">Giới</span><div class="seg"><label><input type="radio" name="lgioi" value="nam" checked>Nam</label><label><input type="radio" name="lgioi" value="nu">Nữ</label></div></div>
<label class="f">Cân nặng khô (kg)<input type="number" id="l-can" min="25" max="250" step="0.1" inputmode="decimal" placeholder="60"></label>
<label class="f">Chiều cao (cm)<input type="number" id="l-cao" min="120" max="220" inputmode="numeric" placeholder="160"></label>
</div></fieldset>
<fieldset><legend>Lịch lọc máu</legend>
<div class="seg"><label><input type="radio" name="llich" value="246" checked>Thứ 2–4–6</label><label><input type="radio" name="llich" value="357">Thứ 3–5–7</label><label><input type="radio" name="llich" value="khac">Khác</label></div>
<div class="g dn" id="l-ngay" style="margin-top:10px">__NGAY__</div>
<div class="g" style="margin-top:10px">
<label class="f">Giờ bắt đầu lọc<input type="time" id="l-gioloc" value="07:00"></label>
<label class="f">Thời gian mỗi buổi<select id="l-dai"><option value="4" selected>4 giờ</option><option value="3">3 giờ</option><option value="3.5">3,5 giờ</option><option value="5">5 giờ</option></select></label>
</div></fieldset>
<fieldset><legend>Hôm nay</legend><div class="g">
<label class="f">Hôm nay là<select id="l-homnay">__THU__</select></label>
<label class="f">Giờ cho liều đầu<input type="time" id="l-gionay"></label>
</div><p class="hint">Liều đầu (liều nạp) tính từ giờ này. Mặc định là ngày giờ trên máy.</p></fieldset>
<fieldset><legend>Vấn đề nhiễm khuẩn</legend>
<label class="f">Chọn hội chứng, hoặc tự chọn thuốc<select id="l-hc"><option value="_tu">Tự chọn kháng sinh (đã quyết định thuốc)</option>__OPTS__</select></label>
<div id="lw-hc" hidden><div class="g" id="l-co" style="margin-top:10px">__CO__</div>
<label class="f" style="margin-top:10px">Dị ứng<select id="l-du"><option value="khong">Không ghi nhận</option><option value="pen">Dị ứng penicillin</option><option value="bl">Phản ứng nặng với beta-lactam</option></select></label></div>
<div id="lw-thuoc"><div class="g dn" id="l-thuoc" style="margin-top:10px">__THUOC__</div>
<label class="ck" style="margin-top:10px"><input type="checkbox" id="l-nang" checked>Nhiễm khuẩn nặng (vancomycin nạp 25 mg/kg)</label></div>
</fieldset>
<div class="acts"><button class="go" id="l-go" type="button">Lập lịch 7 ngày</button><button class="sec" id="l-cp" type="button">Sao chép lịch</button><button class="sec" id="l-in" type="button">In</button></div>
</form>
<div class="out" id="l-out" aria-live="polite"></div>'''
import hdlich
_thu = ['Thứ 2', 'Thứ 3', 'Thứ 4', 'Thứ 5', 'Thứ 6', 'Thứ 7', 'Chủ nhật']
LTOOL = LTOOL.replace('__NGAY__', ''.join(f'<label class="ck"><input type="checkbox" value="{k+1}">{t}</label>' for k, t in enumerate(_thu)))
LTOOL = LTOOL.replace('__THU__', ''.join(f'<option value="{k+1}">{t}</option>' for k, t in enumerate(_thu)))
LTOOL = LTOOL.replace('__CO__', ''.join(f'<label class="ck"><input type="checkbox" value="{k}">{html.escape(v)}</label>' for k, v in B.CO.items()))
LTOOL = LTOOL.replace('__THUOC__', ''.join(f'<label class="ck"><input type="checkbox" value="{k}">{html.escape(B.DRUGS[k]["ten"])}</label>' for k in B.DRUGS if k in hdlich.HDLICH and not B.DRUGS[k].get('an')))
LTOOL = LTOOL.replace('__OPTS__', opts)

KTOOL = '''<div class="box warn"><span class="lab">Công cụ hỗ trợ</span>Ảnh được đọc ngay trên điện thoại, không gửi đi đâu, không lưu lại. Nên che tên, mã bệnh nhân trước khi chụp. Luôn soát S/I/R với phiếu gốc.</div>
<form class="tool" id="ktool" autocomplete="off" onsubmit="return false">
<fieldset><legend>1. Ảnh phiếu kháng sinh đồ</legend>
<div class="acts"><label class="go btnf">Chụp ảnh phiếu<input type="file" accept="image/*" capture="environment" id="k-cam" hidden></label><label class="sec btnf">Chọn ảnh có sẵn<input type="file" accept="image/*" id="k-file" hidden></label></div>
<p class="hint">Chụp thẳng, đủ sáng, cả bảng nằm trong khung, không bóng tay. Lần đầu cần có mạng để tải bộ đọc chữ (khoảng 7 MB); sau đó dùng được khi mất mạng.</p>
<p class="kst" id="k-tt" aria-live="polite"></p>
<img id="k-xem" class="kxem" alt="Ảnh phiếu vừa chụp" hidden>
<details class="gt"><summary>Chữ đọc được, hoặc dán chữ từ phần mềm xét nghiệm</summary><textarea id="k-txt" rows="8" placeholder="Dán kết quả kháng sinh đồ vào đây (mỗi thuốc một dòng), rồi bấm Đọc."></textarea><div class="acts"><button class="sec" id="k-doc" type="button">Đọc từ chữ này</button></div></details>
</fieldset>
<fieldset><legend>2. Soát lại vi khuẩn và S/I/R</legend>
<div class="g"><label class="f">Nhóm vi khuẩn<select id="k-vk"><option value="">Chọn</option>__VK__</select></label>
<label class="f">Tên loài trên phiếu<input type="text" id="k-loai" placeholder="vd. Klebsiella pneumoniae, MRSA"></label></div>
<p class="hint">Dòng nền vàng là dòng đọc từ ảnh, kèm chữ gốc để so. Bấm S, I, R để sửa; “–” là chưa làm.</p>
<div id="k-luoi" class="kluoi"></div>
<div class="acts"><button class="sec" id="k-them" type="button">Hiện tất cả thuốc</button></div>
</fieldset>
<fieldset><legend>3. Ổ nhiễm và bệnh nhân</legend>
<label class="f">Ổ nhiễm<select id="k-o">__O__</select></label>
<div class="g" style="margin-top:10px"><label class="ck"><input type="checkbox" id="k-nang">Nhiễm khuẩn nặng, sốc</label>
<label class="f">Dị ứng<select id="k-du"><option value="khong">Không ghi nhận</option><option value="pen">Dị ứng penicillin</option><option value="bl">Phản ứng nặng với beta-lactam</option></select></label></div>
<div class="g" style="margin-top:10px">
<div class="f"><span style="font-size:14px;font-weight:600">Giới</span><div class="seg"><label><input type="radio" name="kgioi" value="nam" checked>Nam</label><label><input type="radio" name="kgioi" value="nu">Nữ</label></div></div>
<label class="f">Tuổi<input type="number" id="k-tuoi" min="18" max="110" inputmode="numeric"></label>
<label class="f">Cân nặng (kg)<input type="number" id="k-can" min="25" max="250" step="0.1" inputmode="decimal"></label>
<label class="f">Chiều cao (cm)<input type="number" id="k-cao" min="120" max="220" inputmode="numeric"></label></div>
<label class="ck" style="margin-top:10px"><input type="checkbox" id="k-hd">Lọc máu chu kỳ</label>
<div class="g" id="kw-cr" style="margin-top:10px"><label class="f">Creatinin<div class="row"><input type="number" id="k-cr" min="10" step="0.01" inputmode="decimal"><select id="k-dv"><option value="umol">µmol/L</option><option value="mgdl">mg/dL</option></select></div></label></div>
<p class="hint">Bỏ trống cân nặng, creatinin thì chỉ chọn thuốc, chưa tính liều.</p>
</fieldset>
<div class="acts"><button class="go" id="k-go" type="button">Phân tích</button><button class="sec" id="k-cp" type="button">Sao chép</button><button class="sec" id="k-xoa" type="button">Xóa hết</button></div>
</form>
<div class="out" id="k-out" aria-live="polite"></div>'''
import ksd as KSDM
KTOOL = KTOOL.replace('__VK__', ''.join(f'<option value="{k}">{html.escape(v["ten"])}</option>' for k, v in KSDM.VK.items()))
KTOOL = KTOOL.replace('__O__', ''.join(f'<option value="{k}">{html.escape(v)}</option>' for k, v in KSDM.O))

for p in B.P:
    body = B.sub(p['html'])
    if p.get('syn'):
        body = f'<button class="gotool" data-hc="{p["id"]}" type="button">Tính lộ trình cho bệnh nhân →</button>' + B.sub(B.syn_html(B.SYNMAP[p['id']], web=True))
    if p['id'] == 'cong-cu':
        body = TOOL + '<h2 style="margin-top:28px">Cách công cụ tính</h2>' + body
    if p['id'] == 'd-lich':
        body = LTOOL + '<h2 style="margin-top:28px">Quy tắc xếp giờ</h2>' + body
    if p['id'] == 'ksd':
        body = KTOOL + '<h2 style="margin-top:28px">Cách công cụ chọn thuốc</h2>' + body
    if p['id'] == 'vanco-1':
        body = VTOOL + '<h2 style="margin-top:28px">Nguyên tắc và bảng tính sẵn</h2>' + body
    body = re.sub(r'(<table class="t[^"]*".*?</table>)', r'<div class="scroll">\1</div>', body, flags=re.S)
    add_view(p['id'], p['sec'], p['title'], body, B.pno[p['id']])
refs = '<ol class="ref">' + ''.join(B.ref_items(B.order)) + '</ol>'
add_view('tai-lieu', 'E', 'Tài liệu tham khảo', refs, B.pno['tai-lieu'])
add_view('qr', 'E', 'Mã QR & bản PDF', f'''
<div class="qrbox"><div>{B.qr_svg(B.WEB_URL)}</div><div><p><b>Mã QR của sổ tay này</b> (chia sẻ cho đồng nghiệp quét để mở trên điện thoại).</p>
<p><a class="btn" href="{B.PDF_NAME}" download>Tải bản PDF {B.TOTAL} trang (khổ A5)</a></p></div></div>
<div class="box note"><span class="lab">Bản mới nhất</span>Bản web và bản PDF cùng nội dung, cập nhật cùng lúc. Đọc được khi mất mạng sau lần mở đầu; thêm vào màn hình chính để mở như ứng dụng.</div>
<div class="box warn"><span class="lab">Công cụ hỗ trợ</span>Không thay thế đánh giá lâm sàng, kháng sinh đồ và phác đồ bệnh viện. Chỗ ghi <span class="ck">ĐỐI CHIẾU</span> cần đối chiếu khoa Dược.</div>
<p class="small">Biên soạn: BS. Thái Bình Dương.</p>''', B.pno['qr'])

side, cards = [], []
for s in 'MABCDE':
    ids = [p['id'] for p in B.P if p['sec'] == s] + (['tai-lieu', 'qr'] if s == 'E' else [])
    c = VAR[B.SECS[s][1]]; letter = '' if s == 'M' else s
    links = ''.join(f'<a class="it" href="#{i}">{html.escape(tt[i])}</a>' for i in ids)
    if s == 'M': links = '<a class="it" href="#home">Trang chủ</a>' + links
    side.append(f'<div class="grp" style="--c:{c}"><p class="gh"><span class="sq">{letter}</span>{html.escape(B.SECS[s][0])}</p>{links}</div>')
    cards.append(f'<section class="pc" style="--c:{c}"><header><span class="sq">{letter}</span><h3>{html.escape(B.SECS[s][0])}</h3></header><ul>' + ''.join(f'<li><a href="#{i}">{html.escape(tt[i])}</a></li>' for i in ids) + '</ul></section>')

quick = [('cong-cu', 'Tính lộ trình', 'Cân nặng, creatinin, hội chứng → thuốc, liều', 'E'), ('ksd', 'Chụp kháng sinh đồ', 'Đọc phiếu, chọn thuốc đích, liều', 'E'), ('nkh', 'Nhiễm khuẩn huyết', 'Giờ đầu, phổ rộng', 'B'),
 ('cap', 'Viêm phổi cộng đồng', 'Beta-lactam + macrolide', 'B'), ('hap', 'Viêm phổi bệnh viện', 'Pseudomonas, MRSA', 'B'),
 ('cuti', 'Tiết niệu có biến chứng', '7 ngày, ESBL', 'B'), ('cied-tui', 'Nhiễm khuẩn ổ máy', 'Rút toàn bộ hệ thống', 'C'),
 ('d-lich', 'Lịch kháng sinh lọc máu', '7 ngày theo lịch chạy thận, cách pha', 'D'), ('vanco-1', 'Vancomycin', 'Liều theo AUC, pha, nồng độ', 'E'), ('ie-tu-nhien', 'Viêm nội tâm mạc', 'Kinh nghiệm, ESC 2023', 'C'), ('du-phong', 'Dự phòng cấy máy, TAVI', 'Cefazolin liều đơn', 'C'),
 ('bang-ckd-1', 'Liều theo CrCl', 'Bệnh thận mạn chưa lọc máu', 'D'), ('bang-hd-1', 'Liều khi lọc máu', 'Cho sau lọc', 'D'),
 ('dfi-phan-loai', 'Bàn chân đái tháo đường', 'Phân loại, kháng sinh, VAC', 'B'), ('sab', 'Khuẩn huyết S. aureus', 'Bộ việc bắt buộc, thời gian', 'C'), ('sot-sau-tt', 'Sốt sau thủ thuật', 'Nhiễm khuẩn hay không', 'C'),
 ('tuong-ky', 'Tương kỵ đường truyền', 'Amiodarone, heparin, vận mạch', 'E'), ('ecmo', 'ECMO, IABP, Impella', 'Liều nạp, đo nồng độ', 'C'),
 ('ie-chan-doan', 'Chẩn đoán VNTM', 'Duke-ISCVID 2023, áp xe vòng van', 'C'), ('thap-tim', 'Thấp tim', 'Jones, dự phòng thứ phát', 'C'),
 ('nam-1', 'Kháng nấm', 'Candida máu, VNTM do nấm', 'B'), ('virus-2', 'COVID-19 & thuốc tim mạch', 'Paxlovid với ticagrelor, statin', 'B'),
 ('tdp-1', 'Tác dụng phụ', 'Quinolone, ceftriaxone, C. difficile', 'E'), ('tuong-tac', 'Tương tác tim mạch', 'QT, DOAC, ticagrelor, statin', 'E'), ('a-khang-thuoc', 'Vi khuẩn đa kháng', 'ESBL, CRE, CRAB, MRSA', 'A')]
qg = ''.join(f'<a class="q" href="#{i}" style="border-top-color:{VAR[B.SECS[s][1]]}"><b>{t}</b><span>{d}</span></a>' for i, t, d, s in quick)

home = f'''<section class="view" id="v-home" data-id="home" style="max-width:none">
<div class="hero" style="background:#0f3b3a">{B.PILL}<span class="chip"><img src="{B.LOGO}" alt="Viên thuốc và vi khuẩn"></span>
<p class="org">BS. Thái Bình Dương</p>
<h1>Sổ tay sử dụng kháng sinh</h1>
<p class="lead">Phác đồ kinh nghiệm theo hội chứng, nhiễm khuẩn liên quan tim mạch can thiệp và mạch máu, chỉnh liều ở bệnh thận mạn chưa lọc máu và lọc máu chu kỳ, công cụ tính lộ trình kháng sinh.</p>
<div class="meta"><span class="pill">IDSA · ESC 2023 · SSC 2021, 2026 · EHRA · KDIGO · Bộ Y tế</span><span class="pill g">{B.VERSION}</span></div>
<div class="hs"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q2" type="search" placeholder="Tìm: vancomycin, lọc máu, ESBL, ổ máy…" autocomplete="off" aria-label="Tìm trong sổ tay"><div class="res" id="r2"></div></div>
<a class="dl" href="#cong-cu" style="margin-right:10px">Mở công cụ tính lộ trình</a>
<a class="dl" href="{B.PDF_NAME}" download><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v12m0 0-5-5m5 5 5-5M4 21h16"/></svg>Bản PDF {B.TOTAL} trang</a></div>
<h2 class="hh">Tra cứu nhanh</h2><div class="qg">{qg}</div>
<h2 class="hh">Mục lục</h2><div class="pg">{''.join(cards)}</div>
<div class="hf"><div class="disc">Công cụ hỗ trợ quyết định cho bác sĩ. Đối chiếu kháng sinh đồ và phác đồ của bệnh viện; quyết định cuối cùng thuộc bác sĩ điều trị.</div></div>
</section>'''

js = '{const IDX=' + json.dumps(idx, ensure_ascii=False) + ';' + shell
js = re.sub(r'const SEQ=\[.*?\];', 'const SEQ=' + json.dumps(seq, ensure_ascii=False) + ';', js, count=1, flags=re.S)
js = re.sub(r'const TT=\{.*?\};', 'const TT=' + json.dumps(tt, ensure_ascii=False) + ';', js, count=1, flags=re.S)
js = js.replace('Sổ tay suy tim', B.TITLE)

DATA = export.data()
RN = B.RN
eng = (ROOT/'engine.js').read_text()
ui = (ROOT/'ui.js').read_text()
vui = (ROOT/'vui.js').read_text()
lui = (ROOT/'lui.js').read_text()
kui = (ROOT/'kui.js').read_text()
sojs = (ROOT/'so.js').read_text()
tooljs = 'window.KSDATA=' + json.dumps(DATA, ensure_ascii=False) + ';window.KSRN=' + json.dumps(RN) + ';\n' + eng + '\n' + ui + '\n' + vui + '\n' + lui + '\n' + kui

page = f'''<!DOCTYPE html>
<html lang="vi"><head>
<meta charset="utf-8"><meta name="color-scheme" content="light dark">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{B.TITLE}</title>
<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0f3b3a"><link rel="apple-touch-icon" href="icon-192.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Sổ tay kháng sinh">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<header class="top" id="top" style="background:#0f3b3a">
<button class="tb only-m" id="menu" aria-label="Mở mục lục"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h16"/></svg>Mục lục</button>
<a class="brand" href="#home"><span class="chip"><img src="{B.LOGO}" alt="Viên thuốc và vi khuẩn"></span><span class="bt">Sổ tay sử dụng kháng sinh<small>BS. Thái Bình Dương</small></span></a>
<span class="grow"></span>
<div class="sbox"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q1" type="search" placeholder="Tìm: vancomycin, lọc máu…" autocomplete="off" aria-label="Tìm trong sổ tay"><div class="res" id="r1"></div></div>
<button class="tb only-m" id="sbtn" aria-label="Tìm kiếm"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button>
</header>
<div class="scrim" id="scrim"></div>
<div class="wrap"><aside class="side" id="side" aria-label="Mục lục"><input class="flt" id="flt" type="search" placeholder="Lọc mục lục…" aria-label="Lọc mục lục">{''.join(side)}</aside>
<main id="main">{home}{''.join(views)}</main></div>
<script>{js}</script>
<script>{tooljs}</script><script id="so-thap-phan">
{sojs}</script>
</body></html>'''
(OUT/'index.html').write_text(page)

sw = (ROOT/'assets/sw.js').read_text().replace("sotay-suytim-v2", CACHE).replace('Sổ tay suy tim', B.TITLE)
sw = sw.replace("const CORE = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png'];",
                f"const CORE = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './{B.PDF_NAME}'];")
sw = sw.replace("    e.respondWith(caches.match(req).then(hit => {\n", "    e.respondWith(caches.match(req).then(hit => {\n      if (hit && url.pathname.includes('/ocr/')) return hit;\n")
assert '/ocr/' in sw
assert CACHE in sw and B.PDF_NAME in sw
(OUT/'sw.js').write_text(sw)
man = json.loads((ROOT/'assets/manifest.webmanifest').read_text())
man['name'] = 'Sổ tay sử dụng kháng sinh'; man['short_name'] = 'Sổ tay kháng sinh'
man['background_color'] = man['theme_color'] = '#0f3b3a'
(OUT/'manifest.webmanifest').write_text(json.dumps(man, ensure_ascii=False, indent=2))
for f in ['icon-192.png', 'icon-512.png']: shutil.copy(ROOT/'assets'/f, OUT/f)
shutil.copy(ROOT/B.PDF_NAME, OUT/B.PDF_NAME)
shutil.rmtree(OUT/'ocr', ignore_errors=True); shutil.copytree(ROOT.parent/'ocr', OUT/'ocr')  # bộ đọc chữ (tesseract.js, Apache-2.0) để ở gốc kho
(OUT/'.nojekyll').write_text('')
print('web ok', len(page)//1024, 'KB; cache', CACHE)
