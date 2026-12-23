# -*- coding: utf-8 -*-
"""Dữ liệu cho công cụ đọc kháng sinh đồ (từng bệnh nhân).
KSD_THUOC: thuốc thường có trên phiếu kháng sinh đồ.
  ten    = tên hiện trên công cụ
  ten_en = các tên/viết tắt có thể in trên phiếu (để nhận chữ từ ảnh, dán chữ); viết thường, không dấu
  dt     = mã thuốc điều trị trong data.py (rỗng = chỉ để suy luận, không kê trực tiếp)
VK: nhóm vi khuẩn. ten_en = tên có thể in trên phiếu.
  tn   = kháng tự nhiên (không dùng dù phiếu ghi S) theo EUCAST Expected Resistant Phenotypes
  uu   = thứ tự ưu tiên (phổ hẹp trước), mã KSD_THUOC
O: ổ nhiễm.
Nguồn: EUCAST expert rules/expected phenotypes; IDSA 2026 (Gram âm kháng thuốc); IDSA MRSA 2011; ESC 2023 VNTM; MERINO.
"""

KSD_THUOC = {
 'penicillin':  dict(ten='Penicillin G', ten_en=['penicillin g', 'benzylpenicillin', 'penicillin'], dt=[]),
 'ampicillin':  dict(ten='Ampicillin', ten_en=['ampicillin', 'amoxicillin'], dt=['ampicillin']),
 'amox-clav':   dict(ten='Amoxicillin-clavulanate', ten_en=['amoxicillin/clavulanic acid', 'amoxicillin clavulanic', 'amoxicillin-clavulanate', 'amoxicillin/clavulanate', 'amox/clav', 'augmentin', 'amc'], dt=['amox-clav']),
 'ampi-sul':    dict(ten='Ampicillin-sulbactam', ten_en=['ampicillin/sulbactam', 'ampicillin sulbactam', 'ampicillin-sulbactam', 'unasyn', 'sam'], dt=['ampi-sul']),
 'pip-tazo':    dict(ten='Piperacillin-tazobactam', ten_en=['piperacillin/tazobactam', 'piperacillin tazobactam', 'piperacillin-tazobactam', 'tazocin', 'tzp'], dt=['pip-tazo']),
 'oxacillin':   dict(ten='Oxacillin', ten_en=['oxacillin', 'cloxacillin', 'methicillin', 'meticillin'], dt=['oxacillin']),
 'cefoxitin':   dict(ten='Cefoxitin (sàng lọc)', ten_en=['cefoxitin screen', 'cefoxitin', 'fox screen'], dt=[]),
 'cefazolin':   dict(ten='Cefazolin', ten_en=['cefazolin', 'cephazolin', 'cefalotin', 'cephalothin'], dt=['cefazolin']),
 'cefuroxime':  dict(ten='Cefuroxime', ten_en=['cefuroxime'], dt=['cefuroxime']),
 'ceftriaxone': dict(ten='Ceftriaxone', ten_en=['ceftriaxone'], dt=['ceftriaxone']),
 'cefotaxime':  dict(ten='Cefotaxime', ten_en=['cefotaxime'], dt=['cefotaxime']),
 'ceftazidime': dict(ten='Ceftazidime', ten_en=['ceftazidime'], dt=['ceftazidime']),
 'cefepime':    dict(ten='Cefepime', ten_en=['cefepime'], dt=['cefepime']),
 'cefop-sul':   dict(ten='Cefoperazone-sulbactam', ten_en=['cefoperazone/sulbactam', 'cefoperazone sulbactam', 'cefoperazone-sulbactam', 'sulperazon'], dt=['cefop-sul']),
 'caz-avi':     dict(ten='Ceftazidime-avibactam', ten_en=['ceftazidime/avibactam', 'ceftazidime avibactam', 'ceftazidime-avibactam', 'zavicefta'], dt=['caz-avi']),
 'aztreonam':   dict(ten='Aztreonam', ten_en=['aztreonam'], dt=['aztreonam']),
 'ertapenem':   dict(ten='Ertapenem', ten_en=['ertapenem'], dt=['ertapenem']),
 'imipenem':    dict(ten='Imipenem', ten_en=['imipenem'], dt=['imipenem']),
 'meropenem':   dict(ten='Meropenem', ten_en=['meropenem'], dt=['meropenem']),
 'gentamicin':  dict(ten='Gentamicin', ten_en=['gentamicin', 'gentamycin'], dt=['gentamicin']),
 'genta-hl':    dict(ten='Gentamicin nồng độ cao (HLAR)', ten_en=['gentamicin high level', 'high level gentamicin', 'gentamicin synergy', 'gentamicin hl', 'hlar'], dt=[]),
 'amikacin':    dict(ten='Amikacin', ten_en=['amikacin'], dt=['amikacin']),
 'tobramycin':  dict(ten='Tobramycin', ten_en=['tobramycin'], dt=[]),
 'ciprofloxacin': dict(ten='Ciprofloxacin', ten_en=['ciprofloxacin'], dt=['ciprofloxacin']),
 'levofloxacin': dict(ten='Levofloxacin', ten_en=['levofloxacin'], dt=['levofloxacin']),
 'moxifloxacin': dict(ten='Moxifloxacin', ten_en=['moxifloxacin'], dt=['moxifloxacin']),
 'tmp-smx':     dict(ten='Trimethoprim-sulfamethoxazole', ten_en=['trimethoprim/sulfamethoxazole', 'trimethoprim sulfamethoxazole', 'trimethoprim-sulfamethoxazole', 'sulfamethoxazole/trimethoprim', 'cotrimoxazole', 'co-trimoxazole', 'bactrim', 'sxt'], dt=['tmp-smx']),
 'nitrofurantoin': dict(ten='Nitrofurantoin', ten_en=['nitrofurantoin'], dt=['nitrofurantoin']),
 'fosfomycin':  dict(ten='Fosfomycin', ten_en=['fosfomycin'], dt=['fosfomycin']),
 'vancomycin':  dict(ten='Vancomycin', ten_en=['vancomycin'], dt=['vancomycin']),
 'teicoplanin': dict(ten='Teicoplanin', ten_en=['teicoplanin'], dt=['teicoplanin']),
 'linezolid':   dict(ten='Linezolid', ten_en=['linezolid'], dt=['linezolid']),
 'daptomycin':  dict(ten='Daptomycin', ten_en=['daptomycin'], dt=['daptomycin']),
 'tigecycline': dict(ten='Tigecycline', ten_en=['tigecycline'], dt=['tigecycline']),
 'doxycycline': dict(ten='Doxycycline', ten_en=['doxycycline', 'minocycline', 'tetracycline'], dt=['doxycycline']),
 'clindamycin': dict(ten='Clindamycin', ten_en=['clindamycin'], dt=['clindamycin']),
 'erythromycin': dict(ten='Erythromycin', ten_en=['erythromycin', 'azithromycin', 'clarithromycin'], dt=[]),
 'rifampicin':  dict(ten='Rifampicin', ten_en=['rifampicin', 'rifampin'], dt=['rifampicin']),
 'colistin':    dict(ten='Colistin', ten_en=['colistin', 'polymyxin e'], dt=['colistin']),
 'polymyxin-b': dict(ten='Polymyxin B', ten_en=['polymyxin b', 'polymyxin'], dt=['polymyxin-b']),
}

