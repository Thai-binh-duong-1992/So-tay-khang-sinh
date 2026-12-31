# -*- coding: utf-8 -*-
"""Các trang viết tay. Trang hội chứng (phần B, C, D) sinh tự động từ syn.py; bảng liều sinh từ data.py."""
from c0 import page

page('M', 'cach-dung', 'Cách dùng sổ tay & ký hiệu', '''
<div class="box key"><span class="lab">Ba cách tra</span>
<div class="num"><span class="n">1</span><div><b>Biết hội chứng</b>: phần B (nhiễm khuẩn thường gặp, {{cap}}–{{virus-2}}) và phần C (tim mạch can thiệp, mạch máu, {{c-tong-quan}}–{{graft}}). Mỗi trang có phác đồ kinh nghiệm, thời gian, lưu ý.</div></div>
<div class="num"><span class="n">2</span><div><b>Cần chỉnh liều</b>: bệnh thận mạn chưa lọc máu và lọc máu chu kỳ ở phần D ({{d-uoc-tinh}}–{{d-pd-crrt}}).</div></div>
<div class="num"><span class="n">3</span><div><b>Muốn ra lộ trình cho một bệnh nhân cụ thể</b>: <b>công cụ tính trên bản web</b> ({{cong-cu}}): nhập cân nặng, chiều cao, giới, tuổi, creatinin, tình trạng thận, vấn đề lâm sàng, dị ứng, thuốc tim mạch đang dùng; máy tính CrCl, eGFR, chọn thuốc và liều.</div></div></div>
<h3>Ký hiệu</h3>
<table class="t plain">
<tr><td style="width:30%"><span class="box-s warn-s">ĐỎ</span></td><td>Cảnh báo: nguy hiểm, chống chỉ định, cần hội chẩn ngay</td></tr>
<tr><td><span class="cls g">IDSA mạnh</span> <span class="cls">ESC IIa</span></td><td>Mức khuyến cáo theo hội chuyên ngành, ghi kèm năm ở tài liệu tham khảo</td></tr>
<tr><td><span class="ck">ĐỐI CHIẾU</span></td><td>Liều hoặc thời gian các nguồn chưa thống nhất, hoặc lấy theo thực hành; đối chiếu phác đồ bệnh viện, khoa Dược</td></tr>
<tr><td><span class="vn">VN</span></td><td>Lưu ý riêng tại Việt Nam (kháng thuốc, thuốc sẵn có)</td></tr>
<tr><td><sup class="rf"><a>12</a></sup></td><td>Số tài liệu tham khảo, có DOI ở cuối sổ</td></tr></table>
<h3>Chữ viết tắt</h3>
<p class="small"><b>CrCl</b> độ thanh thải creatinin (Cockcroft-Gault, mL/phút) · <b>eGFR</b> mức lọc cầu thận ước tính (CKD-EPI 2021, mL/phút/1,73 m²) · <b>HD</b> lọc máu chu kỳ (thận nhân tạo 3 lần/tuần) · <b>CRRT</b> lọc máu liên tục · <b>PD</b> thẩm phân phúc mạc · <b>TM</b> tĩnh mạch · <b>MRSA/MSSA</b> tụ cầu vàng kháng/nhạy methicillin · <b>ESBL</b> beta-lactamase phổ rộng · <b>CRE</b> Enterobacterales kháng carbapenem · <b>VNTM</b> viêm nội tâm mạc nhiễm khuẩn · <b>CIED</b> thiết bị điện tử cấy trong tim (máy tạo nhịp, ICD, CRT) · <b>TAVI</b> thay van động mạch chủ qua da · <b>AUC</b> diện tích dưới đường cong nồng độ · <b>MIC</b> nồng độ ức chế tối thiểu · <b>TDM</b> theo dõi nồng độ thuốc.</p>
<div class="box warn"><span class="lab">Công cụ hỗ trợ, không thay quyết định lâm sàng</span>Liều trong sổ dành cho người lớn, chưa tính thai kỳ, xơ gan nặng, ECMO, bỏng. Bác sĩ điều trị chịu trách nhiệm cuối cùng; đối chiếu kháng sinh đồ tại bệnh viện, danh mục thuốc và quy định phê duyệt kháng sinh của Hội đồng Thuốc và Điều trị.</div>
''')

# =============================== A ===============================
page('A', 'a-nguyen-tac', 'Mười bước khi kê kháng sinh', '''
<div class="flow">
<div class="fb fill"><span class="time">1</span><b>Có nhiễm khuẩn thật không?</b> Sốt sau can thiệp, sau thuốc cản quang, viêm tĩnh mạch do hóa chất, huyết khối, gút, phản ứng truyền máu… không cần kháng sinh.</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">2</span><b>Lấy bệnh phẩm trước</b>: cấy máu 2 bộ (hiếu khí + kỵ khí, 2 vị trí), cấy theo ổ (nước tiểu, đờm, dịch). Không để việc lấy mẫu trì hoãn kháng sinh khi sốc.</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">3</span><b>Đúng giờ</b>: sốc hoặc khả năng cao nhiễm khuẩn huyết: trong 1 giờ. Nghi ngờ, không sốc: đánh giá nhanh, cho trong 3 giờ nếu vẫn nghi <span class="cls g">SSC 2026</span>[[SSC26]].</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">4</span><b>Chọn thuốc</b> theo ổ nhiễm, mức nặng, nguy cơ vi khuẩn kháng (kháng sinh trong 90 ngày, nằm viện, catheter, lọc máu), kháng sinh đồ tại khoa, dị ứng, chức năng thận–gan, tương tác thuốc tim mạch.</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">5</span><b>Liều đầu đủ</b> (liều nạp) bất kể chức năng thận. Chỉnh theo thận từ liều thứ hai.</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">6</span><b>Ghi bệnh án</b>: chẩn đoán nhiễm khuẩn, lý do chọn, ngày bắt đầu, ngày dự kiến đánh giá lại và ngày dừng.</div><div class="arr">▼</div>
<div class="fb fill"><span class="time">7</span><b>Đánh giá lại 48–72 giờ</b>: kết quả cấy, đáp ứng lâm sàng. Xuống thang, ngừng thuốc thừa (phủ MRSA khi cấy âm), hoặc ngừng hẳn nếu không phải nhiễm khuẩn.</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">8</span><b>Chuyển uống</b> sớm khi đủ điều kiện ({{a-uong}}).</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">9</span><b>Thời gian ngắn mà đủ</b> ({{a-thoi-gian}}); đếm từ ngày có kháng sinh hiệu quả hoặc kiểm soát ổ nhiễm.</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">10</span><b>Theo dõi an toàn</b>: nồng độ thuốc ({{a-tdm}}), creatinin, K⁺, QTc, công thức máu, tiêu chảy (C. difficile).</div></div>
<div class="box note"><span class="lab"><span class="vn">VN</span> Quản lý sử dụng kháng sinh</span>Bộ Y tế yêu cầu bệnh viện có danh mục kháng sinh cần phê duyệt và cần hội chẩn trước khi dùng, kèm báo cáo tình hình kháng thuốc định kỳ[[BYT5631]]. Phác đồ trong sổ là khung chung; ưu tiên phác đồ và kháng sinh đồ của bệnh viện khi có.</div>
''')

page('A', 'a-pkpd', 'Dược động học, dược lực học & cách cho liều', '''
<table class="t">
<tr><th style="width:24%">Kiểu tác dụng</th><th style="width:28%">Thuốc</th><th>Hệ quả khi cho liều</th></tr>
<tr><td>Phụ thuộc thời gian (%T &gt; MIC)</td><td>Beta-lactam: penicillin, cephalosporin, carbapenem, aztreonam</td><td>Chia nhiều lần hoặc truyền kéo dài 3–4 giờ, truyền liên tục; khi suy thận thường <b>giữ liều, giãn khoảng cách</b> hoặc giảm liều vừa phải.</td></tr>
<tr><td>Phụ thuộc nồng độ (Cmax/MIC)</td><td>Aminoglycoside, daptomycin</td><td>Liều cao 1 lần/ngày; suy thận: <b>giữ liều, giãn khoảng cách</b> (36–48 giờ) theo nồng độ.</td></tr>
<tr><td>AUC/MIC</td><td>Vancomycin, quinolone, linezolid, polymyxin</td><td>Vancomycin đích AUC 400–600 mg·h/L; quinolone: liều đủ cao, giãn khoảng cách khi suy thận.</td></tr></table>
<div class="box key"><span class="lab">Liều nạp không chỉnh theo thận</span>Liều nạp phụ thuộc thể tích phân bố, không phụ thuộc độ thanh thải. Sốc nhiễm khuẩn, phù, giảm albumin, sau bù dịch: thể tích phân bố tăng, nồng độ thấp hơn dự kiến. Vì vậy liều đầu luôn đầy đủ[[MATZKE11]].</div>
<h3>Truyền kéo dài beta-lactam</h3>
<ul><li>SSC 2026 khuyến cáo (mạnh) truyền kéo dài cho liều duy trì beta-lactam, sau liều nạp, ở bệnh nhân nhiễm khuẩn huyết, sốc nhiễm khuẩn; bản 2021 chỉ gợi ý[[SSC26]].</li>
<li>BLING III (7.031 bệnh nhân hồi sức): truyền liên tục không làm giảm tử vong 90 ngày có ý nghĩa thống kê nhưng tăng tỷ lệ khỏi lâm sàng[[BLING3]].</li>
<li>Thực hành: liều nạp truyền 30 phút, sau đó truyền mỗi liều trong 3–4 giờ (pip-tazo, meropenem, cefepime). Kiểm tra độ ổn định dung dịch và tương kỵ với thuốc tim mạch truyền cùng đường.</li></ul>
<h3>Khi liều chuẩn có thể chưa đủ</h3>
<ul><li><b>Tăng thanh thải thận</b> (CrCl &gt; 130 mL/phút: người trẻ, đa chấn thương, bỏng, sau mổ): cân nhắc liều cao, truyền kéo dài, đo nồng độ.</li>
<li><b>Béo phì</b>: vancomycin, daptomycin, aminoglycoside tính theo cân nặng (thực hoặc hiệu chỉnh); beta-lactam dùng liều trên của khoảng liều.</li>
<li><b>Lọc máu liên tục (CRRT), ECMO</b>: thải thuốc tăng, thể tích phân bố tăng; hội chẩn dược lâm sàng ({{d-pd-crrt}}).</li></ul>
<div class="box warn"><span class="lab">Natri và dịch ở bệnh nhân suy tim</span>Nhiều kháng sinh TM mang lượng natri và dịch pha đáng kể (ví dụ piperacillin khoảng 2,8 mEq Na⁺/g). Ở bệnh nhân suy tim, bệnh thận: tính tổng dịch pha mỗi ngày, pha đậm đặc nhất cho phép, ghi vào bilan.</div>
''')

page('A', 'a-di-ung', 'Dị ứng penicillin & phản ứng chéo', '''
<div class="box key"><span class="lab">Điểm chính</span>Trên 95% người khai “dị ứng penicillin” dung nạp được penicillin khi được đánh giá. Nhãn dị ứng không được xác minh làm tăng dùng kháng sinh phổ rộng, tăng MRSA, C. difficile và thất bại điều trị[[AAAAI22]].</div>
<h3>PEN-FAST: phân tầng nguy cơ tại giường</h3>
<table class="t">
<tr><th>Yếu tố</th><th style="width:16%">Điểm</th></tr>
<tr><td><b>F</b>ive: phản ứng xảy ra trong vòng 5 năm</td><td>2</td></tr>
<tr><td><b>A</b>naphylaxis/phù mạch, <b>S</b>: phản ứng da nặng (SJS/TEN, DRESS)</td><td>2</td></tr>
<tr><td><b>T</b>reatment: phản ứng phải điều trị</td><td>1</td></tr>
<tr><td colspan="2">Tổng &lt; 3: nguy cơ thấp (test dương &lt; 5%), có thể thử thuốc trực tiếp theo quy trình; ≥ 3: tránh penicillin, hội chẩn dị ứng[[PENFAST20]].</td></tr></table>
<h3>Chọn beta-lactam khác khi có tiền sử dị ứng penicillin</h3>
<table class="t">
<tr><th style="width:30%">Tiền sử</th><th>Có thể dùng</th></tr>
<tr><td>Ban, mề đay không nặng</td><td>Cephalosporin (mọi thế hệ, trừ loại cùng chuỗi bên), carbapenem: dùng bình thường không cần test.</td></tr>
<tr><td>Phản vệ với penicillin</td><td>Cephalosporin <b>khác chuỗi bên</b> (cefazolin, ceftriaxone, cefepime, ceftazidime), carbapenem: có thể dùng, theo dõi sát liều đầu[[AAAAI22]].</td></tr>
<tr><td>Phản ứng da nặng (SJS/TEN, DRESS, AGEP), viêm thận kẽ, thiếu máu tan máu</td><td><b>Tránh mọi beta-lactam</b> khi chưa có ý kiến chuyên khoa dị ứng. Aztreonam (trừ khi dị ứng ceftazidime), vancomycin, quinolone, aminoglycoside.</td></tr></table>
<h3>Cặp chung chuỗi bên R1 (dễ phản ứng chéo)</h3>
<ul class="small"><li>Ampicillin, amoxicillin ↔ cephalexin, cefadroxil, cefaclor.</li>
<li>Ceftazidime ↔ aztreonam.</li>
<li>Ceftriaxone ↔ cefotaxime, cefepime (chuỗi tương tự).</li>
<li>Cefazolin có chuỗi bên riêng, ít phản ứng chéo.</li></ul>
<div class="box note"><span class="lab">Công cụ web</span>Chọn “Dị ứng penicillin” hoặc “Phản ứng nặng với beta-lactam”: máy tự loại thuốc không phù hợp và đổi phác đồ thay thế.</div>
''')

