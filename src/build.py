# -*- coding: utf-8 -*-
"""Dựng sotay.html (A5 in). Chạy: python3 build.py && node pdf.js && python3 web.py"""
import re, sys, html, pathlib, io
ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT))
import c0, pages  # noqa: F401  (pages đăng ký trang viết tay vào c0.P)
from data import DRUGS, TIM_MACH, TUONG_TAC
from syn import SYN, CO
from refs import REFS

VERSION = 'Phiên bản 12/2026'
WEB_URL = 'https://thai-binh-duong-1992.github.io/So-tay-khang-sinh/'
PDF_NAME = 'so-tay-khang-sinh.pdf'
TITLE = 'Sổ tay sử dụng kháng sinh'
LOGO = (ROOT/'logo.uri').read_text().strip()
COL = {'navy2':'#16324f','A':'#b3261e','B':'#1f5fa8','C':'#6b3fa0','D':'#2e7d32','E':'#c25a00','F':'#00796b'}
SECS = c0.SECS
SYNMAP = {s['id']: s for s in SYN}

# ---------------- trang hội chứng sinh từ syn.py ----------------
NHAN = {'nang':'nặng, sốc', 'mrsa':'nguy cơ MRSA', 'pseudo':'nguy cơ Pseudomonas/Gram âm kháng', 'esbl':'nguy cơ ESBL', 'cdi-nang':'thể nặng, không sốc', 'toicap':'thể tối cấp (sốc, liệt ruột, phình đại tràng nhiễm độc)'}
def dk_txt(dk):
    out = []
    for k, v in dk.items():
        if k == 'chon': out.append('nếu chọn ' + DRUGS[v]['ten'])
        else: out.append(NHAN[k])
    return ' + '.join(out)
def thuoc_txt(ids):
    d0 = DRUGS[ids[0]]
    s = f'<b>{html.escape(d0["ten"])}</b> <span class="dz">{html.escape(d0["bac"][0][2])}</span>'
    if len(ids) > 1:
        s += '<br><span class="alt">Thay thế: ' + ', '.join(html.escape(DRUGS[i]['ten']) for i in ids[1:]) + '</span>'
    return s
def rows(items):
    return ''.join(f'<tr><td>{html.escape(v)}</td><td>{thuoc_txt(ids)}</td></tr>' for v, ids in items)
def syn_html(s, web=False):
    h = f'<p class="mo">{html.escape(s["mo"])}</p>'
    h += '<table class="t px"><tr><th style="width:27%">Vai trò</th><th>Lựa chọn ưu tiên (liều khi thận bình thường)</th></tr>' + rows(s['base'])
    for dk, items in s['bien']:
        h += f'<tr class="grp"><td colspan="2">Khi {dk_txt(dk)}: thay bằng</td></tr>' + rows(items)
    for t in s['them']:
        dk, it, ghi = t[0], t[1], t[2]
        h += f'<tr class="grp"><td colspan="2">Thêm khi {dk_txt(dk)}</td></tr>' + rows([it])
        if ghi: h += f'<tr><td></td><td class="small">{html.escape(ghi)}</td></tr>'
    for k, lab in (('pen','Dị ứng penicillin'), ('bl','Phản ứng nặng với beta-lactam')):
        if s.get('du', {}).get(k):
            h += f'<tr class="grp"><td colspan="2">{lab}: dùng</td></tr>' + rows(s['du'][k])
    h += '</table>'
    h += '<p class="small">Liều theo CrCl và lọc máu: bảng {{bang-ckd-1}}, {{bang-hd-1}}' + (' hoặc bấm nút tính ở trên.' if web else '; tính tự động trên công cụ web ({{cong-cu}}).') + (' <span class="ck">ĐỐI CHIẾU</span>' if s.get('dc') else '') + '</p>'
    h += f'<div class="box key"><span class="lab">Thời gian</span>{s["tg"]}</div>'
    h += '<ul>' + ''.join(f'<li>{g}</li>' for g in s['ghi']) + '</ul>'
    if s.get('cb'): h += f'<div class="box warn"><span class="lab">Lưu ý</span>{s["cb"]}</div>'
    h += '<p class="small src">Nguồn: [[' + ','.join(s['ref']) + ']]</p>'
    return h