# Nhóm thuốc để suy luận
BL = ['penicillin', 'ampicillin', 'amox-clav', 'ampi-sul', 'pip-tazo', 'oxacillin', 'cefazolin', 'cefuroxime', 'ceftriaxone', 'cefotaxime',
      'ceftazidime', 'cefepime', 'cefop-sul', 'caz-avi', 'aztreonam', 'ertapenem', 'imipenem', 'meropenem']
GP_ONLY = ['oxacillin', 'vancomycin', 'teicoplanin', 'linezolid', 'daptomycin', 'clindamycin', 'erythromycin', 'rifampicin', 'genta-hl', 'cefoxitin', 'penicillin']
GN_TN_GP = ['aztreonam', 'colistin', 'polymyxin-b']  # Gram dương kháng tự nhiên

VK = {
 'sau':   dict(ten='Staphylococcus aureus', gram='+', ten_en=['staphylococcus aureus', 'staph aureus', 's. aureus', 's.aureus', 'mrsa', 'mssa'],
              tn=GN_TN_GP + ['ertapenem'],
              uu=['oxacillin', 'cefazolin', 'vancomycin', 'daptomycin', 'linezolid', 'teicoplanin', 'tmp-smx', 'doxycycline', 'clindamycin', 'levofloxacin']),
 'cons':  dict(ten='Tụ cầu coagulase âm (S. epidermidis…)', gram='+', ten_en=['staphylococcus epidermidis', 'coagulase negative', 'coagulase-negative', 'staphylococcus haemolyticus', 'staphylococcus hominis', 'staphylococcus capitis', 'staphylococcus lugdunensis', 'staphylococcus warneri', 'cons'],
              tn=GN_TN_GP + ['ertapenem'],
              uu=['oxacillin', 'cefazolin', 'vancomycin', 'daptomycin', 'linezolid', 'teicoplanin', 'tmp-smx', 'doxycycline', 'clindamycin']),
 'efa':   dict(ten='Enterococcus faecalis', gram='+', ten_en=['enterococcus faecalis', 'e. faecalis', 'enterococcus spp', 'enterococcus'],
              tn=GN_TN_GP + ['oxacillin', 'cefazolin', 'cefuroxime', 'ceftriaxone', 'cefotaxime', 'ceftazidime', 'cefepime', 'cefop-sul', 'caz-avi', 'ertapenem', 'clindamycin', 'tmp-smx', 'erythromycin', 'gentamicin', 'amikacin', 'tobramycin'],
              uu=['ampicillin', 'nitrofurantoin', 'fosfomycin', 'vancomycin', 'teicoplanin', 'linezolid', 'daptomycin']),
 'efm':   dict(ten='Enterococcus faecium', gram='+', ten_en=['enterococcus faecium', 'e. faecium'],
              tn=GN_TN_GP + ['oxacillin', 'cefazolin', 'cefuroxime', 'ceftriaxone', 'cefotaxime', 'ceftazidime', 'cefepime', 'cefop-sul', 'caz-avi', 'ertapenem', 'clindamycin', 'tmp-smx', 'erythromycin', 'gentamicin', 'amikacin', 'tobramycin'],
              uu=['ampicillin', 'nitrofurantoin', 'fosfomycin', 'vancomycin', 'teicoplanin', 'linezolid', 'daptomycin']),
 'strep': dict(ten='Liên cầu (Streptococcus, kể cả phế cầu)', gram='+', ten_en=['streptococcus', 'viridans', 'pneumoniae streptococcus', 'streptococcus pneumoniae', 'streptococcus agalactiae', 'streptococcus pyogenes', 'streptococcus gallolyticus', 'streptococcus mitis', 'streptococcus oralis', 'streptococcus anginosus'],
              tn=GN_TN_GP + ['gentamicin', 'amikacin', 'tobramycin'],
              uu=['penicillin', 'ampicillin', 'ceftriaxone', 'cefazolin', 'vancomycin', 'linezolid', 'levofloxacin', 'clindamycin', 'doxycycline']),
 'ent':   dict(ten='E. coli, Klebsiella, Proteus mirabilis (Enterobacterales nguy cơ AmpC thấp)', gram='-', ten_en=['escherichia coli', 'e. coli', 'e.coli', 'klebsiella pneumoniae', 'klebsiella oxytoca', 'klebsiella', 'proteus mirabilis', 'proteus', 'salmonella'],
              tn=[],  # Klebsiella: ampicillin; Proteus: colistin, tigecycline, nitrofurantoin, doxycycline → xem TN_LOAI
              uu=['ampicillin', 'cefazolin', 'amox-clav', 'ceftriaxone', 'cefotaxime', 'tmp-smx', 'ciprofloxacin', 'levofloxacin', 'nitrofurantoin', 'fosfomycin', 'ampi-sul', 'cefuroxime', 'pip-tazo', 'cefepime', 'gentamicin', 'amikacin', 'ertapenem', 'meropenem', 'imipenem', 'caz-avi', 'tigecycline', 'colistin', 'polymyxin-b']),
 'ampc':  dict(ten='Enterobacter, Citrobacter freundii, Klebsiella aerogenes, Serratia, Morganella (nhóm AmpC)', gram='-', ten_en=['enterobacter cloacae', 'enterobacter aerogenes', 'klebsiella aerogenes', 'enterobacter', 'citrobacter freundii', 'citrobacter', 'serratia marcescens', 'serratia', 'morganella morganii', 'morganella', 'providencia', 'hafnia'],
              tn=['ampicillin', 'amox-clav', 'ampi-sul', 'cefazolin', 'cefoxitin', 'cefuroxime'],
              uu=['cefepime', 'tmp-smx', 'ciprofloxacin', 'levofloxacin', 'nitrofurantoin', 'ceftriaxone', 'gentamicin', 'amikacin', 'pip-tazo', 'ertapenem', 'meropenem', 'imipenem', 'caz-avi', 'tigecycline', 'colistin', 'polymyxin-b']),
 'pae':   dict(ten='Pseudomonas aeruginosa', gram='-', ten_en=['pseudomonas aeruginosa', 'p. aeruginosa', 'pseudomonas'],
              tn=['ampicillin', 'amox-clav', 'ampi-sul', 'cefazolin', 'cefuroxime', 'cefoxitin', 'ceftriaxone', 'cefotaxime', 'ertapenem', 'tmp-smx', 'tigecycline', 'doxycycline', 'nitrofurantoin'],
              uu=['pip-tazo', 'ceftazidime', 'cefepime', 'ciprofloxacin', 'levofloxacin', 'aztreonam', 'meropenem', 'imipenem', 'cefop-sul', 'caz-avi', 'amikacin', 'gentamicin', 'colistin', 'polymyxin-b']),
 'aba':   dict(ten='Acinetobacter baumannii', gram='-', ten_en=['acinetobacter baumannii', 'acinetobacter', 'a. baumannii'],
              tn=['ampicillin', 'amox-clav', 'cefazolin', 'cefuroxime', 'cefoxitin', 'aztreonam', 'ertapenem', 'fosfomycin', 'nitrofurantoin', 'caz-avi'],
              uu=['ampi-sul', 'meropenem', 'imipenem', 'cefop-sul', 'pip-tazo', 'cefepime', 'ceftazidime', 'levofloxacin', 'ciprofloxacin', 'tmp-smx', 'amikacin', 'gentamicin', 'doxycycline', 'tigecycline', 'colistin', 'polymyxin-b']),
 'steno': dict(ten='Stenotrophomonas maltophilia', gram='-', ten_en=['stenotrophomonas maltophilia', 'stenotrophomonas', 's. maltophilia'],
              tn=['ampicillin', 'amox-clav', 'ampi-sul', 'pip-tazo', 'cefazolin', 'cefuroxime', 'ceftriaxone', 'cefotaxime', 'cefepime', 'aztreonam', 'ertapenem', 'imipenem', 'meropenem', 'fosfomycin', 'gentamicin', 'amikacin', 'tobramycin', 'nitrofurantoin'],
              uu=['tmp-smx', 'levofloxacin', 'doxycycline', 'tigecycline', 'ceftazidime']),
}