page('A', 'a-khang-thuoc', 'Vi khuẩn kháng thuốc: chọn thuốc theo vi khuẩn', '''
<div class="box warn"><span class="lab"><span class="vn">VN</span> Tỷ lệ kháng cao</span>VINARES 2016–2017 (13 bệnh viện): MRSA 73% số chủng S. aureus; E. coli sinh ESBL 59%, K. pneumoniae sinh ESBL 40%; Acinetobacter kháng carbapenem 79%, P. aeruginosa kháng carbapenem 45%[[VINARES21]]. Kháng sinh đồ tại bệnh viện quyết định lựa chọn kinh nghiệm.</div>
<table class="t">
<tr><th style="width:24%">Vi khuẩn</th><th>Ưu tiên (IDSA 2026)[[IDSAAMR26]]</th></tr>
<tr><td>Enterobacterales sinh ESBL</td><td>Viêm bàng quang: nitrofurantoin, TMP-SMX. Tiết niệu có biến chứng: TMP-SMX hoặc quinolone nếu nhạy, không thì carbapenem. Nhiễm khuẩn huyết, ổ khác: <b>carbapenem</b> (meropenem; ertapenem khi ổn định), rồi chuyển uống nếu nhạy; không dùng pip-tazo dù kháng sinh đồ nhạy (MERINO)[[MERINO18]].</td></tr>
<tr><td>AmpC (Enterobacter cloacae, Klebsiella aerogenes, Citrobacter freundii)</td><td>Cefepime khi MIC ≤ 8 mg/L và không có ESBL; tránh ceftriaxone cho nhiễm khuẩn nặng (dễ chọn lọc kháng).</td></tr>
<tr><td>Enterobacterales kháng carbapenem (CRE)</td><td>Phải biết loại carbapenemase. KPC, OXA-48: ceftazidime-avibactam (hoặc meropenem-vaborbactam, imipenem-relebactam với KPC). NDM: aztreonam-avibactam hoặc cefiderocol; không có thì ceftazidime-avibactam <b>+ aztreonam</b>.</td></tr>
<tr><td>P. aeruginosa kháng khó điều trị</td><td>Ceftolozane-tazobactam (ưu tiên khi viêm phổi), ceftazidime-avibactam, imipenem-relebactam theo kháng sinh đồ; cefiderocol là thay thế ngoài đường niệu.</td></tr>
<tr><td>A. baumannii kháng carbapenem</td><td>Sulbactam-durlobactam + carbapenem. Chưa có thuốc này: ampicillin-sulbactam liều cao (sulbactam 9 g/ngày) phối hợp cefiderocol, minocycline hoặc polymyxin B.</td></tr>
<tr><td>S. maltophilia</td><td>Cefiderocol đơn trị. Thay thế: phối hợp 2 thuốc trong số TMP-SMX, minocycline, levofloxacin, aztreonam-avibactam.</td></tr>
<tr><td>MRSA</td><td>Vancomycin hoặc daptomycin (khuẩn huyết, VNTM); linezolid hoặc vancomycin (viêm phổi)[[IDSAMRSA11]].</td></tr>
<tr><td>Enterococcus kháng vancomycin</td><td>Linezolid; daptomycin liều cao 8–12 mg/kg cho khuẩn huyết.</td></tr></table>
<p class="small">Nhiều thuốc mới (sulbactam-durlobactam, cefiderocol, ceftolozane-tazobactam) có thể chưa có hoặc chưa trong danh mục bảo hiểm tại Việt Nam: hội chẩn khoa Dược, Vi sinh, Truyền nhiễm.</p>
''')

page('A', 'a-tdm', 'Theo dõi nồng độ: vancomycin & aminoglycoside', '''
<h3>Vancomycin (đồng thuận ASHP/IDSA/SIDP 2020)[[RYBAK20]]</h3>
<table class="t">
<tr><td style="width:30%">Đích</td><td>AUC₂₄ 400–600 mg·h/L (giả định MIC 1 mg/L) cho nhiễm khuẩn MRSA nặng. Không còn khuyến cáo nồng độ đáy 15–20 mg/L đơn thuần: tăng độc thận mà không tăng hiệu quả.</td></tr>
<tr><td>Cách ước tính AUC</td><td>Phần mềm Bayes (1–2 mẫu) hoặc 2 mẫu ở trạng thái ổn định (đỉnh 1–2 giờ sau truyền + đáy) theo công thức động học bậc nhất.</td></tr>
<tr><td>Liều nạp</td><td>20–35 mg/kg cân nặng thực (tối đa 3 g) ở bệnh nhân nặng, kể cả suy thận, lọc máu.</td></tr>
<tr><td>Duy trì</td><td>15–20 mg/kg mỗi 8–12 giờ khi thận bình thường; thận kém: giảm tổng liều ngày, giãn khoảng cách theo AUC (bảng tính sẵn {{vanco-1}}).</td></tr>
<tr><td>Lọc máu chu kỳ</td><td>Theo nồng độ trước lọc 15–20 mg/L (tương ứng AUC mục tiêu); đo ít nhất mỗi tuần.</td></tr>
<tr><td>Truyền</td><td>≤ 10 mg/phút và không dưới 60 phút (1 g ≈ 100 phút, 1,5 g 150 phút, 2 g 200 phút) để tránh phản ứng truyền (đỏ da, tụt áp).</td></tr></table>
<div class="box warn"><span class="lab">Độc thận</span>Nguy cơ tăng khi AUC &gt; 600–800, dùng &gt; 7 ngày, phối hợp aminoglycoside, lợi tiểu quai liều cao, thuốc cản quang. Đo creatinin mỗi 24–48 giờ.</div>
<h3>Aminoglycoside</h3>
<ul><li><b>Liều mở rộng</b> (gentamicin 5–7 mg/kg, amikacin 15–20 mg/kg): đo 1 nồng độ 6–14 giờ sau liều đầu, đặt lên toán đồ Hartford để chọn khoảng cách 24/36/48 giờ[[NICOLAU95]].</li>
<li><b>Liều hiệp đồng</b> (viêm nội tâm mạc, gentamicin 3 mg/kg/ngày): nồng độ đáy &lt; 1 mg/L.</li>
<li>Cân nặng tính liều: cân nặng lý tưởng; dùng cân nặng hiệu chỉnh khi thực &gt; 120% lý tưởng.</li>
<li>Không dùng liều mở rộng khi CrCl &lt; 20 mL/phút, cổ trướng, bỏng &gt; 20%, thai kỳ.</li>
<li>Thời gian càng ngắn càng tốt (thường ≤ 3–5 ngày trừ chỉ định đặc biệt).</li></ul>
''')

page('A', 'a-thoi-gian', 'Thời gian điều trị: ngắn mà đủ', '''
<table class="t">
<tr><th style="width:42%">Bệnh cảnh</th><th>Thời gian (khi đáp ứng tốt)</th></tr>
<tr><td>Viêm phổi cộng đồng</td><td>Không nặng, đã ổn định: có thể &lt; 5 ngày, tối thiểu 3 ngày[[ATSCAP25]]; nặng: ≥ 5 ngày, đã ổn định lâm sàng 48 giờ[[IDSACAP19]]</td></tr>
<tr><td>Viêm phổi bệnh viện, thở máy</td><td>7 ngày[[IDSAHAP16]]</td></tr>
<tr><td>Viêm bàng quang không biến chứng</td><td>1–7 ngày tùy thuốc (fosfomycin 1 liều, nitrofurantoin 5 ngày)</td></tr>
<tr><td>Nhiễm khuẩn tiết niệu có biến chứng, viêm thận bể thận, kể cả khuẩn huyết Gram âm</td><td>7 ngày (beta-lactam) hoặc 5–7 ngày (quinolone)[[IDSACUTI25]]</td></tr>
<tr><td>Nhiễm khuẩn ổ bụng đã kiểm soát ổ</td><td>4 ngày[[STOPIT15]]</td></tr>
<tr><td>Viêm đường mật đã dẫn lưu</td><td>4–7 ngày[[TG18]]</td></tr>
<tr><td>Viêm mô tế bào</td><td>5 ngày, kéo dài nếu chưa cải thiện[[IDSASSTI14]]</td></tr>
<tr><td>Khuẩn huyết do tụ cầu coagulase âm, đã rút catheter</td><td>5–7 ngày</td></tr>
<tr><td>Khuẩn huyết S. aureus không biến chứng</td><td>≥ 14 ngày TM; có biến chứng 4–6 tuần[[IDSAMRSA11]]; nguy cơ cao mà không thấy ổ sâu: {{sab}}</td></tr>
<tr><td>Nhiễm khuẩn túi máy (đã rút hệ thống)</td><td>Có mủ 10 ngày, chỉ lộ máy 7 ngày[[AHACIED24]]; EHRA 10–14 ngày[[EHRA20]]</td></tr>
<tr><td>VNTM van tự nhiên / van nhân tạo</td><td>2–6 tuần theo vi khuẩn / ≥ 6 tuần[[ESCIE23]]</td></tr>
<tr><td>C. difficile</td><td>10 ngày[[IDSACDI21]]</td></tr></table>
<div class="box key"><span class="lab">Đếm ngày từ đâu</span>Từ ngày đầu tiên dùng kháng sinh còn nhạy với vi khuẩn (không tính ngày dùng thuốc vi khuẩn kháng), hoặc từ ngày kiểm soát ổ nhiễm (mổ, dẫn lưu, rút catheter). Viêm nội tâm mạc: từ ngày cấy máu âm đầu tiên.</div>
<div class="box note"><span class="lab">Procalcitonin</span>Hỗ trợ quyết định ngừng kháng sinh ở viêm phổi, nhiễm khuẩn huyết khi giảm ≥ 80% so với đỉnh hoặc &lt; 0,5 ng/mL, kết hợp lâm sàng. SSC 2026 gợi ý cách này (có điều kiện) nhưng không nêu mốc số[[SSC26]]. Không dùng để quyết định bắt đầu kháng sinh. Procalcitonin tăng không do nhiễm khuẩn sau phẫu thuật tim, sốc tim, ngừng tuần hoàn.</div>
''')

page('A', 'a-uong', 'Xuống thang & chuyển đường uống', '''
<h3>Điều kiện chuyển uống</h3>
<ul class="chk"><li>Hết sốt ≥ 24–48 giờ, huyết động ổn, bạch cầu và CRP giảm</li>
<li>Uống và hấp thu được (không nôn, không liệt ruột, không sốc)</li>
<li>Có thuốc uống còn nhạy và đạt nồng độ tại ổ nhiễm</li>
<li>Không thuộc nhóm cần TM kéo dài: VNTM giai đoạn đầu, khuẩn huyết S. aureus, viêm màng não, áp xe chưa dẫn lưu, giảm bạch cầu hạt</li></ul>
<table class="t">
<tr><th style="width:42%">Sinh khả dụng uống cao (≥ 80%)</th><th>Ghi chú</th></tr>
<tr><td>Levofloxacin, moxifloxacin, ciprofloxacin</td><td>Uống cách xa canxi, sắt, magnesi, nhôm ≥ 2 giờ</td></tr>
<tr><td>Linezolid, TMP-SMX, doxycycline</td><td>Liều uống = liều TM</td></tr>
<tr><td>Metronidazole, rifampicin</td><td>Liều uống = liều TM</td></tr>
<tr><td>Clindamycin</td><td>Uống 300–450 mg mỗi 6 giờ (tối đa 1,8 g/ngày). <b>Không</b> lấy liều TM 600–900 mg mỗi 8 giờ[[IDSASSTI14]]</td></tr>
<tr><td colspan="2"><b>Beta-lactam uống</b> (amoxicillin-clavulanate, cefuroxime, cefixime) có sinh khả dụng thấp hơn: dùng khi ổ nhiễm đã kiểm soát, liều cao.</td></tr></table>
<h3>Xuống thang sau kết quả cấy</h3>
<ul><li>Ngừng phủ MRSA khi cấy và PCR mũi họng MRSA âm (viêm phổi).</li>
<li>Ngừng thuốc Gram âm thứ hai khi có kháng sinh đồ.</li>
<li>Chuyển sang phổ hẹp nhất còn nhạy: MSSA → cefazolin/oxacillin; liên cầu → penicillin, ceftriaxone; E. coli nhạy → ceftriaxone, cefuroxime.</li>
<li>Carbapenem chỉ giữ khi vi khuẩn sinh ESBL hoặc kháng thuốc khác.</li></ul>
<div class="box key"><span class="lab">Viêm nội tâm mạc: điều trị uống từng phần</span>POET: bệnh nhân VNTM tim trái do liên cầu, E. faecalis, S. aureus, tụ cầu coagulase âm, ổn định sau ≥ 10 ngày TM, chuyển phối hợp 2 thuốc uống không kém điều trị TM hoàn toàn[[POET19]]; ESC 2023: nên cân nhắc, nhóm IIa mức A. Siêu âm qua thực quản trước khi chuyển sang uống là khuyến cáo riêng, nhóm I[[ESCIE23]].</div>
''')