# ---------------- bảng liều ----------------
NHOM_ORDER = []
for k, d in DRUGS.items():
    if d.get('an'): continue
    if d['nhom'] not in NHOM_ORDER: NHOM_ORDER.append(d['nhom'])
VISIBLE = [k for n in NHOM_ORDER for k, d in DRUGS.items() if not d.get('an') and d['nhom'] == n]
def ckd_row(k):
    d = DRUGS[k]
    b = d['bac']
    if len(b) == 1: adj = '<i>Không chỉnh</i>'
    else: adj = '<br>'.join(f'<b>{html.escape(x[1])}</b>: {html.escape(x[2])}' for x in b[1:])
    ghi = f'<br><span class="alt">{html.escape(d["ghi"])}</span>' if d.get('ghi') else ''
    ck = ' <span class="ck">ĐỐI CHIẾU</span>' if d.get('dc') else ''
    return f'<tr><td><b>{html.escape(d["ten"])}</b>{ck}<br><span class="alt">{html.escape(d["duong"])}</span></td><td>{"<b>"+html.escape(b[0][1])+"</b>: " if len(b)>1 else ""}{html.escape(b[0][2])}</td><td>{adj}{ghi}</td></tr>'
def hd_row(k):
    d = DRUGS[k]
    ck = ' <span class="ck">ĐỐI CHIẾU</span>' if d.get('dc') else ''
    return f'<tr><td><b>{html.escape(d["ten"])}</b>{ck}</td><td>{html.escape(d["hd"])}</td></tr>'
CKD_CHUNK = [7, 7, 6, 6, 6, 6, 6]
HD_CHUNK = [14, 14, 14]
def chunks(lst, sizes):
    out, i = [], 0
    for n in sizes:
        if i >= len(lst): break
        out.append(lst[i:i+n]); i += n
    while i < len(lst): out.append(lst[i:i+sizes[-1]]); i += sizes[-1]
    return out
ckd_parts = chunks(VISIBLE, CKD_CHUNK)
from tdp import TDP
from hdlich import PHA
TDP_IDS = [k for k in VISIBLE if k in TDP]; PHA_IDS = [k for k in VISIBLE if k in PHA]
TDP_CHUNK = [8, 9, 9, 9, 9]; PHA_CHUNK = [12, 13, 13]
tdp_parts = chunks(TDP_IDS, TDP_CHUNK); pha_parts = chunks(PHA_IDS, PHA_CHUNK)
def tdp_row(k):
    a, b = TDP[k]; tg = PHA.get(k, {}).get('tg', '')
    return (f'<tr><td><b>{html.escape(DRUGS[k]["ten"])}</b>' + (f'<br><span class="alt">Truyền: {html.escape(tg)}</span>' if tg else '') +
            f'</td><td>{html.escape(a)}</td><td>{html.escape(b).replace("[[", "[[")}</td></tr>')
def pha_row(k):
    x = PHA[k]
    return f'<tr><td><b>{html.escape(DRUGS[k]["ten"])}</b><br><span class="alt">{html.escape(x["lo"])}</span></td><td>{html.escape(x["hn"])}</td><td>{html.escape(x["pha"])}</td><td>{html.escape(x["tg"])}' + (f'<br><span class="alt">{html.escape(x["kv"])}</span>' if x['kv'] else '') + '</td></tr>'
hd_parts = chunks(VISIBLE, HD_CHUNK)

# ---------------- bảng vancomycin sinh bằng engine.js (cùng code với web) ----------------
import subprocess, json as _json
def _node(js):
    return _json.loads(subprocess.check_output(['node', '-e', "const KS=require('./engine.js')(require('./data.json'));" + js], cwd=ROOT))
