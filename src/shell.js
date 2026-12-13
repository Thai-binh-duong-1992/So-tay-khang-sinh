
const SEQ=["cach-dung", "diem-moi", "esc-vs-acc", "dinh-nghia", "giai-doan", "chan-doan", "np", "xet-nghiem", "tham-do", "hfpef-chan-doan", "nguyen-nhan", "du-phong", "hfref-tru-cot", "khoi-dong", "lieu-thuoc", "lieu-thuoc-2", "tac-dung-phu", "amt", "loi-tieu-man", "tranh-thuoc", "lvef-cai-thien", "hfpef-dieu-tri", "hfpef-thuc-hanh", "hfpef-kieu-hinh", "amyloid", "cmp-dac-thu", "mat-bu-danh-gia", "mat-bu-xu-tri", "loi-tieu-cap", "van-mach", "soc-tim", "xuat-vien", "icd", "crt", "van-tim", "theo-doi-xa", "giai-doan-d", "rung-nhi", "thieu-sat", "than-kali", "dtd-beo-phi", "mach-vanh-tha", "dong-mac-khac", "ngoai-tru", "giao-duc", "checklist-xv", "phieu-toi-uu", "cong-cu", "bang-tra", "tai-lieu", "qr-lien-he"];
const TT={"cach-dung": "Cách dùng sổ tay & ký hiệu", "diem-moi": "Điểm mới 2024–2026", "esc-vs-acc": "ESC 2026 và ACC/AHA: so sánh nhanh", "dinh-nghia": "Định nghĩa & phân loại theo LVEF", "giai-doan": "Giai đoạn, NYHA & quỹ đạo bệnh", "chan-doan": "Thuật toán chẩn đoán suy tim mạn", "np": "Peptide lợi niệu: ngưỡng & yếu tố nhiễu", "xet-nghiem": "Siêu âm tim: thông số cần có", "tham-do": "Thăm dò bổ sung: chỉ định", "hfpef-chan-doan": "Chẩn đoán HFpEF: H₂FPEF & HFA-PEFF", "nguyen-nhan": "Nguyên nhân & yếu tố thúc đẩy", "du-phong": "Giai đoạn A–B: dự phòng suy tim", "hfref-tru-cot": "HFrEF: bốn nhóm thuốc nền (FMT)", "khoi-dong": "Khởi động & tăng liều: chiến lược thực hành", "lieu-thuoc": "Bảng liều: ARNI, ƯCMC, ARB, chẹn beta", "lieu-thuoc-2": "Bảng liều: MRA, SGLT2i, thuốc bổ trợ", "tac-dung-phu": "Xử trí HA thấp, tăng kali, creatinin, nhịp chậm", "amt": "Thuốc bổ trợ (AMT) trong HFrEF", "loi-tieu-man": "Lợi tiểu trong suy tim mạn", "tranh-thuoc": "Thuốc cần tránh hoặc thận trọng", "lvef-cai-thien": "LVEF 41–49% và LVEF cải thiện", "hfpef-dieu-tri": "HFpEF: điều trị", "hfpef-thuc-hanh": "HFpEF: đơn thuốc thực hành", "hfpef-kieu-hinh": "HFpEF: kiểu hình & bệnh giả HFpEF", "amyloid": "Amyloidosis tim", "cmp-dac-thu": "Bệnh cơ tim đặc thù, ung thư, thai kỳ", "mat-bu-danh-gia": "Suy tim mất bù: đánh giá ban đầu", "mat-bu-xu-tri": "Suy tim mất bù: xử trí ban đầu", "loi-tieu-cap": "Lợi tiểu TM & đề kháng lợi tiểu", "van-mach": "Thuốc giãn mạch, tăng co, vận mạch: liều", "soc-tim": "Sốc tim: phân giai đoạn SCAI & hỗ trợ tuần hoàn", "xuat-vien": "Trước & sau xuất viện: giai đoạn dễ tổn thương", "icd": "ICD dự phòng đột tử", "crt": "CRT & tạo nhịp ở suy tim", "van-tim": "Can thiệp van tim ở bệnh nhân suy tim", "theo-doi-xa": "Theo dõi từ xa & chương trình quản lý", "giai-doan-d": "Suy tim tiến triển (giai đoạn D) & chuyển tuyến", "rung-nhi": "Rung nhĩ ở bệnh nhân suy tim", "thieu-sat": "Thiếu sắt & thiếu máu", "than-kali": "Bệnh thận mạn, tăng kali, hạ natri", "dtd-beo-phi": "Đái tháo đường & béo phì", "mach-vanh-tha": "Bệnh mạch vành & tăng huyết áp", "dong-mac-khac": "Bệnh đồng mắc khác", "ngoai-tru": "Theo dõi ngoại trú & tái khám", "giao-duc": "Giáo dục bệnh nhân & lối sống", "checklist-xv": "Phiếu checklist xuất viện", "phieu-toi-uu": "Phiếu tối ưu điều trị (mỗi lần tái khám)", "cong-cu": "Công cụ tra cứu tương tác", "bang-tra": "Bảng tra nhanh: ngưỡng & con số", "tai-lieu": "Tài liệu tham khảo", "qr-lien-he": "Mã QR & liên hệ"};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const norm=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();
const NX=IDX.map(d=>({...d,n:norm(d.t+' '+d.x),nt:norm(d.t),nx:norm(d.x)}));
function fz(){return `<div class="fz" role="group" aria-label="Cỡ chữ"><button data-z="-1" aria-label="Thu nhỏ chữ">A−</button><button data-z="0" aria-label="Cỡ chữ mặc định">A</button><button data-z="1" aria-label="Phóng to chữ">A+</button></div>`;}
let z=1;try{z=parseFloat(localStorage.getItem('stz'))||1}catch(e){}
function applyZ(){document.documentElement.style.setProperty('--z',z);try{localStorage.setItem('stz',z)}catch(e){}}
$$('.view .paper').forEach(p=>p.insertAdjacentHTML('beforebegin',fz()));
document.addEventListener('click',e=>{const b=e.target.closest('.fz button');if(!b)return;const d=+b.dataset.z;z=d===0?1:Math.min(1.5,Math.max(.85,Math.round((z+d*.1)*100)/100));applyZ();});
applyZ();
$$('.pn2').forEach(n=>{const id=n.dataset.for,i=SEQ.indexOf(id);let h='';
  if(i>0)h+=`<a href="#${SEQ[i-1]}"><small>← Mục trước</small><b>${TT[SEQ[i-1]]}</b></a>`;else h+=`<a href="#home"><small>← Trang chủ</small><b>Mục lục</b></a>`;
  if(i<SEQ.length-1)h+=`<a class="nx" href="#${SEQ[i+1]}"><small>Mục tiếp →</small><b>${TT[SEQ[i+1]]}</b></a>`;else h+=`<a class="nx" href="#home"><small>Trang chủ →</small><b>Mục lục</b></a>`;
  n.innerHTML=h;});