# =============================== C (trang viết tay) ===============================
page('C', 'c-tong-quan', 'Nhiễm khuẩn liên quan can thiệp tim mạch: tổng quan', '''
<table class="t">
<tr><th style="width:27%">Thủ thuật</th><th style="width:37%">Nhiễm khuẩn cần nghĩ tới</th><th>Xem</th></tr>
<tr><td>Chụp, can thiệp mạch vành, mạch ngoại biên</td><td>Nhiễm khuẩn vị trí chọc (đùi &gt; quay), dụng cụ đóng mạch, giả phình nhiễm khuẩn; hiếm: nhiễm khuẩn stent</td><td>{{cho-choc}}</td></tr>
<tr><td>Cấy máy tạo nhịp, ICD, CRT</td><td>Nhiễm khuẩn túi máy, dây điện cực, VNTM liên quan thiết bị</td><td>{{cied-tui}}, {{cied-day}}</td></tr>
<tr><td>TAVI, TEER, đóng tiểu nhĩ, đóng lỗ thông</td><td>VNTM van/dụng cụ nhân tạo (Enterococcus, tụ cầu)</td><td>{{ie-nhan-tao}}</td></tr>
<tr><td>Catheter TM trung tâm, dây tạo nhịp tạm, bóng đối xung, ECMO</td><td>Khuẩn huyết liên quan catheter, nhiễm khuẩn chân catheter</td><td>{{crbsi}}</td></tr>
<tr><td>Stent graft động mạch chủ, phẫu thuật mạch máu</td><td>Nhiễm khuẩn mảnh ghép, rò động mạch chủ–ruột</td><td>{{graft}}</td></tr>
<tr><td>Bệnh nhân lọc máu đi can thiệp</td><td>Nhiễm khuẩn catheter lọc máu, khuẩn huyết S. aureus</td><td>{{cath-hd}}</td></tr></table>
<div class="box key"><span class="lab">Phòng ngừa trong phòng can thiệp</span><ul>
<li>Vô khuẩn như phòng mổ với thủ thuật cấy dụng cụ: rửa tay ngoại khoa, áo choàng, sát khuẩn da chlorhexidine-cồn, khăn phủ rộng.</li>
<li>Hạn chế chọc lại, giảm thời gian lưu sheath; rút dây tạo nhịp tạm, catheter TM đùi sớm nhất có thể.</li>
<li>Kháng sinh dự phòng chỉ cho thủ thuật cấy dụng cụ ({{du-phong}}); không dùng cho chụp, nong, đặt stent thường quy.</li>
<li>Tránh tụ máu túi máy: cân nhắc tiếp tục kháng đông thay vì bắc cầu heparin (bridging làm tăng tụ máu, tụ máu làm tăng nhiễm khuẩn túi máy)[[EHRA20]].</li></ul></div>
<div class="box warn"><span class="lab">Khuẩn huyết S. aureus ở bệnh nhân có thiết bị trong tim</span>Luôn nghĩ đến nhiễm thiết bị hoặc VNTM: siêu âm tim qua thực quản, cấy máu lặp lại, hội chẩn sớm Endocarditis Team. Không điều trị như khuẩn huyết đơn thuần 14 ngày khi chưa loại trừ.</div>
''')

page('C', 'c-ie-dich', 'Viêm nội tâm mạc: kháng sinh đích theo vi khuẩn', '''
<table class="t">
<tr><th style="width:21%">Vi khuẩn</th><th>Phác đồ (người lớn, thận bình thường)[[ESCIE23,AHAIE26]]</th><th style="width:22%">Thời gian</th></tr>
<tr><td>Liên cầu nhạy penicillin</td><td>Penicillin G 12–18 triệu đơn vị/ngày chia 4–6, hoặc amoxicillin 100–200 mg/kg/ngày chia 4–6, hoặc ceftriaxone 2 g/ngày. Van nhân tạo (AHA): penicillin G 24 triệu đơn vị/ngày</td><td>4 tuần (van nhân tạo 6 tuần)</td></tr>
<tr><td>Liên cầu nhạy trung gian</td><td>Ceftriaxone 2 g/ngày đơn trị khi ceftriaxone MIC ≤ 0,5 mg/L (AHA 2026); ESC: + gentamicin 2 tuần đầu</td><td>4 tuần (van nhân tạo 6 tuần)</td></tr>
<tr><td>Liên cầu kháng penicillin (MIC ≥ 4)</td><td>Ceftriaxone 2 g/ngày + gentamicin 3 mg/kg/ngày 2 tuần đầu, hoặc vancomycin 30 mg/kg/ngày (AHA 2026)</td><td>4 tuần (van nhân tạo 6 tuần)</td></tr>
<tr><td>MSSA, van tự nhiên</td><td>(Flu)cloxacillin/oxacillin 12 g/ngày chia 4–6, hoặc cefazolin 6 g/ngày chia 3</td><td>ESC 4–6 tuần; AHA 6 tuần</td></tr>
<tr><td>MRSA, van tự nhiên</td><td>Vancomycin theo AUC, hoặc daptomycin 10 mg/kg/ngày (AHA 8–12)</td><td>ESC 4–6 tuần; AHA 6 tuần</td></tr>
<tr><td>Tụ cầu, van nhân tạo</td><td>Thuốc nền như trên + rifampicin 900 mg/ngày chia 3 (hội chẩn: AHA 2026 chưa thống nhất). <b>Không thêm gentamicin</b>: AHA 2026 cho là hại hơn lợi; ESC 2023 còn ghi 3 mg/kg/ngày × 2 tuần</td><td>≥ 6 tuần</td></tr>
<tr><td>E. faecalis nhạy ampicillin</td><td>Ampicillin 200 mg/kg/ngày (12 g) chia 4–6 + ceftriaxone 4 g/ngày chia 2 (ưu tiên, không độc thận), hoặc ampicillin + gentamicin 3 mg/kg/ngày <b>chỉ 2 tuần đầu</b> (kháng mức cao: bỏ)</td><td>6 tuần</td></tr>
<tr><td>HACEK</td><td>Ceftriaxone 2 g/ngày</td><td>4 tuần (van nhân tạo 6 tuần)</td></tr></table>
<div class="box key"><span class="lab">Ở bệnh nhân lọc máu, bệnh thận mạn</span><ul>
<li>Ưu tiên phác đồ không aminoglycoside (ampicillin + ceftriaxone cho Enterococcus; cefazolin cho MSSA).</li>
<li>Cefazolin cho MSSA ở bệnh nhân lọc máu: liều sau mỗi lần lọc (bảng {{bang-hd-1}}), thuận tiện và hiệu quả hơn vancomycin.</li>
<li>Daptomycin: mỗi 48 giờ, cho sau lọc; theo dõi CK. Penicillin G muối kali: khoảng 1,7 mEq K⁺ mỗi triệu đơn vị.</li></ul></div>
<div class="box warn"><span class="lab">Hội chẩn phẫu thuật</span>Áp xe quanh vòng van, block nhĩ thất mới, suy tim do hở van, cấy máu dương kéo dài, nấm, vi khuẩn đa kháng, S. aureus trên van nhân tạo: hội chẩn sớm. <b>Sau mổ</b>: trừ số ngày đã điều trị trước mổ, nhưng còn tối thiểu 14 ngày sau mổ; cấy van dương không phải tính lại từ đầu[[AHAIE26]]. <b>E. faecalis, S. gallolyticus</b>: nên nội soi đại tràng tìm u.</div>
''')

# =============================== D (trang viết tay) ===============================
page('D', 'd-uoc-tinh', 'Ước tính chức năng thận để chỉnh liều', '''
<div class="box key"><span class="lab">Cockcroft-Gault (CrCl, mL/phút)</span>
CrCl = (140 − tuổi) × cân nặng (kg) ÷ (72 × creatinin mg/dL) × 0,85 nếu nữ.<br>
Đổi đơn vị: creatinin (mg/dL) = creatinin (µmol/L) ÷ 88,4[[CG76]].</div>
<table class="t">
<tr><th style="width:36%">Cân nặng đưa vào công thức</th><th>Khi nào</th></tr>
<tr><td>Cân nặng lý tưởng (IBW)</td><td>Cân nặng thực từ 100% đến 120% IBW. IBW nam = 50 + 0,91 × (cao cm − 152,4); nữ = 45,5 + 0,91 × (cao cm − 152,4)</td></tr>
<tr><td>Cân nặng thực</td><td>Thực &lt; IBW</td></tr>
<tr><td>Cân nặng hiệu chỉnh</td><td>Thực &gt; 120% IBW: IBW + 0,4 × (thực − IBW)</td></tr></table>
<div class="box key"><span class="lab">CKD-EPI 2021 (eGFR, không dùng hệ số chủng tộc)</span>
eGFR = 142 × min(Scr/κ, 1)<sup>α</sup> × max(Scr/κ, 1)<sup>−1,200</sup> × 0,9938<sup>tuổi</sup> × 1,012 nếu nữ; κ = 0,7 (nữ), 0,9 (nam); α = −0,241 (nữ), −0,302 (nam)[[CKDEPI21]].<br>
eGFR tuyệt đối (mL/phút) = eGFR × diện tích da ÷ 1,73 (dùng cho liều thuốc khi cơ thể rất to hoặc rất nhỏ)[[KDIGO24]].</div>
<h3>Dùng giá trị nào?</h3>
<ul><li>Hầu hết bảng liều trên nhãn thuốc xây dựng theo <b>CrCl Cockcroft-Gault</b>: sổ tay và công cụ web chỉnh liều theo CrCl, hiển thị kèm eGFR để đối chiếu.</li>
<li>KDIGO chấp nhận eGFR (đã bỏ chuẩn hóa diện tích da) cho chỉnh liều; khi hai giá trị chênh nhau ở thuốc phạm vi điều trị hẹp, chọn theo lâm sàng và đo nồng độ[[KDIGO24,MATZKE11]].</li></ul>
<div class="box warn"><span class="lab">Khi công thức sai</span><ul>
<li><b>Tổn thương thận cấp</b>, creatinin đang tăng hay giảm: mọi công thức đều sai. Cho liều đầu đủ, chỉnh theo xu hướng creatinin, nước tiểu, đo nồng độ.</li>
<li>Người cao tuổi ít cơ, suy kiệt, cắt cụt chi, liệt: creatinin thấp giả, ước tính quá cao. Cân nhắc cystatin C.</li>
<li>Béo phì nặng, phù toàn thân, thai kỳ, xơ gan.</li></ul></div>
''')

page('D', 'd-nguyen-tac', 'Bệnh thận mạn chưa lọc máu: nguyên tắc chỉnh liều', '''
<div class="flow">
<div class="fb fill"><b>1. Liều nạp đầy đủ</b> như người thận bình thường.</div><div class="arr">▼</div>
<div class="fb soft"><b>2. Tính CrCl</b> ({{d-uoc-tinh}}); creatinin không ổn định thì coi như tổn thương thận cấp.</div><div class="arr">▼</div>
<div class="fb soft"><b>3. Tra bảng</b> ({{bang-ckd-1}}): giảm liều mỗi lần hoặc giãn khoảng cách. Beta-lactam thường giảm vừa phải để giữ thời gian trên MIC; aminoglycoside, quinolone giữ liều, giãn khoảng cách.</div><div class="arr">▼</div>
<div class="fb soft"><b>4. Đánh giá lại CrCl mỗi 24–72 giờ</b>: nhiễm khuẩn cải thiện thường làm chức năng thận hồi phục, cần tăng liều trở lại.</div></div>
<table class="t">
<tr><th style="width:38%">Nhóm</th><th>Thuốc</th></tr>
<tr><td>Không cần chỉnh theo thận</td><td>Ceftriaxone, oxacillin/cloxacillin, clindamycin, doxycycline, linezolid, moxifloxacin, azithromycin, metronidazole, rifampicin, tigecycline, polymyxin B</td></tr>
<tr><td>Chỉnh theo CrCl</td><td>Đa số beta-lactam, carbapenem, vancomycin, teicoplanin, daptomycin, aminoglycoside, levofloxacin, ciprofloxacin, clarithromycin, TMP-SMX, colistin</td></tr>
<tr><td>Tránh</td><td>Nitrofurantoin (CrCl &lt; 30)[[BEERS23]]; TMP-SMX (CrCl &lt; 15); aminoglycoside khi có lựa chọn khác; imipenem khi CrCl &lt; 15 không lọc máu</td></tr></table>
<div class="box warn"><span class="lab">Độc tính tăng ở bệnh thận mạn</span><ul>
<li>Cefepime, carbapenem (nhất là imipenem), penicillin liều cao: bệnh não, giật cơ, co giật. Nghĩ đến khi bệnh nhân lú lẫn mới.</li>
<li>Quinolone: rối loạn đường huyết, QT, viêm gân.</li>
<li>Linezolid: giảm tiểu cầu sớm hơn, nhiều hơn.</li>
<li>TMP-SMX: tăng kali, tăng creatinin giả (ức chế bài tiết ống thận, không giảm mức lọc thật).</li>
<li>Aminoglycoside, vancomycin, colistin: làm nặng thêm bệnh thận mạn, mất chức năng thận tồn dư.</li></ul></div>
<p class="small">Bảng liều: nhãn thuốc FDA[[LABEL]], đồng thuận chuyên ngành; đối chiếu Sanford Guide[[SANFORD]] và tờ hướng dẫn chế phẩm tại bệnh viện[[TTSP]].</p>
''')