# Kháng tự nhiên theo LOÀI (bổ sung cho nhóm), khớp theo tên loài nhận được
TN_LOAI = {
 'klebsiella': ['ampicillin'],
 'proteus': ['colistin', 'polymyxin-b', 'tigecycline', 'nitrofurantoin', 'doxycycline'],
 'serratia': ['colistin', 'polymyxin-b', 'nitrofurantoin'],
 'morganella': ['colistin', 'polymyxin-b', 'tigecycline', 'nitrofurantoin'],
 'providencia': ['colistin', 'polymyxin-b', 'tigecycline', 'nitrofurantoin'],
 'faecium': [],
}

O = [
 ('mau', 'Nhiễm khuẩn huyết'),
 ('ie', 'Viêm nội tâm mạc, nhiễm khuẩn thiết bị tim mạch / mảnh ghép mạch'),
 ('phoi', 'Viêm phổi'),
 ('bq', 'Viêm bàng quang (nhiễm khuẩn niệu dưới)'),
 ('than', 'Viêm thận-bể thận, nhiễm khuẩn niệu có sốt'),
 ('da', 'Da, mô mềm, vết mổ, bàn chân đái tháo đường'),
 ('xuong', 'Xương, khớp'),
 ('bung', 'Ổ bụng'),
]