function show(){
  let id=(location.hash||'#home').slice(1),target=null;
  if(!document.getElementById('v-'+id)){const el=id&&document.getElementById(id),v=el&&el.closest('.view');if(v){target=el;id=v.dataset.id;}else id='home';}
  $$('.view').forEach(v=>v.hidden=v.dataset.id!==id);
  $$('.side a.it').forEach(a=>a.classList.toggle('act',a.getAttribute('href')==='#'+id));
  document.title=id==='home'?'Sổ tay suy tim':(TT[id]+' · Sổ tay suy tim');
  document.body.classList.remove('nav');
  if(target){requestAnimationFrame(()=>{target.scrollIntoView({block:'center'});});}else window.scrollTo(0,0);
  const act=$('.side a.it.act');if(act&&innerWidth>960)act.scrollIntoView({block:'nearest'});
}
addEventListener('hashchange',show);show();
$('#menu').onclick=()=>document.body.classList.add('nav');
$('#scrim').onclick=()=>document.body.classList.remove('nav');
addEventListener('keydown',e=>{if(e.key==='Escape'){document.body.classList.remove('nav');$('#top').classList.remove('s');$$('.res').forEach(r=>r.classList.remove('on'));}});
$('#sbtn').onclick=()=>{$('#top').classList.add('s');$('#q1').focus();};
$('#q1').addEventListener('blur',()=>setTimeout(()=>{if(innerWidth<=960&&!$('#q1').value)$('#top').classList.remove('s')},200));
$('#flt').addEventListener('input',e=>{const q=norm(e.target.value.trim());$$('.side .it').forEach(a=>a.classList.toggle('hide',!!q&&!norm(a.textContent).includes(q)));});
function esc(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function snip(d,q){const i=d.nx.indexOf(q);if(i<0)return esc(d.x.slice(0,110))+'…';const a=Math.max(0,i-50),seg=d.x.slice(a,a+140),j=i-a;
  return (a?'…':'')+esc(seg.slice(0,j))+'<mark>'+esc(seg.slice(j,j+q.length))+'</mark>'+esc(seg.slice(j+q.length))+'…';}
function search(inp,box){let sel=-1;
  const run=()=>{const q=norm(inp.value.trim());if(q.length<2){box.classList.remove('on');return;}
    const hits=NX.map(d=>({d,s:(d.nt.includes(q)?10:0)+(d.n.split(q).length-1)})).filter(h=>h.s>0).sort((a,b)=>b.s-a.s);
    box.innerHTML=hits.length?hits.map(h=>`<a href="#${h.d.id}"><b>${esc(h.d.t)}</b><span>${esc(h.d.p)}</span><span>${snip(h.d,q)}</span></a>`).join(''):'<div class="none">Không tìm thấy. Thử từ khác, không cần dấu.</div>';
    box.classList.add('on');sel=-1;};
  inp.addEventListener('input',run);inp.addEventListener('focus',run);
  inp.addEventListener('keydown',e=>{const a=[...box.querySelectorAll('a')];if(!a.length)return;
    if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+a.length)%a.length;a.forEach((x,i)=>x.classList.toggle('sel',i===sel));}
    if(e.key==='Enter'){e.preventDefault();(a[sel]||a[0]).click();}});
  box.addEventListener('click',e=>{if(e.target.closest('a')){box.classList.remove('on');inp.value='';inp.blur();$('#top').classList.remove('s');}});
  document.addEventListener('click',e=>{if(!e.target.closest('.sbox,.hs'))box.classList.remove('on');});}
search($('#q1'),$('#r1'));search($('#q2'),$('#r2'));
if('serviceWorker' in navigator){try{navigator.serviceWorker.register('sw.js').catch(()=>{})}catch(e){}}

}