page('D', 'd-hd', 'Lọc máu chu kỳ: nguyên tắc dùng kháng sinh', '''
<div class="box key"><span class="lab">Năm điều cần nhớ</span>
<div class="num"><span class="n">1</span><div><b>Liều nạp cho ngay</b>, không chờ buổi lọc.</div></div>
<div class="num"><span class="n">2</span><div><b>Thuốc bị lọc</b> (beta-lactam, carbapenem, aminoglycoside, vancomycin với màng high-flux, levofloxacin, metronidazole, fluconazole): ngày lọc cho liều <b>sau khi kết thúc lọc</b>, hoặc thêm liều bổ sung sau lọc.</div></div>
<div class="num"><span class="n">3</span><div><b>Thuốc ít bị lọc</b> (ceftriaxone, oxacillin, linezolid một phần, moxifloxacin, doxycycline, clindamycin, polymyxin B): không cần liều bổ sung.</div></div>
<div class="num"><span class="n">4</span><div><b>Liều sau lọc 3 lần/tuần</b> thuận tiện cho bệnh nhân ngoại trú: vancomycin, cefazolin, ceftazidime, gentamicin cho cuối buổi lọc, có thể không cần đường truyền TM giữa các buổi.</div></div>
<div class="num"><span class="n">5</span><div><b>Còn nước tiểu tồn dư</b>: tránh aminoglycoside, hạn chế thuốc độc thận để giữ chức năng tồn dư.</div></div></div>
<table class="t">
<tr><th style="width:26%">Thuốc</th><th>Phác đồ sau lọc (3 lần/tuần)[[HEINTZ09,RYBAK20]]</th></tr>
<tr><td>Vancomycin</td><td>Nạp 25 mg/kg (tối đa 3 g); sau đó 7,5–10 mg/kg (500–1000 mg) sau mỗi buổi lọc; nồng độ trước lọc 15–20 mg/L</td></tr>
<tr><td>Cefazolin</td><td>2 g sau buổi lọc thứ 2 và 4, 3 g sau buổi lọc trước khoảng nghỉ 72 giờ <span class="ck">ĐỐI CHIẾU</span></td></tr>
<tr><td>Ceftazidime</td><td>1 g nạp; 1 g sau mỗi buổi lọc</td></tr>
<tr><td>Gentamicin</td><td>2 mg/kg nạp; 1–1,5 mg/kg sau mỗi buổi lọc; theo nồng độ trước lọc</td></tr>
<tr><td>Daptomycin</td><td>6–10 mg/kg sau mỗi buổi lọc (mỗi 48 giờ)</td></tr></table>
<div class="box warn"><span class="lab">Bảo tồn tĩnh mạch</span>Bệnh nhân bệnh thận mạn giai đoạn 4–5 và lọc máu: tránh PICC, tránh truyền và lấy máu ở tay đã có hoặc dự kiến làm cầu nối động–tĩnh mạch[[KDOQI19]]. Ghi rõ tay có cầu nối trên y lệnh và đầu giường.</div>
<p class="small">Lọc máu dài (SLED, lọc ban đêm 8 giờ), lọc máu liên tục: liều khác hẳn, xem {{d-pd-crrt}}.</p>
''')

page('D', 'd-than-doc', 'Kháng sinh, thuốc cản quang & độc thận sau can thiệp', '''
<div class="box key"><span class="lab">Bệnh cảnh hay gặp ở khoa tim mạch can thiệp</span>Bệnh nhân bệnh thận mạn vừa chụp, can thiệp mạch vành (thuốc cản quang), đang dùng lợi tiểu quai liều cao, ƯCMC/ARB, rồi xuất hiện nhiễm khuẩn cần vancomycin hoặc aminoglycoside.</div>
<table class="t">
<tr><th style="width:36%">Tình huống</th><th>Cách làm</th></tr>
<tr><td>Cần phủ MRSA trong 72 giờ sau dùng thuốc cản quang</td><td>Vancomycin vẫn dùng khi có chỉ định; theo AUC (không nhắm nồng độ đáy cao), creatinin mỗi 24 giờ, ngừng ngay khi cấy âm. Linezolid là lựa chọn không độc thận cho viêm phổi, da mô mềm.</td></tr>
<tr><td>Cần phủ Gram âm</td><td>Ưu tiên beta-lactam; tránh thêm aminoglycoside trừ sốc và nguy cơ đa kháng cao, nếu dùng chỉ 1–3 ngày.</td></tr>
<tr><td>Vancomycin + piperacillin-tazobactam</td><td>Nhiều nghiên cứu quan sát ghi nhận tăng tổn thương thận cấp so với vancomycin + cefepime/meropenem; thử nghiệm ACORN (cefepime so với pip-tazo, không bắt buộc vancomycin) không thấy khác biệt tổn thương thận nhưng cefepime gây rối loạn thần kinh nhiều hơn[[ACORN23]].</td></tr>
<tr><td>Đang dùng ƯCMC/ARB/MRA + TMP-SMX</td><td>Tăng kali: đo K⁺ sau 48–72 giờ hoặc chọn thuốc khác.</td></tr>
<tr><td>Lợi tiểu quai liều cao + aminoglycoside</td><td>Cộng độc tai và thận: tránh phối hợp.</td></tr></table>
<div class="box warn"><span class="lab">Phân biệt tăng creatinin</span><ul>
<li>Bệnh thận do thuốc cản quang: creatinin tăng 24–72 giờ sau thủ thuật.</li>
<li>Do kháng sinh: vancomycin, aminoglycoside (sau 5–7 ngày), viêm thận kẽ do beta-lactam, PPI (kèm ban, tăng bạch cầu ái toan).</li>
<li>Thuyên tắc cholesterol sau thủ thuật: tăng dần qua nhiều tuần, mảng tím ở chân.</li>
<li>TMP-SMX: tăng creatinin giả, không giảm lọc thật.</li></ul></div>
''')

page('D', 'd-pd-crrt', 'Thẩm phân phúc mạc & lọc máu liên tục', '''
<h3>Thẩm phân phúc mạc (PD)</h3>
<ul><li><b>Viêm phúc mạc</b> (dịch đục, đau bụng, bạch cầu dịch &gt; 100/µL với &gt; 50% đa nhân): kháng sinh <b>đường phúc mạc</b> ưu tiên hơn đường TM; phủ Gram dương (vancomycin hoặc cephalosporin thế hệ 1) và Gram âm (cephalosporin thế hệ 3 hoặc aminoglycoside)[[ISPD22]].</li>
<li>Liều trong túi dịch, cách ngâm: theo bảng của ISPD 2022 và quy trình đơn vị thận nhân tạo <span class="ck">ĐỐI CHIẾU</span>.</li>
<li>Nhiễm khuẩn ngoài phúc mạc ở bệnh nhân PD: dùng liều như CrCl &lt; 10 mL/phút.</li></ul>
<h3>Lọc máu liên tục (CRRT)</h3>
<ul><li>Thải thuốc phụ thuộc lưu lượng dịch thải (effluent) và kiểu lọc; liều thường <b>cao hơn</b> liều HD, gần với CrCl 30–50 mL/phút[[HEINTZ09]].</li>
<li>Hay bị thiếu liều ở bệnh nhân sốc: liều nạp đầy đủ, beta-lactam truyền kéo dài, đo nồng độ vancomycin trong 24 giờ đầu.</li>
<li>Ngừng CRRT hoặc chuyển HD: chỉnh lại liều ngay.</li>
<li>Colistin khi CRRT: 220 mg CBA mỗi 12 giờ[[POLY19]].</li></ul>
<div class="box warn"><span class="lab">Hội chẩn dược lâm sàng</span>Công cụ tính trên web chỉ hỗ trợ bệnh thận mạn chưa lọc máu và lọc máu chu kỳ 3 lần/tuần. Bệnh nhân PD, CRRT, SLED, ECMO cần cá thể hóa liều và đo nồng độ.</div>
''')

# =============================== E (trang viết tay) ===============================
page('E', 'cong-cu', 'Công cụ tính lộ trình kháng sinh', '''
<p>Công cụ chạy trên <b>bản web</b> của sổ tay (quét mã QR ở trang cuối), dùng được khi mất mạng sau lần mở đầu. Không lưu và không gửi dữ liệu bệnh nhân đi đâu.</p>
<div class="box key"><span class="lab">Nhập</span>Tuổi, giới, cân nặng, chiều cao, creatinin (µmol/L hoặc mg/dL), tình trạng thận (bình thường, bệnh thận mạn chưa lọc máu, lọc máu chu kỳ), vấn đề lâm sàng (22 hội chứng ở phần B, C, D), yếu tố nguy cơ (nặng, MRSA, Pseudomonas, ESBL), dị ứng, QTc, thuốc tim mạch đang dùng.</div>
<div class="box key"><span class="lab">Máy tính bằng code</span><ul>
<li>Cân nặng lý tưởng, hiệu chỉnh, BMI, diện tích da; chọn cân nặng đưa vào Cockcroft-Gault ({{d-uoc-tinh}}).</li>
<li>CrCl Cockcroft-Gault, eGFR CKD-EPI 2021, eGFR tuyệt đối.</li>
<li>Phác đồ kinh nghiệm theo hội chứng và yếu tố nguy cơ; loại thuốc do dị ứng, CrCl, lọc máu, QTc ≥ 500 ms.</li>
<li>Liều từng thuốc theo mức CrCl hoặc lọc máu; số mg cụ thể cho vancomycin, gentamicin, amikacin, daptomycin, teicoplanin, colistin, polymyxin B.</li>
<li>Tương tác với thuốc tim mạch, lịch theo dõi nồng độ và xét nghiệm, thời gian điều trị.</li></ul></div>
<h3>Ví dụ (tính tay để đối chiếu)</h3>
<p class="small">Nữ 75 tuổi, 50 kg, cao 155 cm, creatinin 150 µmol/L (1,70 mg/dL), viêm phổi bệnh viện, nguy cơ MRSA. IBW = 45,5 + 0,91 × 2,6 = 47,9 kg; 50 kg ≤ 120% IBW nên dùng IBW. CrCl = 65 × 47,9 ÷ (72 × 1,70) × 0,85 ≈ 21,6 mL/phút; eGFR ≈ 31. Kết quả: piperacillin-tazobactam 3,375 g mỗi 6 giờ + vancomycin nạp 1.250 mg, duy trì __VD69__ (cùng cách tính với công cụ vancomycin, {{vanco-1}}), chỉnh theo AUC.</p>
<div class="box warn"><span class="lab">Giới hạn</span>Không dùng cho trẻ em, thai kỳ, PD, CRRT, ECMO, xơ gan nặng, tổn thương thận cấp đang diễn tiến (chỉ cảnh báo). Kết quả là gợi ý ban đầu: đối chiếu kháng sinh đồ, phác đồ bệnh viện và đánh giá lại sau 48–72 giờ.</div>
''')

# =============================== Vancomycin chi tiết ===============================
page('E', 'vanco-1', 'Vancomycin (1): liều khởi đầu theo AUC', '''
<div class="box key"><span class="lab">Bốn bước</span>
<div class="num"><span class="n">1</span><div><b>Xác định mức nặng</b>. Nặng (khuẩn huyết, VNTM, viêm phổi, viêm xương tủy, thần kinh trung ương, sốc): đích AUC₂₄ 400–600 mg·h/L, liều nạp 25 mg/kg (20–35). Không nặng: nạp 20 mg/kg[[RYBAK20]].</div></div>
<div class="num"><span class="n">2</span><div><b>Liều nạp</b> theo cân nặng thực, tối đa 3 g, cho ngay, không chỉnh theo thận.</div></div>
<div class="num"><span class="n">3</span><div><b>Ước tính động học</b> (mô hình Matzke): CL (L/giờ) = (3,66 + 0,689 × CrCl) × 0,06; Vd = 0,72 L/kg (CrCl &gt; 60), 0,89 (10–60), 0,90 (&lt; 10); ke = CL/Vd; t½ = 0,693/ke[[MATZKE84]].</div></div>
<div class="num"><span class="n">4</span><div><b>Liều duy trì</b> = AUC đích × CL × τ/24, làm tròn 250 mg; chọn khoảng cách τ để đáy dự đoán khoảng 10–15 mg/L, tổng liều ngày ≤ 4,5 g.</div></div></div>
<p class="small">Bảng tính sẵn (nhiễm khuẩn nặng, đích AUC 500, truyền ngắt quãng; sinh bằng chính code của công cụ web). Ô ghi “theo nồng độ”: chỉ nạp rồi nhắc liều khi nồng độ &lt; 15–20 mg/L.</p>
__VANCO_BANG__
<div class="box warn"><span class="lab">Không dùng bảng khi</span>Creatinin đang thay đổi, béo phì nặng (BMI ≥ 40), CRRT, ECMO, bỏng: liều nạp rồi đo nồng độ sớm 24 giờ, hội chẩn dược lâm sàng.</div>
''')

page('E', 'vanco-2', 'Vancomycin (2): pha & truyền', '''
<table class="t plain">
<tr><td style="width:30%"><b>Hoàn nguyên</b></td><td>Lọ 500 mg + 10 mL nước cất pha tiêm; lọ 1 g + 20 mL (50 mg/mL). Lắc đến tan hoàn toàn.</td></tr>
<tr><td><b>Dung môi pha loãng</b></td><td>NaCl 0,9% hoặc glucose 5%.</td></tr>
<tr><td><b>Nồng độ tối đa</b></td><td>Đường ngoại vi ≤ 5 mg/mL. Đường trung tâm, bệnh nhân hạn chế dịch (suy tim, lọc máu) đến 10 mg/mL (tăng nguy cơ viêm tĩnh mạch và phản ứng truyền)[[LABEL]].</td></tr>
<tr><td><b>Tốc độ</b></td><td>≤ 10 mg/phút và không dưới 60 phút: 1 g ≈ 100 phút; 1,5 g 150 phút; 2 g 200 phút[[LABEL]]. Bảng dưới làm tròn lên mỗi 15 phút.</td></tr>
<tr><td><b>Ổn định</b></td><td>Theo tờ hướng dẫn chế phẩm tại bệnh viện; thông thường dùng trong 24 giờ sau pha <span class="ck">ĐỐI CHIẾU</span>.</td></tr></table>
__VANCO_PHA__
<div class="box warn"><span class="lab">Phản ứng truyền (trước gọi là “hội chứng người đỏ”)</span>Đỏ bừng mặt cổ thân trên, ngứa, có thể tụt huyết áp, do truyền nhanh gây giải phóng histamin, không phải dị ứng. Xử trí: ngừng truyền, kháng histamin H1, truyền lại chậm hơn (≥ 2 giờ mỗi 1 g); lần sau dùng kháng histamin trước truyền. Phân biệt với phản vệ thật (khó thở, phù thanh quản, mày đay toàn thân).</div>
<div class="box note"><span class="lab">Tương kỵ</span>Không truyền chung đường hoặc chạc chữ Y với beta-lactam (ceftazidime, ceftriaxone, cefepime, piperacillin-tazobactam ở nồng độ cao), furosemide, heparin nồng độ cao: dùng đường riêng hoặc tráng ống trước và sau[[RYBAK20]] <span class="ck">ĐỐI CHIẾU</span> bảng tương kỵ khoa Dược.</div>
''')