_W = [50, 60, 70, 80, 90]; _C = [100, 75, 50, 35, 25, 15]
_tab = _node("const V=KS.VANCO,o=[];for(const w of %s){const r=[];for(const c of %s){const k=V.vKhoiDau({can:w,cao:165,crcl:c,trangThai:'thuong',nhiem:'nang'});r.push(c<20?'theo nồng độ':(k.phacDo?k.phacDo.dose.toLocaleString('de-DE')+' mg mỗi '+k.phacDo.tau+' giờ':'theo nồng độ'))}o.push([w,Math.min(3000,Math.round(25*w/250)*250),r])}console.log(JSON.stringify(o))" % (_W, _C))
VANCO_BANG = '<table class="t dose"><tr><th>Cân nặng</th><th>Liều nạp</th>' + ''.join(f'<th>CrCl {c}</th>' for c in _C) + '</tr>' + ''.join(
    f'<tr><td>{w} kg</td><td>{n:,} mg</td>'.replace(',', '.') + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for w, n, r in _tab) + '</table>'
_pha = _node("const V=KS.VANCO;console.log(JSON.stringify([500,750,1000,1250,1500,1750,2000,2500].map(d=>[d,V.vPha(d,'nv'),V.vPha(d,'tt')])))")
VANCO_PHA = '<table class="t dose"><tr><th>Liều</th><th>Ngoại vi: thể tích</th><th>Thời gian</th><th>mL/giờ</th><th>Giọt/phút*</th><th>Trung tâm: thể tích</th><th>mL/giờ</th></tr>' + ''.join(
    f'<tr><td>{d:,} mg</td><td>{a["the"]} mL</td><td>{a["phut"]} phút</td><td>{round(a["mlGio"])}</td><td>{round(a["mlGio"] * 20 / 60)}</td><td>{b["the"]} mL</td><td>{round(b["mlGio"])}</td></tr>'.replace(',', '.') for d, a, b in _pha) + '</table><p class="small">*Truyền tay, dây 20 giọt/mL: giọt/phút = mL/giờ ÷ 3. Dây 15 giọt/mL: mL/giờ ÷ 4; vi giọt 60 giọt/mL: bằng số mL/giờ.</p>'
_lich = _node("console.log(JSON.stringify(KS.lichHD({gioi:'nam',can:60,cao:165,ngayLoc:[1,3,5],homNay:7,gioNay:21.5,gioLoc:7,dai:4,thuoc:['meropenem','vancomycin'],nang:true}).ngay.slice(0,4)))")
LICH_VD = '<table class="t dose"><tr><th style="width:24%">Ngày</th><th style="width:12%">Giờ</th><th>Thuốc, liều</th></tr>' + ''.join(
    ''.join(f'<tr><td>{n["thu"] + (" · lọc " + n["loc"]["tu"] + "–" + n["loc"]["den"] if n["loc"] else "") if j == 0 else ""}</td><td>{e["gio"]}</td><td>{e["ten"]} {e["lieu"]}{" · " + e["ghi"] if e["ghi"] else ""}</td></tr>' for j, e in enumerate(n['ev'])) for n in _lich) + '</table>'
# ví dụ trang công cụ: liều duy trì vancomycin lấy từ chính công cụ
_vd = _node("const o=KS.loTrinh({hoiChung:'hap',trangThai:'ckd',gioi:'nu',tuoi:75,can:50,cao:155,cr:150,donVi:'umol',co:{mrsa:true}});console.log(JSON.stringify(o.ra[1].chon.lieu.split('sau đó ')[1]))")
for _p in c0.P:
    _p['html'] = _p['html'].replace('__LICH_VD__', LICH_VD).replace('__VD69__', _vd)
for _p in c0.P:
    _p['html'] = _p['html'].replace('__VANCO_BANG__', VANCO_BANG).replace('__VANCO_PHA__', VANCO_PHA)