# Thuốc không dùng/không ưu tiên theo ổ nhiễm: (mã, các ổ, mức 'cam' = không dùng | 'han' = không ưu tiên, lý do)
O_LUAT = [
 ('nitrofurantoin', ['mau', 'ie', 'phoi', 'than', 'da', 'xuong', 'bung'], 'cam', 'chỉ đạt nồng độ ở bàng quang'),
 ('fosfomycin', ['mau', 'ie', 'phoi', 'than', 'da', 'xuong', 'bung'], 'cam', 'dạng uống chỉ dùng cho viêm bàng quang'),
 ('daptomycin', ['phoi'], 'cam', 'bị surfactant ở phổi bất hoạt'),
 ('tigecycline', ['mau', 'ie'], 'cam', 'nồng độ trong máu thấp, tăng tử vong'),
 ('tigecycline', ['bq', 'than'], 'cam', 'nồng độ trong nước tiểu thấp'),
 ('moxifloxacin', ['bq', 'than'], 'cam', 'nồng độ trong nước tiểu thấp'),
 ('polymyxin-b', ['bq', 'than'], 'han', 'thải qua nước tiểu ít; colistin phù hợp hơn cho đường niệu'),
 ('gentamicin', ['mau', 'ie', 'phoi', 'da', 'xuong', 'bung'], 'han', 'không dùng đơn trị ngoài đường niệu; chỉ phối hợp'),
 ('amikacin', ['mau', 'ie', 'phoi', 'da', 'xuong', 'bung'], 'han', 'không dùng đơn trị ngoài đường niệu; chỉ phối hợp'),
 ('colistin', ['phoi'], 'han', 'thấm phổi kém khi dùng đường TM đơn độc'),
 ('doxycycline', ['mau', 'ie'], 'han', 'kìm khuẩn, không dùng cho nhiễm khuẩn huyết'),
 ('clindamycin', ['mau', 'ie'], 'han', 'kìm khuẩn, không dùng cho nhiễm khuẩn huyết, VNTM'),
 ('tmp-smx', ['ie'], 'han', 'kém hơn vancomycin/beta-lactam cho VNTM do tụ cầu'),
 ('linezolid', ['ie'], 'han', 'kìm khuẩn; chỉ dùng khi không còn lựa chọn diệt khuẩn'),
 ('amox-clav', ['mau', 'ie'], 'han', 'dạng uống; dùng khi xuống thang sau khi ổn định'),
 ('rifampicin', ['mau', 'ie', 'phoi', 'bq', 'than', 'da', 'xuong', 'bung'], 'han', 'không bao giờ dùng đơn độc; chỉ phối hợp khi có thiết bị/mảnh ghép, xương khớp, theo hội chẩn'),
]