page('E', 'vanco-3', 'Vancomycin (3): đo nồng độ & hiệu chỉnh', '''
<div class="box key"><span class="lab">Khi nào lấy mẫu</span><ul>
<li><b>Trạng thái ổn định (nồng độ bình nguyên)</b> đạt sau khoảng 4–5 t½. Thận bình thường: quanh liều thứ 4 (ngày 2). CrCl 20–40: t½ 20–35 giờ, bình nguyên sau 4–6 ngày. Công cụ web tính sẵn liều thứ mấy nên lấy mẫu.</li>
<li>Nhiễm khuẩn nặng: bắt đầu theo dõi trong 24–48 giờ, không chờ bình nguyên[[RYBAK20]].</li>
<li>Đo lại: sau mỗi lần đổi liều (khi đạt bình nguyên mới), creatinin tăng ≥ 0,3 mg/dL hoặc ≥ 50%, mỗi tuần nếu ổn định.</li></ul></div>
<h3>A. Hai mẫu (đỉnh + đáy cùng một khoảng liều): chính xác nhất khi không có phần mềm Bayes</h3>
<p class="small">Đỉnh: 1–2 giờ sau khi truyền xong. Đáy: trong 30 phút trước liều kế tiếp. Ghi chính xác giờ bắt đầu truyền, giờ lấy mẫu.<br>
ke = ln(C1/C2) ÷ (t2 − t1) · Cmax = C1 × e<sup>ke(t1 − tinf)</sup> · Cmin = C2 × e<sup>−ke(τ − t2)</sup><br>
AUC<sub>τ</sub> = tinf × (Cmax + Cmin)/2 + (Cmax − Cmin)/ke · AUC₂₄ = AUC<sub>τ</sub> × 24/τ · CL = liều ngày ÷ AUC₂₄<br>
Liều mới = AUC đích × CL × τ/24[[SAWCHUK76]].</p>
<h3>B. Chỉ có nồng độ đáy</h3>
<p class="small">Dùng Vd quần thể và đáy ở bình nguyên để giải ke, rồi tính AUC như trên. Kém chính xác hơn; đáy 10–15 mg/L thường tương ứng AUC 400–600 khi khoảng liều 12 giờ, nhưng không dùng đáy đơn thuần cho nhiễm khuẩn nặng.</p>
<h3>C. Truyền liên tục</h3>
<p class="small">Nạp 15–20 mg/kg, sau đó truyền liên tục 30–40 mg/kg/ngày (đến 60 mg/kg). Đo <b>nồng độ bình nguyên (Css)</b> sau 24 giờ truyền (đã có liều nạp), lặp lại 2–3 lần/tuần vì Css còn tăng nếu t½ dài; mục tiêu 20–25 mg/L; AUC₂₄ = 24 × Css. Liều ngày mới = liều ngày cũ × Css đích ÷ Css đo[[RYBAK20]]. Hợp với bệnh nhân hồi sức, cần đạt đích nhanh, ít phải canh giờ lấy mẫu.</p>
<h3>D. Lọc máu chu kỳ (nồng độ trước lọc)</h3>
<table class="t">
<tr><th style="width:36%">Trước lọc (mg/L)</th><th>Liều sau buổi lọc này <span class="ck">ĐỐI CHIẾU</span></th></tr>
<tr><td>&lt; 10</td><td>Thêm 500–750 mg, tăng liều duy trì 250–500 mg</td></tr>
<tr><td>10–14,9</td><td>Tăng 250 mg</td></tr>
<tr><td>15–20</td><td>Giữ liều</td></tr>
<tr><td>20,1–25</td><td>Giảm 250 mg</td></tr>
<tr><td>&gt; 25</td><td>Không cho liều, đo lại buổi sau</td></tr></table>
<div class="box warn"><span class="lab">Độc thận</span>Creatinin tăng ≥ 0,5 mg/dL (44 µmol/L) hoặc ≥ 50% ở 2 lần đo liên tiếp: nghĩ độc thận do vancomycin; đo nồng độ, giảm liều hoặc đổi linezolid/daptomycin tùy ổ nhiễm. Công thức máu mỗi tuần nếu dùng &gt; 7 ngày (giảm bạch cầu).</div>
''')

page('D', 'd-lich', 'Lọc máu chu kỳ: lập lịch kháng sinh 7 ngày', '''
<div class="box key"><span class="lab">Quy tắc xếp giờ (công cụ web dùng đúng quy tắc này)</span>
<div class="num"><span class="n">1</span><div><b>Liều đầu hoặc liều nạp</b>: cho ngay khi có chỉ định, bất kể ngày lọc.</div></div>
<div class="num"><span class="n">2</span><div><b>Thuốc 1 lần/ngày</b> (meropenem, cefepime, ertapenem…): giờ cố định = giờ kết thúc lọc; ngày lọc cho ngay sau lọc, ngày không lọc cùng giờ đó.</div></div>
<div class="num"><span class="n">3</span><div><b>Thuốc chỉ cho sau lọc</b> (vancomycin, cefazolin, ceftazidime, aminoglycoside, daptomycin): mỗi buổi lọc một liều. Cefazolin 3 g ở buổi trước khoảng nghỉ 72 giờ.</div></div>
<div class="num"><span class="n">4</span><div><b>Thuốc nhiều lần/ngày</b>: giờ cố định (mỗi 8 giờ: 6–14–22 giờ; mỗi 12 giờ: 8–20 giờ). Liều rơi vào giờ lọc hoặc 2 giờ trước lọc dời ra ngay sau lọc. Pip-tazo, aztreonam: giữ giờ, thêm liều bổ sung sau lọc.</div></div>
<div class="num"><span class="n">5</span><div><b>Đo nồng độ</b> trước buổi lọc: vancomycin trước buổi lọc thứ hai sau liều nạp; aminoglycoside trước mỗi buổi.</div></div></div>
<p class="small">Ví dụ (sinh bằng code của công cụ): lọc thứ 2–4–6, 7–11 giờ; 60 kg; bắt đầu chủ nhật 21 giờ 30; meropenem + vancomycin, nhiễm khuẩn nặng[[HEINTZ09,RYBAK20,LABEL]].</p>
__LICH_VD__
<div class="box warn"><span class="lab">Lưu ý</span>Buổi lọc dời giờ: cho thuốc ngay khi kết thúc buổi lọc thực tế. Màng high-flux, lọc kéo dài, còn nước tiểu tồn dư: đo nồng độ, hội chẩn dược lâm sàng.</div>
''')

# =============================== VNTM: chẩn đoán, theo dõi; thấp tim ===============================
page('C', 'ie-chan-doan', 'Viêm nội tâm mạc: chẩn đoán (Duke-ISCVID 2023)', '''
<div class="box key"><span class="lab">Nghĩ đến VNTM khi sốt kèm</span>Âm thổi mới; van nhân tạo, TAVI, sửa van, máy tạo nhịp/ICD; tiền sử VNTM; tắc mạch không giải thích được; cấy máu mọc S. aureus, liên cầu, E. faecalis; sốt sau thủ thuật tim mạch can thiệp kéo dài.</div>
<table class="t">
<tr><th style="width:24%">Tiêu chuẩn chính</th><th>Nội dung[[DUKE23]]</th></tr>
<tr><td>Vi sinh</td><td>Vi khuẩn điển hình (S. aureus, S. lugdunensis, E. faecalis, liên cầu trừ phế cầu và S. pyogenes, HACEK, Granulicatella, Abiotrophia, Gemella) ở ≥ 2 bộ cấy máu riêng; vi khuẩn không điển hình ở ≥ 3 bộ. Có van nhân tạo: tụ cầu coagulase âm, Corynebacterium, C. acnes, Candida cũng tính là điển hình. PCR, giải trình tự trên máu hoặc mô; Coxiella IgG pha I ≥ 1:800.</td></tr>
<tr><td>Hình ảnh</td><td>Siêu âm tim hoặc CT tim: sùi, thủng lá van, phình lá van, áp xe, giả phình, rò; hở van mới; bong van nhân tạo mới. PET-CT FDG: tăng hấp thu bất thường ở van nhân tạo (&gt; 3 tháng sau đặt), ống ghép, dây điện cực.</td></tr>
<tr><td>Phẫu thuật</td><td>Bằng chứng VNTM khi quan sát trực tiếp trong mổ.</td></tr>
<tr><th>Tiêu chuẩn phụ</th><th></th></tr>
<tr><td>Yếu tố thuận lợi</td><td>Tiền sử VNTM, van nhân tạo hoặc TAVI, sửa van, bệnh tim bẩm sinh, hở/hẹp van hơn mức nhẹ, thiết bị điện tử trong buồng tim, bệnh cơ tim phì đại, tiêm chích ma túy.</td></tr>
<tr><td>Sốt</td><td>&gt; 38,0 °C.</td></tr>
<tr><td>Mạch máu</td><td>Tắc mạch, nhồi máu phổi nhiễm khuẩn, áp xe não/lách, phình mạch nhiễm khuẩn, xuất huyết nội sọ, xuất huyết kết mạc, tổn thương Janeway, ban xuất huyết mủ.</td></tr>
<tr><td>Miễn dịch</td><td>Yếu tố dạng thấp dương, nốt Osler, vết Roth, viêm cầu thận phức hợp miễn dịch.</td></tr>
<tr><td>Vi sinh, hình ảnh, khám</td><td>Cấy dương không đạt tiêu chuẩn chính; PET-CT bất thường &lt; 3 tháng sau đặt van; âm thổi hở van mới khi chưa có siêu âm.</td></tr></table>
<div class="box note"><span class="lab">Kết luận</span><b>Chắc chắn</b>: 2 chính, hoặc 1 chính + 3 phụ, hoặc 5 phụ (hoặc tiêu chuẩn giải phẫu bệnh). <b>Có thể</b>: 1 chính + 1 phụ, hoặc 3 phụ. <b>Loại trừ</b>: có chẩn đoán khác, hết triệu chứng với kháng sinh ≤ 4 ngày, không thấy tổn thương khi mổ hoặc tử thiết. Đối chiếu bản gốc khi biện luận ca khó.</div>
''')

page('C', 'ie-theo-doi', 'Viêm nội tâm mạc: cấp, bán cấp, hình ảnh, biến chứng', '''
<table class="t">
<tr><th style="width:20%"></th><th>Cấp</th><th>Bán cấp</th></tr>
<tr><td>Diễn tiến</td><td>Vài ngày; sốt cao, nhiễm độc, sốc</td><td>Vài tuần đến vài tháng; sốt nhẹ, mệt, sụt cân, thiếu máu, lách to</td></tr>
<tr><td>Vi khuẩn hay gặp</td><td>S. aureus, liên cầu tan huyết β, phế cầu</td><td>Liên cầu nhóm viridans, S. gallolyticus, E. faecalis, HACEK</td></tr>
<tr><td>Van</td><td>Phá hủy van nhanh, áp xe, ổ di bệnh</td><td>Thường trên van đã tổn thương; hiện tượng miễn dịch (Osler, Roth, viêm cầu thận)</td></tr>
<tr><td>Kháng sinh</td><td>Ngay sau cấy máu (trong 1 giờ nếu sốc)</td><td>Có thể chờ đủ 3 bộ cấy nếu ổn định</td></tr></table>
<p class="small">ESC 2023 xếp theo van tự nhiên/van nhân tạo/thiết bị và theo vi khuẩn; “cấp/bán cấp” chỉ giúp nghĩ đến vi khuẩn và mức khẩn[[ESCIE23]].</p>
<div class="box key"><span class="lab">Cấy máu và hình ảnh</span><ul>
<li><b>Cấy máu</b>: 3 bộ (hiếu khí + kỵ khí) trước kháng sinh; cấy lại mỗi 24–48 giờ đến khi âm. Thời gian điều trị tính từ <b>ngày cấy máu âm đầu tiên</b> nếu ban đầu dương.</li>
<li><b>Siêu âm qua thành ngực</b> đầu tiên. <b>Qua thực quản</b> khi: siêu âm thành ngực âm mà vẫn nghi, van nhân tạo hoặc thiết bị, khuẩn huyết S. aureus, hoặc tìm biến chứng. Âm tính mà vẫn nghi: làm lại sau 5–7 ngày.</li>
<li><b>CT tim</b>: áp xe, giả phình quanh van. <b>PET-CT FDG</b>: nghi VNTM van nhân tạo, thiết bị khi siêu âm chưa kết luận. CT/MRI não khi có dấu thần kinh.</li></ul></div>
<div class="box warn"><span class="lab">Biến chứng cần tìm mỗi ngày</span><ul>
<li><b>Áp xe vòng van</b> (nhất là van động mạch chủ, van nhân tạo): PR dài ra, block nhĩ thất mới, block nhánh mới. ECG mỗi ngày trong tuần đầu; có rối loạn dẫn truyền mới: siêu âm qua thực quản ngay.</li>
<li><b>Sùi</b> ≥ 10 mm còn sau ≥ 1 lần tắc mạch, hoặc kèm chỉ định mổ khác: mổ trong 3–5 ngày <span class="cls">ESC I</span>; ≥ 10 mm đơn thuần, nguy cơ mổ thấp: có thể cân nhắc <span class="cls">ESC IIb</span> ({{ie-tu-nhien}}).</li>
<li><b>Suy tim</b> do hở van cấp: phẫu thuật cấp cứu (&lt; 24 giờ) nếu phù phổi, sốc tim.</li>
<li><b>Nhiễm khuẩn không kiểm soát</b>: sốt, cấy máu dương sau 7 ngày kháng sinh phù hợp, áp xe lan rộng.</li>
<li><b>Tắc mạch não</b>: nhiều nhất trong 2 tuần đầu; không dùng tiêu sợi huyết.</li></ul></div>
''')