# ---------------- thứ tự trang ----------------
def pg(id):
    return next(p for p in c0.P if p['id'] == id)
SEQ_B = [s['id'] for s in SYN if s['sec'] == 'B']
ORDER = (['cach-dung','a-nguyen-tac','a-pkpd','a-di-ung','a-khang-thuoc','a-tdm','a-thoi-gian','a-uong'] + SEQ_B + ['dfi-phan-loai','dfi-vet-thuong','nam-1','nam-2','virus-1','virus-2'] +
         ['c-tong-quan','du-phong','ie-du-phong','ie-chan-doan','ie-theo-doi','ie-tu-nhien','ie-nhan-tao','c-ie-dich','thap-tim','sab','sot-sau-tt','ecmo','cied-tui','cied-day','cho-choc','graft'] +
         ['d-uoc-tinh','d-nguyen-tac'] + [f'bang-ckd-{i+1}' for i in range(len(ckd_parts))] +
         ['d-hd'] + [f'bang-hd-{i+1}' for i in range(len(hd_parts))] + ['d-lich','cath-hd','d-than-doc','d-pd-crrt'] +
         ['cong-cu','ksd','ksd-2','ksd-3','vanco-1','vanco-2','vanco-3','tuong-tac','tuong-tac-2','tuong-tac-3','tuong-ky'] + [f'tdp-{i+1}' for i in range(len(tdp_parts))] + [f'pha-{i+1}' for i in range(len(pha_parts))])