page('C', 'thap-tim', 'Thấp tim: chẩn đoán, điều trị, dự phòng thứ phát', '''
<table class="t">
<tr><th style="width:26%">Jones 2015</th><th>Vùng nguy cơ trung bình, cao (áp dụng cho Việt Nam)[[JONES15]]</th></tr>
<tr><td>Tiêu chuẩn chính</td><td>Viêm tim (lâm sàng hoặc chỉ trên siêu âm Doppler); viêm khớp (đơn hoặc đa khớp) hoặc đa đau khớp; múa giật; hồng ban vòng; nốt dưới da.</td></tr>
<tr><td>Tiêu chuẩn phụ</td><td>Đau một khớp; sốt ≥ 38 °C; tốc độ lắng ≥ 30 mm/giờ hoặc CRP ≥ 3,0 mg/dL; PR kéo dài theo tuổi (nếu không có viêm tim).</td></tr>
<tr><td>Bằng chứng nhiễm liên cầu nhóm A</td><td>Bắt buộc: ASLO tăng hoặc tăng dần, cấy họng hoặc test nhanh dương tính.</td></tr>
<tr><td>Kết luận</td><td>Lần đầu: 2 chính, hoặc 1 chính + 2 phụ. Tái phát: 2 chính, 1 chính + 2 phụ, hoặc 3 phụ.</td></tr></table>
<div class="box key"><span class="lab">Điều trị đợt cấp</span><ul>
<li><b>Diệt liên cầu</b>: benzathine penicillin G 1,2 triệu đơn vị tiêm bắp một liều (&lt; 27 kg: 600.000 đơn vị); hoặc penicillin V hay amoxicillin uống 10 ngày. Dị ứng penicillin: cephalexin (nếu không phản vệ), azithromycin 5 ngày, clindamycin 10 ngày[[AHARF09]].</li>
<li><b>Viêm khớp</b>: aspirin hoặc naproxen đến khi hết triệu chứng. <b>Viêm tim nặng</b> (suy tim): điều trị suy tim, cân nhắc corticoid. <b>Múa giật</b>: điều trị triệu chứng.</li></ul></div>
<table class="t">
<tr><th style="width:44%">Dự phòng thứ phát: bao lâu</th><th>Thời gian (chọn mốc dài hơn)[[AHARF09]]</th></tr>
<tr><td>Thấp tim không viêm tim</td><td>5 năm sau đợt cuối hoặc đến 21 tuổi</td></tr>
<tr><td>Viêm tim, không còn bệnh van</td><td>10 năm hoặc đến 21 tuổi</td></tr>
<tr><td>Viêm tim, còn bệnh van (kể cả sau thay van)</td><td>10 năm hoặc đến 40 tuổi; có khi suốt đời</td></tr></table>
<div class="box note"><span class="lab">Thuốc dự phòng</span>Benzathine penicillin G 1,2 triệu đơn vị tiêm bắp <b>mỗi 4 tuần</b> (mỗi 3 tuần nếu tái phát dù tiêm đúng hẹn). Thay thế: penicillin V 250 mg uống 2 lần/ngày; dị ứng: macrolide. Phòng VNTM khi làm răng là việc riêng ({{ie-du-phong}}), không thay cho dự phòng thấp.</div>
''')

# =============================== Kháng nấm, kháng virus ===============================
page('B', 'nam-1', 'Kháng nấm: nấm Candida máu & VNTM do nấm', '''
<div class="box key"><span class="lab">Nghĩ đến Candida xâm lấn khi</span>Sốt hoặc sốc không đáp ứng kháng sinh phổ rộng &gt; 72 giờ, có catheter trung tâm, nuôi ăn tĩnh mạch, sau mổ bụng, lọc máu, ECMO, dùng kháng sinh phổ rộng kéo dài, Candida ở nhiều vị trí.</div>
<table class="t">
<tr><th style="width:24%">Tình huống</th><th>Phác đồ[[IDSACAND16]]</th></tr>
<tr><td>Candida máu, khởi đầu</td><td><b>Echinocandin</b>: caspofungin nạp 70 mg rồi 50 mg/ngày; hoặc micafungin 100 mg/ngày; hoặc anidulafungin nạp 200 mg rồi 100 mg/ngày. Fluconazole nạp 800 mg rồi 400 mg/ngày chỉ khi không nặng và ít khả năng kháng.</td></tr>
<tr><td>Xuống thang</td><td>Sau 5–7 ngày: lâm sàng ổn, cấy máu lại âm, chủng nhạy → fluconazole 400 mg/ngày (C. glabrata nhạy liều cao: 800 mg/ngày).</td></tr>
<tr><td>Thời gian</td><td><b>14 ngày</b> từ ngày cấy máu âm đầu tiên, khi hết triệu chứng và không có ổ di bệnh.</td></tr>
<tr><td>VNTM do Candida</td><td>Amphotericin B liposome 3–5 mg/kg/ngày ± flucytosine, hoặc echinocandin liều cao (caspofungin hoặc micafungin 150 mg/ngày). <b>Thay van</b>; sau đó fluconazole 400–800 mg/ngày ≥ 6 tuần sau mổ. Van nhân tạo không mổ được: fluconazole kéo dài suốt đời.</td></tr>
<tr><td>Nhiễm nấm thiết bị (máy tạo nhịp, ICD)</td><td>Rút toàn bộ hệ thống. Ổ máy: 4 tuần sau rút; dây điện cực: ≥ 6 tuần sau rút.</td></tr></table>
<div class="box warn"><span class="lab">Việc bắt buộc với Candida máu</span><ul>
<li><b>Rút catheter</b> tĩnh mạch trung tâm sớm (nếu là nguồn nghi ngờ).</li>
<li>Cấy máu lại mỗi ngày hoặc cách ngày đến khi âm.</li>
<li><b>Khám đáy mắt</b> trong tuần đầu (viêm nội nhãn).</li>
<li>Siêu âm tim (qua thực quản nếu cấy máu dương kéo dài hoặc có van nhân tạo, thiết bị).</li>
<li>Định danh loài và kháng nấm đồ (C. auris, C. glabrata, C. krusei kháng fluconazole).</li></ul></div>
''')

page('B', 'nam-2', 'Kháng nấm: liều theo thận & tương tác thuốc tim mạch', '''
<table class="t">
<tr><th style="width:24%">Thuốc</th><th>Bệnh thận mạn, lọc máu</th><th style="width:34%">Lưu ý</th></tr>
<tr><td>Fluconazole</td><td>CrCl ≤ 50: nạp đủ, sau đó 50% liều. Lọc máu: 100% liều sau mỗi buổi lọc.</td><td>Bị lọc mạnh; kéo dài QT.</td></tr>
<tr><td>Echinocandin</td><td>Không chỉnh theo thận, không bị lọc.</td><td>Lựa chọn an toàn nhất ở bệnh thận, lọc máu, đang dùng nhiều thuốc tim mạch.</td></tr>
<tr><td>Amphotericin B liposome</td><td>Không chỉnh, nhưng độc thận.</td><td>Bù NaCl, K⁺, Mg²⁺; tránh dạng thường (deoxycholate).</td></tr>
<tr><td>Voriconazole TM</td><td>CrCl &lt; 50: chất mang cyclodextrin tích lũy → dùng đường uống nếu được.</td><td>Đo nồng độ đáy; nhiều tương tác.</td></tr></table>
<table class="t tt">
<tr><th style="width:26%">Thuốc tim mạch</th><th>Với nhóm azole (fluconazole, voriconazole, itraconazole, posaconazole)[[LABEL]]</th></tr>
<tr><td>Warfarin</td><td>Fluconazole ức chế CYP2C9: INR tăng rõ, thường phải giảm liều; kiểm INR sau 3–5 ngày.</td></tr>
<tr><td>Clopidogrel</td><td>Fluconazole, voriconazole ức chế CYP2C19: giảm hoạt hóa. Vừa đặt stent: ưu tiên echinocandin.</td></tr>
<tr><td>Ticagrelor</td><td>Voriconazole, itraconazole, posaconazole: chống chỉ định. Fluconazole: tăng nồng độ, theo dõi chảy máu.</td></tr>
<tr><td>DOAC</td><td>Itraconazole, voriconazole, posaconazole: tránh với rivaroxaban, apixaban, dabigatran. Fluconazole: thận trọng.</td></tr>
<tr><td>Statin</td><td>Simvastatin, atorvastatin tăng mạnh (tiêu cơ vân): tạm ngừng hoặc đổi rosuvastatin, pravastatin.</td></tr>
<tr><td>Amiodarone, thuốc kéo dài QT</td><td>Cộng dồn kéo dài QT: ECG, K⁺, Mg²⁺; cân nhắc echinocandin.</td></tr>
<tr><td>Digoxin, chẹn kênh canxi</td><td>Itraconazole tăng digoxin; azole tăng nồng độ amlodipine, nifedipine (phù, tụt huyết áp).</td></tr></table>
<p class="small">Công cụ web tự hiện tương tác khi chọn fluconazole và thuốc tim mạch bệnh nhân đang dùng.</p>
''')

page('B', 'virus-1', 'Kháng virus: cúm, herpes & zona', '''
<div class="box key"><span class="lab">Cúm[[IDSAFLU18]]</span><ul>
<li><b>Ai cần thuốc</b>: mọi bệnh nhân nằm viện (bất kể số ngày khởi phát), người có bệnh tim mạch, ≥ 65 tuổi, bệnh thận mạn, suy giảm miễn dịch. Bắt đầu càng sớm càng tốt, không chờ xét nghiệm khi nghi ngờ cao.</li>
<li><b>Oseltamivir</b> 75 mg uống mỗi 12 giờ × 5 ngày. CrCl 31–60: 30 mg mỗi 12 giờ; 11–30: 30 mg mỗi 24 giờ; lọc máu chu kỳ: 30 mg sau mỗi buổi lọc[[LABEL]].</li>
<li><b>Cúm nguy kịch</b> (thở máy, vận mạch): REMAP-CAP 12/2026 (442 người) không thấy lợi ích; tử vong 90 ngày 20% (5 ngày) và 19% (10 ngày) so với 14% khi không dùng, xác suất gây hại 98%[[REMAPFLU26]]. IDSA 2018 vẫn khuyên dùng cho người nằm viện: hội chẩn khi quyết định.</li>
<li>Viêm phổi nặng sau cúm: nghĩ đến bội nhiễm S. aureus (kể cả MRSA), phế cầu, liên cầu nhóm A.</li>
<li>Cúm làm tăng nguy cơ nhồi máu cơ tim trong tuần đầu; tiêm vắc-xin cúm hằng năm cho bệnh nhân tim mạch.</li></ul></div>
<table class="t">
<tr><th style="width:24%">Bệnh</th><th>Phác đồ (người lớn, thận bình thường)[[LABEL]]</th></tr>
<tr><td>Zona khu trú</td><td>Valaciclovir 1 g uống mỗi 8 giờ × 7 ngày, bắt đầu trong 72 giờ đầu phát ban. CrCl 30–49: 1 g mỗi 12 giờ; 10–29: 1 g mỗi 24 giờ; &lt; 10 hoặc lọc máu: 500 mg mỗi 24 giờ (sau lọc).</td></tr>
<tr><td>Zona lan tỏa, zona mắt nặng, suy giảm miễn dịch</td><td>Aciclovir TM 10 mg/kg mỗi 8 giờ (cân nặng lý tưởng nếu béo phì).</td></tr>
<tr><td>Viêm não do HSV</td><td>Aciclovir TM 10 mg/kg mỗi 8 giờ × 14–21 ngày.</td></tr>
<tr><td>Aciclovir TM theo CrCl</td><td>25–50: mỗi 12 giờ; 10–24: mỗi 24 giờ; &lt; 10: 50% liều mỗi 24 giờ; lọc máu: cho sau lọc.</td></tr></table>
<div class="box warn"><span class="lab">Aciclovir, valaciclovir ở bệnh thận</span>Độc thần kinh (lú lẫn, ảo giác, run, giật cơ) và tổn thương thận do tinh thể: bù đủ nước, truyền ≥ 1 giờ, creatinin mỗi 1–2 ngày. Sau thuốc cản quang: tăng nguy cơ tổn thương thận cấp.</div>
''')

page('B', 'virus-2', 'Kháng virus: COVID-19 & thuốc tim mạch', '''
<table class="t">
<tr><th style="width:26%">Thuốc</th><th>Liều, chỉnh theo thận</th></tr>
<tr><td>Nirmatrelvir/ritonavir</td><td>300/100 mg uống mỗi 12 giờ × 5 ngày, trong 5 ngày đầu. eGFR 30–59: 150/100 mg mỗi 12 giờ. eGFR &lt; 30, kể cả lọc máu: ngày 1 300/100 mg một lần, ngày 2–5 150/100 mg một lần/ngày; ngày lọc uống sau lọc[[LABEL]].</td></tr>
<tr><td>Remdesivir</td><td>200 mg TM ngày 1, sau đó 100 mg/ngày (3 ngày ngoại trú nguy cơ cao; 5 ngày nằm viện). Nhãn hiện hành không chỉnh theo thận. Theo dõi nhịp chậm xoang, men gan.</td></tr>
<tr><td>Molnupiravir</td><td>800 mg uống mỗi 12 giờ × 5 ngày; không chỉnh theo thận, gần như không tương tác.</td></tr></table>
<table class="t tt">
<tr><th style="width:28%">Thuốc tim mạch</th><th>Với nirmatrelvir/ritonavir (ức chế mạnh CYP3A4, P-gp)</th></tr>
<tr><td>Ticagrelor</td><td>Không dùng cùng (tăng nồng độ, chảy máu).</td></tr>
<tr><td>Clopidogrel</td><td>Giảm hoạt hóa: tránh ở bệnh nhân vừa đặt stent.</td></tr>
<tr><td>Rivaroxaban, apixaban, dabigatran</td><td>Tăng nồng độ: tránh, hoặc tạm chuyển heparin trọng lượng phân tử thấp.</td></tr>
<tr><td>Statin</td><td>Simvastatin, lovastatin: ngừng từ 12 giờ trước đến 5 ngày sau. Atorvastatin, rosuvastatin: tạm ngừng hoặc giảm liều.</td></tr>
<tr><td>Thuốc chống loạn nhịp</td><td>Chống chỉ định amiodarone, dronedarone, flecainide, propafenone, quinidine, ranolazine.</td></tr>
<tr><td>Eplerenone</td><td>Chống chỉ định (tăng kali).</td></tr>
<tr><td>Warfarin, digoxin, chẹn kênh canxi</td><td>INR dao động; tăng digoxin; tăng amlodipine, nifedipine: theo dõi, giảm liều.</td></tr></table>
<div class="box key"><span class="lab">Bệnh nhân sau can thiệp mạch vành đang dùng ticagrelor hoặc clopidogrel</span>Ưu tiên <b>remdesivir</b> hoặc <b>molnupiravir</b> thay vì nirmatrelvir/ritonavir. Tra thêm công cụ tương tác COVID-19 của Đại học Liverpool trước khi kê.</div>
''')

# =============================== Tim mạch can thiệp: S. aureus, sốt sau thủ thuật, tương kỵ, ECMO ===============================
page('C', 'sab', 'Khuẩn huyết S. aureus: bộ việc bắt buộc', '''
<div class="box warn"><span class="lab">Một bộ cấy máu mọc S. aureus là nhiễm khuẩn thật</span>Không coi là nhiễm bẩn. Tử vong 20–30%; VNTM gặp ở 14–28% khi làm siêu âm qua thực quản[[HOLLAND14]].</div>
<div class="ckl"><ul>
<li><b>Hội chẩn truyền nhiễm</b> (hoặc dược lâm sàng) trong 24–48 giờ.</li>
<li><b>Cấy máu lại</b> ít nhất 2 bộ ở giờ thứ 48, sau đó 1–2 bộ mỗi 24–48 giờ đến khi âm[[SAB26]]. Ngày âm đầu tiên là ngày 1 của liệu trình.</li>
<li><b>Siêu âm tim cho mọi bệnh nhân</b>. Qua thực quản khi có: thiết bị trong tim (máy tạo nhịp, ICD, van nhân tạo, TAVI), bệnh van, tiền sử VNTM, lọc máu, cấy máu còn dương từ giờ thứ 48, mắc ở cộng đồng, tiêm chích, tắc mạch, nhiều ổ, dấu hiệu VNTM. Thiếu hết các yếu tố này: siêu âm qua thành ngực có thể đủ[[HOLLAND14,ESCIE23,SAB26]].</li>
<li><b>Kiểm soát ổ</b>: rút catheter tĩnh mạch trung tâm, catheter lọc máu tạm, đường truyền ngoại vi viêm; dẫn lưu áp xe; khám vị trí chọc mạch, túi máy.</li>
<li><b>Có máy tạo nhịp, ICD</b>: siêu âm qua thực quản bắt buộc; nhiễm thiết bị hoặc khuẩn huyết > 4 ngày: rút toàn bộ hệ thống ({{cied-day}})[[EHRA20,HRS26]].</li>
<li><b>Thuốc đúng</b>: MSSA → cefazolin hoặc oxacillin (tốt hơn vancomycin); MRSA → vancomycin theo AUC ({{vanco-1}}) hoặc daptomycin. Không thêm gentamicin, không thêm rifampicin thường quy (trừ van nhân tạo).</li>
<li><b>Tìm ổ di bệnh</b>: đau lưng (viêm đĩa đệm, áp xe ngoài màng cứng), khớp, phổi, lách, thận; khám đáy mắt khi nghi.</li></ul></div>
<table class="t">
<tr><th style="width:36%">Thời gian điều trị</th><th>Điều kiện[[IDSAMRSA11]]</th></tr>
<tr><td><b>≥ 14 ngày</b> TM (không biến chứng)</td><td>Nguy cơ thấp, đủ cả 5: loại trừ VNTM; không có thiết bị, mảnh ghép; cấy máu lại âm trong 2–4 ngày; hết sốt trong 72 giờ; không ổ di bệnh. Đã rút catheter nguồn.</td></tr>
<tr><td><b>4–6 tuần</b> (có biến chứng)</td><td>Thiếu một trong các điều kiện trên (trừ nhóm ở dòng dưới); VNTM, viêm xương tủy, mảnh ghép mạch máu: theo trang hội chứng tương ứng.</td></tr>
<tr><td><b>14 ngày</b>: nguy cơ cao, tìm kỹ không thấy ổ sâu, ổ di bệnh[[SAB26]]</td><td>Chỉ khi đủ cả 3: siêu âm <b>qua thực quản</b> âm; cấy máu đã âm trong 48 giờ; không có thiết bị trong tim, mảnh ghép. Thiếu một: <b>4–6 tuần</b>.</td></tr></table>
<div class="box note"><span class="lab">Bệnh nhân lọc máu</span>Cefazolin 2 g sau mỗi buổi lọc (3 g trước khoảng nghỉ 72 giờ) cho MSSA, xếp lịch bằng công cụ {{d-lich}}. Catheter lọc máu có đường hầm: thường phải rút hoặc thay.</div>
''')

page('C', 'sot-sau-tt', 'Sốt sau thủ thuật tim mạch can thiệp', '''
<div class="flow">
<div class="fb fill"><span class="time">1</span><b>Đo lại nhiệt độ đúng cách</b>: nhiệt độ trung tâm (bàng quang, thực quản) hoặc miệng, hậu môn; không dựa vào nhiệt kế nách, trán[[SCCMFEVER23]]. Sốt: ≥ 38,3 °C.</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">2</span><b>Có dấu hiệu nặng không?</b> Tụt huyết áp, lactat tăng, rối loạn tri giác, rét run: cấy máu 2 bộ rồi kháng sinh kinh nghiệm trong 1 giờ ({{nkh}}).</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">3</span><b>Khám từ đầu đến chân, theo mốc thời gian</b> (bảng dưới): vị trí chọc mạch, túi máy, catheter, ống thông tiểu, phổi, bụng, da, bắp chân.</div><div class="arr">▼</div>
<div class="fb soft"><span class="time">4</span><b>Xét nghiệm có mục tiêu</b>: công thức máu, CRP, procalcitonin, cấy máu 2 bộ khi ≥ 38,3 °C hoặc rét run; tổng phân tích nước tiểu, X-quang ngực, siêu âm vị trí chọc, siêu âm tim theo nghi ngờ.</div><div class="arr">▼</div>
<div class="fb fill"><span class="time">5</span><b>Ổn định, chưa thấy ổ nhiễm</b>: theo dõi, chưa dùng kháng sinh trong 24–48 giờ đầu; đánh giá lại khi có kết quả cấy.</div></div>
<table class="t">
<tr><th style="width:18%">Thời điểm</th><th style="width:38%">Không do nhiễm khuẩn</th><th>Do nhiễm khuẩn</th></tr>
<tr><td>&lt; 48 giờ</td><td>Phản ứng viêm sau thủ thuật (TAVI, cấy máy, thủ thuật dài), phản ứng thuốc cản quang, truyền máu, xẹp phổi, sốt do thuốc</td><td>Hít sặc sau ngừng tim, đặt nội khí quản; nhiễm khuẩn đường truyền đặt cấp cứu</td></tr>
<tr><td>3–7 ngày</td><td>Huyết khối tĩnh mạch sâu, tụ máu, giả phình vị trí chọc; viêm màng ngoài tim; HIT (tiểu cầu giảm &gt; 50% ngày 5–10)</td><td>Nhiễm khuẩn catheter, tiết niệu (ống thông), viêm phổi bệnh viện, nhiễm khuẩn vị trí chọc, C. difficile</td></tr>
<tr><td>&gt; 1 tuần</td><td>Tắc mạch cholesterol (mạng xanh tím, tăng bạch cầu ái toan, suy thận), hội chứng sau mở màng ngoài tim, sốt do thuốc (beta-lactam, heparin)</td><td>Nhiễm khuẩn túi máy, dây điện cực, VNTM van nhân tạo sớm, mảnh ghép, stent nhiễm khuẩn ({{cied-tui}}, {{ie-nhan-tao}})</td></tr></table>
<div class="box warn"><span class="lab">Không bỏ sót</span>S. aureus trong máu sau thủ thuật: luôn coi là thật ({{sab}}). Sốt sau cấy máy kèm đau, nóng túi máy: không chọc hút túi máy.</div>
''')

page('E', 'tuong-ky', 'Tương kỵ khi truyền chung đường với thuốc tim mạch', '''
<div class="box warn"><span class="lab">Nguyên tắc <span class="ck">ĐỐI CHIẾU</span></span>Tương hợp phụ thuộc nồng độ, dung môi, biệt dược. Mặc định: <b>kháng sinh chạy đường riêng</b> (lumen riêng của catheter nhiều nòng). Chỉ chạy chung chạc ba (Y-site) khi đã tra Stabilis hoặc hỏi dược lâm sàng[[STABILIS,LABEL]].</div>
<table class="t tt">
<tr><th style="width:24%">Thuốc tim mạch</th><th>Đã ghi nhận tương kỵ với (không chạy chung)</th></tr>
<tr><td>Amiodarone</td><td>Heparin, cefazolin, ceftazidime, piperacillin-tazobactam, ampicillin-sulbactam, furosemide, natri bicarbonat. Chỉ pha amiodarone trong G5%.</td></tr>
<tr><td>Heparin</td><td>Gentamicin, amikacin, vancomycin (nồng độ cao), ciprofloxacin, amiodarone, dobutamine.</td></tr>
<tr><td>Dobutamine</td><td>Dung dịch kiềm (natri bicarbonat, aciclovir), furosemide, heparin.</td></tr>
<tr><td>Noradrenaline</td><td>Dung dịch kiềm (natri bicarbonat, aciclovir). Ít tương kỵ với kháng sinh thường dùng nhưng không chạy chung với thuốc tiêm nhanh (bolus đẩy noradrenaline vào người).</td></tr>
<tr><td>Furosemide</td><td>Ciprofloxacin, amiodarone, dobutamine, midazolam.</td></tr></table>
<table class="t tt">
<tr><th style="width:24%">Kháng sinh</th><th>Lưu ý riêng</th></tr>
<tr><td>Ceftriaxone</td><td>Không chung dây với dịch có canxi (Ringer lactat, calci gluconat).</td></tr>
<tr><td>Vancomycin</td><td>Tương kỵ piperacillin-tazobactam, nhiều beta-lactam ở nồng độ cao: chạy đường riêng hoặc tráng dây.</td></tr>
<tr><td>Aminoglycoside</td><td>Không trộn chung với beta-lactam (bất hoạt lẫn nhau), heparin.</td></tr>
<tr><td>Aciclovir, TMP-SMX</td><td>pH kiềm hoặc dễ tủa: luôn đường riêng.</td></tr>
<tr><td>Amphotericin B</td><td>Chỉ G5%, không chung dây với bất kỳ thuốc nào.</td></tr></table>
<p class="small">Khi buộc phải dùng chung: tráng dây 10–20 mL NaCl 0,9% (hoặc G5% với amiodarone, amphotericin) trước và sau kháng sinh. Không ngừng thuốc vận mạch để truyền kháng sinh.</p>
''')

page('C', 'ecmo', 'Kháng sinh khi bệnh nhân chạy ECMO, IABP, Impella', '''
<div class="box key"><span class="lab">ECMO làm thay đổi dược động học[[SHEKAR12]]</span><ul>
<li><b>Thể tích phân bố tăng</b> (dịch mồi, pha loãng máu): thuốc tan trong nước (beta-lactam, vancomycin, aminoglycoside) dễ thiếu liều → <b>luôn cho liều nạp đầy đủ</b>, dùng mức liều cao, ưu tiên truyền kéo dài beta-lactam.</li>
<li><b>Thuốc bị giữ trong màng, dây</b>: thuốc tan trong mỡ, gắn protein cao (voriconazole, posaconazole, caspofungin, micafungin): nồng độ thấp khó đoán → đo nồng độ nếu có.</li>
<li><b>Thận</b>: thường kèm lọc máu liên tục trên vòng ECMO → chỉnh theo CRRT ({{d-pd-crrt}}), không theo creatinin.</li>
<li><b>Đo nồng độ</b>: vancomycin (AUC, công cụ {{vanco-1}}), aminoglycoside; đo sớm sau 24 giờ.</li></ul></div>
<table class="t">
<tr><th style="width:26%">Vấn đề</th><th>Thực hành</th></tr>
<tr><td>Dự phòng</td><td>Chưa có khuyến cáo thống nhất. Nhiều trung tâm dùng một liều cefazolin trước đặt IABP, Impella, ECMO (như {{du-phong}}) <span class="ck">ĐỐI CHIẾU</span>. Không dùng kháng sinh dự phòng kéo dài suốt thời gian chạy máy.</td></tr>
<tr><td>Phát hiện nhiễm khuẩn</td><td>Bộ trao đổi nhiệt của ECMO che sốt: dựa vào bạch cầu, procalcitonin, lactat, nhu cầu vận mạch tăng, chân ống thông đỏ, chảy dịch. Cấy máu từ ngoại vi khi nghi ngờ.</td></tr>
<tr><td>Chăm sóc chân ống thông</td><td>Kiểm tra mỗi ngày; băng chlorhexidine; cố định chắc để giảm di động.</td></tr>
<tr><td>Khuẩn huyết khi đang có máy</td><td>Điều trị như nhiễm khuẩn liên quan thiết bị nội mạch: cấy máu lại đến khi âm, siêu âm tim qua thực quản; khuẩn huyết dai dẳng (S. aureus, Candida, trực khuẩn mủ xanh): cân nhắc thay hoặc rút thiết bị, thời gian tối thiểu 14 ngày từ ngày cấy âm.</td></tr>
<tr><td>IABP, Impella qua động mạch đùi</td><td>Rút sớm nhất có thể; kiểm tra vị trí chọc mỗi ngày; nhiễm khuẩn vị trí chọc: {{cho-choc}}.</td></tr></table>
<div class="box warn"><span class="lab">Hội chẩn</span>Liều kháng sinh khi ECMO còn ít dữ liệu ở người lớn: hội chẩn dược lâm sàng, ưu tiên thuốc đo được nồng độ.</div>
''')