P = []
for id in ORDER:
    if id in SYNMAP:
        s = SYNMAP[id]; P.append(dict(sec=s['sec'], id=id, title=s['ten'], syn=True, html=syn_html(s)))
    elif id.startswith('bang-ckd-'):
        i = int(id.split('-')[-1]) - 1
        intro = '<p class="small">CrCl Cockcroft-Gault, mL/phút. Liều đầu (liều nạp) luôn đầy đủ. Nguồn: [[LABEL,SANFORD,MATZKE11,TEICOSPC,TTSP]].</p>' if i == 0 else ''
        body = intro + '<table class="t dt"><tr><th style="width:27%">Thuốc</th><th style="width:28%">Liều thường</th><th>Chỉnh theo CrCl</th></tr>' + ''.join(ckd_row(k) for k in ckd_parts[i]) + '</table>'
        P.append(dict(sec='D', id=id, title='Bảng liều theo CrCl' + (f' ({i+1}/{len(ckd_parts)})'), html=body))
    elif id.startswith('bang-hd-'):
        i = int(id.split('-')[-1]) - 1
        intro = '<p class="small">Lọc máu chu kỳ 3 lần/tuần. Ngày lọc: thuốc bị lọc cho sau lọc. Nguồn: [[LABEL,HEINTZ09,SANFORD]].</p>' if i == 0 else ''
        body = intro + '<table class="t dt"><tr><th style="width:34%">Thuốc</th><th>Liều khi lọc máu chu kỳ</th></tr>' + ''.join(hd_row(k) for k in hd_parts[i]) + '</table>'
        P.append(dict(sec='D', id=id, title='Bảng liều khi lọc máu chu kỳ' + (f' ({i+1}/{len(hd_parts)})'), html=body))
    elif id.startswith('tuong-tac'):
        half = {'tuong-tac': TIM_MACH[:3], 'tuong-tac-2': TIM_MACH[3:5], 'tuong-tac-3': TIM_MACH[5:]}[id]
        rowsx = ''
        for key, lab in half:
            msgs = [(code, m) for (code, k2), m in TUONG_TAC.items() if k2 == key]
            if not msgs: continue
            ds = lambda code: ', '.join(DRUGS[x]['ten'].split(' (')[0] for x in VISIBLE if code in DRUGS[x].get('tt', []))
            rowsx += f'<tr class="grp"><td colspan="2">{html.escape(lab)}</td></tr>' + ''.join(f'<tr><td>{html.escape(ds(c))}</td><td>{html.escape(m)}</td></tr>' for c, m in msgs)
        body = '<table class="t tt"><tr><th style="width:30%">Kháng sinh</th><th>Tương tác và xử trí</th></tr>' + rowsx + '</table>'
        if id == 'tuong-tac-3': body += '<p class="small">Nguồn: nhãn thuốc[[LABEL]], ESC 2023[[ESCIE23]]. Công cụ web tự hiện cảnh báo khi chọn thuốc tim mạch bệnh nhân đang dùng.</p>'
        P.append(dict(sec='E', id=id, title='Tương tác kháng sinh với thuốc tim mạch' + (' (tiếp)' if id != 'tuong-tac' else ''), html=body))
    elif id.startswith('tdp-'):
        i = int(id.split('-')[-1]) - 1
        intro = '<p class="small">Tác dụng phụ quan trọng và cách theo dõi; thời gian truyền tối thiểu. Nguồn: nhãn thuốc[[LABEL]], [[IDSACDI21,PASTERNAK18,PAYNE17,RYBAK20]]. Kháng sinh nguy cơ C. difficile cao: clindamycin, quinolone, cephalosporin thế hệ 3–4, carbapenem.</p>' if i == 0 else ''
        body = intro + '<table class="t dt"><tr><th style="width:22%">Thuốc</th><th>Tác dụng phụ cần nhớ</th><th style="width:34%">Theo dõi, phòng, xử trí</th></tr>' + ''.join(tdp_row(k) for k in tdp_parts[i]) + '</table>'
        P.append(dict(sec='E', id=id, title='Tác dụng phụ & tốc độ truyền' + (f' ({i+1}/{len(tdp_parts)})'), html=body))
    elif id.startswith('pha-'):
        i = int(id.split('-')[-1]) - 1
        intro = '<p class="small">Theo tờ hướng dẫn sử dụng thường gặp; biệt dược tại khoa có thể khác (<span class="ck">ĐỐI CHIẾU</span>). Thể tích pha loãng là thể tích dịch truyền[[LABEL,TTSP]].</p>' if i == 0 else ''
        body = intro + '<table class="t dt"><tr><th style="width:24%">Thuốc, dạng</th><th style="width:22%">Hoàn nguyên</th><th style="width:24%">Pha loãng</th><th>Truyền, lưu ý</th></tr>' + ''.join(pha_row(k) for k in pha_parts[i]) + '</table>'
        P.append(dict(sec='E', id=id, title='Cách pha & truyền kháng sinh' + (f' ({i+1}/{len(pha_parts)})'), html=body))
    else:
        P.append(pg(id))
missing = [p['id'] for p in c0.P if p['id'] not in ORDER]
if missing: raise SystemExit('Trang chưa xếp: ' + ', '.join(missing))

# ---------------- tài liệu tham khảo ----------------
order = []
for p in P:
    for grp in re.findall(r'\[\[([\w,]+)\]\]', p['html']):
        for k in grp.split(','):
            if k not in REFS: raise SystemExit('Thiếu tài liệu: ' + k)
            if k not in order: order.append(k)
for k in REFS:
    if k not in order: print('Tài liệu không dùng:', k)
CUOI = ['ATSCAP25', 'EUCASTBP26', 'SAB26', 'REMAPFLU26']  # tài liệu thêm sau: xếp cuối để không làm lệch số cũ
order = [k for k in order if k not in CUOI] + [k for k in CUOI if k in order]
RN = {k: i+1 for i, k in enumerate(order)}

REFS_PER_PAGE = 15
nref_pages = (len(order) + REFS_PER_PAGE - 1) // REFS_PER_PAGE
TOC_PAGES = 3
pno = {}
n = 1; n += 1; pno['cach-dung'] = n
toc_start = n + 1; n += TOC_PAGES
for p in P[1:]:
    n += 1; pno[p['id']] = n