# =============================== Bàn chân đái tháo đường ===============================
page('B', 'dfi-phan-loai', 'Bàn chân đái tháo đường: phân loại nhiễm khuẩn, viêm xương', '''
<table class="t">
<tr><th style="width:24%">IWGDF/IDSA</th><th>Tiêu chuẩn[[IWGDF23]]</th></tr>
<tr><td><b>1</b> Không nhiễm khuẩn</td><td>Không dấu hiệu tại chỗ hay toàn thân. Không dùng kháng sinh.</td></tr>
<tr><td><b>2</b> Nhẹ</td><td>≥ 2 dấu hiệu: sưng hoặc cứng, quầng đỏ &gt; 0,5 cm, đau, nóng, chảy mủ. Chỉ da, mô dưới da; quầng đỏ ≤ 2 cm.</td></tr>
<tr><td><b>3</b> Trung bình</td><td>Quầng đỏ &gt; 2 cm hoặc tổn thương sâu hơn da (áp xe, viêm xương, viêm khớp nhiễm khuẩn, viêm cân); không có SIRS.</td></tr>
<tr><td><b>4</b> Nặng</td><td>Kèm ≥ 2 tiêu chuẩn SIRS: nhiệt độ &gt; 38 °C hoặc &lt; 36 °C; mạch &gt; 90; nhịp thở &gt; 20 hoặc PaCO₂ &lt; 32 mmHg; bạch cầu &gt; 12 G/L, &lt; 4 G/L hoặc &gt; 10% non.</td></tr>
<tr><td>Thêm “(O)”</td><td>Có viêm xương tủy: 3(O) hoặc 4(O).</td></tr></table>
<div class="box key"><span class="lab">Viêm xương tủy</span><ul>
<li><b>Thăm dò chạm xương</b> (que đầu tù chạm xương qua vết loét) + X-quang bàn chân: dùng đầu tiên. Thêm tốc độ lắng (&gt; 70 mm/giờ gợi ý), CRP.</li>
<li><b>MRI</b> khi chẩn đoán chưa rõ; X-quang lặp lại sau 2–4 tuần giúp thấy tổn thương tiến triển.</li>
<li><b>Sinh thiết xương</b> (qua da hoặc khi mổ) để cấy và giải phẫu bệnh khi chẩn đoán chưa chắc hoặc cần chọn kháng sinh.</li></ul></div>
<div class="box key"><span class="lab">Bệnh phẩm vi sinh</span>Chỉ cấy vết thương có nhiễm khuẩn. Lấy mô bằng nạo đáy loét hoặc sinh thiết sau khi làm sạch, cắt lọc; không cấy phết bề mặt. Cấy máu khi mức 4.</div>
<div class="box warn"><span class="lab">Phẫu thuật cấp cứu khi</span>Nhiễm khuẩn mức 4, áp xe sâu, hơi trong mô, viêm cân hoại tử, chèn ép khoang, hoại thư ướt lan rộng. Kháng sinh không thay được cắt lọc và dẫn lưu.</div>
<p class="small">Phác đồ kháng sinh: {{dfi-nhe}} (mức 2) và {{dfi-nang}} (mức 3–4); công cụ tính lộ trình có hai hội chứng này.</p>
''')

page('B', 'dfi-vet-thuong', 'Bàn chân đái tháo đường: tưới máu, cắt lọc, băng, VAC', '''
<table class="t">
<tr><th style="width:26%">Đánh giá tưới máu</th><th>Thực hành[[IWGDFPAD23]]</th></tr>
<tr><td>Mọi vết loét</td><td>Bắt mạch mu chân, chày sau; Doppler sóng mạch; ABI và chỉ số ngón chân–cánh tay (TBI). ABI có thể cao giả do vôi hóa: dùng áp lực ngón chân.</td></tr>
<tr><td>Cần chụp mạch, tái thông sớm</td><td>Áp lực ngón chân &lt; 30 mmHg hoặc TcPO₂ &lt; 25 mmHg; loét không lành sau 4–6 tuần dù chăm sóc tốt; nhiễm khuẩn kèm thiếu máu chi (dẫn lưu trước, tái thông trong vài ngày).</td></tr>
<tr><td>Sau tái thông</td><td>Kháng kết tập, statin, kiểm soát đường huyết, bỏ thuốc lá; theo dõi tái hẹp.</td></tr></table>
<div class="box key"><span class="lab">Chăm sóc vết loét[[IWGDFHEAL23]]</span><ul>
<li><b>Cắt lọc sắc</b> (dao, kéo) mô hoại tử, chai, mô xơ; lặp lại khi cần. Thiếu máu nặng chưa tái thông: cắt lọc thận trọng, tránh làm rộng vết thương.</li>
<li><b>Giảm tải tì đè</b>: loét gan bàn chân do thần kinh: bó bột tiếp xúc toàn phần hoặc nẹp cao gối không tháo; quan trọng ngang kháng sinh.</li>
<li><b>Băng</b>: chọn theo dịch tiết, giữ ẩm vừa đủ, thay đều. Loét thần kinh–thiếu máu không nhiễm khuẩn chậm lành: cân nhắc băng sucrose octasulfate.</li>
<li><b>Hút áp lực âm (VAC, NPWT)</b>: cân nhắc cho vết mổ sau cắt lọc, cắt cụt bàn chân; chưa đủ bằng chứng cho loét không phẫu thuật. Không đặt lên mô hoại tử chưa cắt lọc, ổ nhiễm chưa dẫn lưu.</li>
<li><b>Mật ong, băng bạc, iod</b> <span class="ck">ĐỐI CHIẾU</span>: không có bằng chứng giúp lành loét hay thay kháng sinh; IWGDF không khuyến cáo dùng với mục đích làm lành. Chỉ dùng như băng phủ khi sẵn có, không thay cắt lọc.</li>
<li><b>Oxy cao áp, oxy tại chỗ, miếng dán bạch cầu–tiểu cầu–fibrin, sản phẩm nhau thai</b>: cân nhắc khi loét không lành dù chăm sóc chuẩn và có sẵn nguồn lực; không dùng để điều trị nhiễm khuẩn.</li></ul></div>
<div class="box note"><span class="lab">Theo dõi</span>Đo kích thước loét mỗi tuần; giảm &lt; 50% sau 4 tuần: xem lại tưới máu, nhiễm khuẩn, giảm tải. Đường huyết, HbA1c, albumin; khám chân hằng ngày khi nằm viện.</div>
''')

# =============================== Kháng sinh đồ ===============================
import ksd as _K
page('E', 'ksd', 'Đọc kháng sinh đồ: chọn kháng sinh đích', '''
<div class="box key"><span class="lab">5 bước (công cụ web chụp ảnh phiếu và làm theo đúng các bước này)</span>
<div class="num"><span class="n">1</span><div><b>Vi khuẩn gây bệnh hay nhiễm bẩn?</b> Tụ cầu coagulase âm 1/2 chai, S. maltophilia hay Enterococcus trong đờm thường không cần điều trị.</div></div>
<div class="num"><span class="n">2</span><div><b>Bỏ thuốc kháng tự nhiên</b>: phiếu ghi S cũng không dùng (trang sau)[[EUCASTPHE]].</div></div>
<div class="num"><span class="n">3</span><div><b>Áp quy tắc chuyên gia</b> (bảng dưới): một kết quả kéo theo cả nhóm thuốc[[EUCASTER13,IDSAAMR26]].</div></div>
<div class="num"><span class="n">4</span><div><b>Bỏ thuốc không tới được ổ nhiễm</b> (trang sau).</div></div>
<div class="num"><span class="n">5</span><div><b>Chọn thuốc phổ hẹp nhất còn nhạy</b>, chuyển uống khi ổn định, chỉnh liều theo CrCl hoặc lọc máu.</div></div></div>
<table class="t tt">
<tr><th style="width:27%">Kết quả trên phiếu</th><th>Xử trí</th></tr>
<tr><td>Tụ cầu: oxacillin hoặc cefoxitin R (MRSA)</td><td>Kháng mọi beta-lactam trên phiếu. Vancomycin, daptomycin (không dùng cho phổi), linezolid[[IDSAMRSA11]].</td></tr>
<tr><td>Tụ cầu: oxacillin S (MSSA)</td><td>Oxacillin/cloxacillin hoặc cefazolin; vancomycin kém hơn, chỉ dùng khi dị ứng. Erythromycin R + clindamycin S: hỏi D-test.</td></tr>
<tr><td>E. coli, Klebsiella kháng ceftriaxone hoặc ceftazidime (nghi ESBL)</td><td>Nhiễm khuẩn huyết, ngoài bàng quang: carbapenem; pip-tazo, cefepime không ưu tiên dù S[[MERINO18]]. Tiết niệu có biến chứng: TMP-SMX, quinolone nếu S. Viêm bàng quang: nitrofurantoin, TMP-SMX, quinolone nếu S.</td></tr>
<tr><td>Enterobacter cloacae, K. aerogenes, Citrobacter freundii</td><td>Bật AmpC khi điều trị: nhiễm khuẩn nặng dùng cefepime (MIC ≤ 8) dù ceftriaxone S[[IDSAAMR26]].</td></tr>
<tr><td>Kháng carbapenem (CRE)</td><td>Xác định carbapenemase; ceftazidime-avibactam nếu S (NDM: aztreonam-avibactam, cefiderocol, hoặc thêm aztreonam). Hội chẩn truyền nhiễm.</td></tr>
<tr><td>P. aeruginosa</td><td>Còn beta-lactam S thì dùng, truyền kéo dài; aminoglycoside chỉ đơn trị cho đường niệu.</td></tr>
<tr><td>A. baumannii kháng carbapenem</td><td>Ampicillin-sulbactam liều cao (sulbactam 9 g/ngày) + ít nhất 1 thuốc còn nhạy; không đơn trị.</td></tr>
<tr><td>Enterococcus</td><td>Ampicillin S: ampicillin (VNTM E. faecalis: + ceftriaxone). Ampicillin R: vancomycin; VRE: linezolid, daptomycin liều cao.</td></tr>
<tr><td>S. maltophilia</td><td>Cefiderocol nếu có. Không có: TMP-SMX phối hợp levofloxacin hoặc minocycline. Không dùng carbapenem, ceftazidime.</td></tr></table>
<p class="small"><b>I</b>: theo EUCAST là “nhạy khi tăng liều” (dùng liều cao, truyền kéo dài); theo CLSI là trung gian, tránh khi còn thuốc S. Cefepime “SDD”: dùng liều cao.</p>
''')
def _tn_rows():
    rows = ''
    for k, v in _K.VK.items():
        ds = [_K.KSD_THUOC[x]['ten'] for x in v['tn'] if x in _K.KSD_THUOC and x not in ('aztreonam', 'colistin', 'polymyxin-b')]
        if v['gram'] == '+': ds = ['Aztreonam', 'Colistin'] + ds
        rows += f'<tr><td>{v["ten"].split(" (")[0]}</td><td>{", ".join(ds) or "–"}</td></tr>'
    rows += '<tr><td>Thêm theo loài</td><td>Klebsiella: ampicillin. Proteus, Morganella, Providencia: colistin, tigecycline, nitrofurantoin. Serratia: colistin, nitrofurantoin.</td></tr>'
    return rows
def _o_ten(os_):
    on = dict(_K.O); tat = [k for k, _ in _K.O]
    if set(os_) == set(tat): return 'mọi ổ nhiễm'
    if set(tat) - set(os_) == {'bq'}: return 'mọi ổ trừ viêm bàng quang'
    return ', '.join(on[o].split(' (')[0].split(',')[0].lower() for o in os_)
def _o_rows():
    on = dict(_K.O); r = ''
    for k, os_, muc, ly in _K.O_LUAT:
        r += f'<tr><td>{_K.KSD_THUOC[k]["ten"]}</td><td>{"Không dùng" if muc == "cam" else "Không ưu tiên"}: {_o_ten(os_)}</td><td>{ly}</td></tr>'
    return r
page('E', 'ksd-2', 'Kháng tự nhiên: phiếu ghi S cũng không dùng', '''
<table class="t tt"><tr><th style="width:27%">Vi khuẩn</th><th>Kháng tự nhiên (không dùng dù phiếu ghi S)[[EUCASTPHE]]</th></tr>''' + _tn_rows() + '''</table>
<p class="small">Tụ cầu với carbapenem, kể cả ertapenem: không phải kháng tự nhiên. Tính nhạy suy từ cefoxitin/oxacillin: MSSA nhạy, MRSA kháng[[EUCASTBP26]]; MSSA vẫn ưu tiên oxacillin, cefazolin.</p>
''')
page('E', 'ksd-3', 'Thuốc không tới được ổ nhiễm', '''
<table class="t tt"><tr><th style="width:24%">Thuốc</th><th style="width:36%">Ổ nhiễm</th><th>Lý do</th></tr>''' + _o_rows() + '''</table>
''')