pno['tai-lieu'] = n + 1; n += nref_pages
pno['qr'] = n + 1; n += 1
TOTAL = n

def sub(h):
    def rf(m):
        ks = m.group(1).split(',')
        return '<sup class="rf">' + ','.join(f'<a href="#ref-{RN[k]}">{RN[k]}</a>' for k in ks) + '</sup>'
    h = re.sub(r'\[\[([\w,]+)\]\]', rf, h)
    def x(m):
        i = m.group(1)
        if i not in pno: raise SystemExit('Thiếu trang: ' + i)
        t = next((q['title'] for q in P if q['id'] == i), i)
        return f'<a class="xt" href="#{i}" title="{html.escape(t)}">trang {pno[i]}</a>'
    return re.sub(r'\{\{([\w-]+)\}\}', x, h)

def ref_items(keys):
    out = []
    for k in keys:
        t, u = REFS[k]
        lab = u.replace('https://doi.org/', 'doi:') if 'doi.org' in u else u
        link = f' <a href="{u}">{html.escape(lab)}</a>' if u else ''
        out.append(f'<li id="ref-{RN[k]}" value="{RN[k]}">{html.escape(t)}{link}</li>')
    return out

def qr_svg(data):
    import qrcode, qrcode.image.svg
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2, image_factory=qrcode.image.svg.SvgPathImage)
    q.add_data(data); q.make(fit=True)
    b = io.BytesIO(); q.make_image().save(b)
    s = b.getvalue().decode()
    return s[s.find('<svg'):]

PILL = '<svg class="ecg" viewBox="0 0 148 30" preserveAspectRatio="none" aria-hidden="true"><polyline fill="none" stroke="#7fd1c3" stroke-width="0.9" stroke-linejoin="round" stroke-linecap="round" points="0,18 40,18 46,18 49,14 52,18 60,18 63,22 66,2 69,27 72,18 80,18 85,13 92,18 148,18"/></svg>'

# ================= BẢN IN =================
PCSS = (ROOT/'print.css').read_text() + '''
p.mo{font-style:italic;color:#3c4654;margin-bottom:1.4mm}
table.px td:first-child{font-weight:600;width:27%}
table.px tr.grp td,table.tt tr.grp td{background:color-mix(in srgb,var(--c) 12%,white)!important;font-weight:800;color:var(--c);font-size:8pt;padding:.6mm 1.4mm}
.dz{color:#3c4654;font-weight:400}
.alt{color:#5b6675;font-size:7.6pt;font-weight:400}
table.dt{font-size:7.9pt}
table.dt td{padding:.7mm 1.2mm}
table.tt{font-size:7.9pt}
p.src{margin-top:1mm}
.toc li a{padding:.32mm 0 .32mm 7mm;font-size:8.3pt}
.toc .tg{margin-bottom:1.6mm}
'''
def frame(num, sec, title, body, cls=''):
    name, c = SECS[sec]
    letter = '' if sec == 'M' else sec
    return f'''<section class="page {cls}" style="--c:{COL[c]}">
<header class="ph"><span class="sq">{letter}</span><span class="sn">{name}</span></header>
<h2>{html.escape(title)}</h2>
<div class="body">{body}</div>
<footer class="pf"><span>{TITLE}</span><span class="pn">{num}</span></footer></section>'''

def build_print():
    pages = []
    pages.append(f'''<section class="page cover" style="--c:#16324f">
<div class="band" style="background:#0f3b3a">{PILL}<span class="chip"><img src="{LOGO}" alt="Viên thuốc và vi khuẩn"></span>
<p class="org">BS. Thái Bình Dương</p>
<h1>Sổ tay<br>sử dụng<br>kháng sinh</h1>
<p class="lead">Phác đồ kinh nghiệm theo hội chứng · nhiễm khuẩn liên quan tim mạch can thiệp và mạch máu · chỉnh liều ở bệnh thận mạn chưa lọc máu và lọc máu chu kỳ · công cụ tính lộ trình trên bản web</p></div>
<div class="cv2"><div class="tags">{''.join(f'<span style="--c:{COL[SECS[s][1]]}"><b>{s}</b>{SECS[s][0]}</span>' for s in 'ABCDE')}</div>
<p class="meta">Theo IDSA, ESC 2023, SSC 2021 và 2026, EHRA, KDIGO, ESVS và hướng dẫn Bộ Y tế<br><b>{VERSION}</b></p></div></section>''')
    first = P[0]
    pages.append(frame(2, first['sec'], first['title'], sub(first['html'])))
    groups = []
    for s in 'MABCDE':
        items = [p for p in P if p['sec'] == s]
        if s == 'E': items = items + [dict(id='tai-lieu', title='Tài liệu tham khảo'), dict(id='qr', title='Mã QR: bản web & công cụ tính')]
        rws = ''.join(f'<li><a href="#{p["id"]}"><span>{html.escape(p["title"])}</span><i></i><b>{pno[p["id"]]}</b></a></li>' for p in items)
        groups.append(f'<div class="tg" style="--c:{COL[SECS[s][1]]}"><p class="tgh"><span class="sq">{"" if s=="M" else s}</span>{SECS[s][0]}</p><ul>{rws}</ul></div>')
    splits = [(0, 3), (3, 5), (5, 6)]
    for j, (a, b) in enumerate(splits):
        pages.append(frame(toc_start + j, 'M', 'Mục lục' + (' (tiếp)' if j else ''), ''.join(groups[a:b]), 'toc'))
    for p in P[1:]:
        pages.append(frame(pno[p['id']], p['sec'], p['title'], sub(p['html'])).replace('<section class="page', f'<section id="{p["id"]}" class="page', 1))
    for i in range(nref_pages):
        keys = order[i*REFS_PER_PAGE:(i+1)*REFS_PER_PAGE]
        body = '<ol class="ref">' + ''.join(ref_items(keys)) + '</ol>'
        x = frame(pno['tai-lieu'] + i, 'E', 'Tài liệu tham khảo' + (' (tiếp)' if i else ''), body)
        if i == 0: x = x.replace('<section class="page', '<section id="tai-lieu" class="page', 1)
        pages.append(x)
    pages.append(frame(pno['qr'], 'E', 'Mã QR: bản web & công cụ tính', f'''
<div class="qrbox"><div class="qrimg">{qr_svg(WEB_URL)}</div><div><p class="qrt"><a class="qrl" href="{WEB_URL}">Bản web</a></p>
<p class="small">Quét mã để mở sổ tay trên điện thoại: <b>công cụ tính lộ trình kháng sinh</b> theo cân nặng, chiều cao, giới, creatinin và vấn đề lâm sàng; tra cứu theo mục, tìm kiếm không dấu; đọc được khi mất mạng sau lần mở đầu. Bản PDF mới nhất tải ở trang chủ bản web.</p></div></div>
<div class="box note"><span class="lab">Bản mới nhất</span>Bản web và bản PDF luôn cùng nội dung, cập nhật cùng lúc. Khi in, so phiên bản ở bìa với bản web.</div>
<div class="box warn"><span class="lab">Công cụ hỗ trợ</span>Sổ tay và công cụ tính hỗ trợ quyết định, không thay thế đánh giá lâm sàng, kháng sinh đồ và phác đồ của bệnh viện. Chỗ ghi <span class="ck">ĐỐI CHIẾU</span> cần đối chiếu khoa Dược trước khi áp dụng.</div>
<p class="small">Biên soạn: BS. Thái Bình Dương.</p>'''))
    src = f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{TITLE}</title><style>{PCSS}</style></head><body>{"".join(pages)}</body></html>'
    (ROOT/'sotay.html').write_text(src)
    print('Trang PDF dự kiến:', TOTAL, '| tài liệu:', len(order))

if __name__ == '__main__':
    build_print()
