# -*- coding: utf-8 -*-
"""Lịch cho thuốc ở bệnh nhân lọc máu chu kỳ (dạng có cấu trúc) và cách pha từng thuốc.
Liều khớp với trường `hd` trong data.py; engine.js dùng để lập lịch 7 ngày.

HDLICH[id]:
  kieu  'q'      : mỗi h giờ theo giờ cố định; liều rơi vào giờ lọc dời ra ngay sau lọc
        'ngay'   : 1 lần/ngày; ngày lọc cho ngay sau lọc, ngày không lọc cùng giờ đó
        'q48'    : mỗi 48 giờ, cùng giờ kết thúc lọc
        'sauLoc' : chỉ cho sau mỗi buổi lọc
        'khong'  : không chỉnh theo lọc máu (giờ cố định mỗi h giờ)
        'ghi'    : phác đồ phức tạp, chỉ hiện ghi chú (không lập lịch tự động)
  lieu, nap, them (bổ sung sau lọc), l72 (liều sau buổi lọc trước khoảng nghỉ 72 giờ)
  mgkg  : [thấp, cao] mg/kg cho liều duy trì; napkg: mg/kg liều nạp
  mau   : việc đo nồng độ
"""
HDLICH = {
 'ampicillin':  dict(kieu='q', h=12, lieu='2 g'),
 'ampi-sul':    dict(kieu='ngay', lieu='3 g'),
 'amox-clav':   dict(kieu='ngay', lieu='500/125 mg uống', them='500/125 mg uống'),
 'oxacillin':   dict(kieu='khong', h=4, lieu='2 g'),
 'pip-tazo':    dict(kieu='q', h=8, lieu='2,25 g', them='0,75 g'),
 'cefazolin':   dict(kieu='sauLoc', nap='2 g', lieu='2 g', l72='3 g'),
 'cefuroxime':  dict(kieu='ngay', lieu='750 mg'),
 'ceftriaxone': dict(kieu='khong', h=24, lieu='1–2 g'),
 'cefotaxime':  dict(kieu='ngay', lieu='1–2 g'),
 'ceftazidime': dict(kieu='sauLoc', nap='1 g', lieu='1 g'),
 'cefepime':    dict(kieu='ngay', nap='1 g', lieu='0,5–1 g'),
 'cefop-sul':   dict(kieu='q', h=12, lieu='1 g'),
 'caz-avi':     dict(kieu='q48', lieu='0,94 g'),
 'ertapenem':   dict(kieu='ngay', lieu='500 mg'),
 'meropenem':   dict(kieu='ngay', lieu='500 mg'),
 'imipenem':    dict(kieu='q', h=6, lieu='200 mg'),
 'aztreonam':   dict(kieu='q', h=8, nap='2 g', lieu='500 mg', them='250 mg'),
 'vancomycin':  dict(kieu='sauLoc', vanco=True, mau='Lấy máu đo nồng độ vancomycin TRƯỚC buổi lọc (đích 15–20 mg/L)'),
 'linezolid':   dict(kieu='q', h=12, lieu='600 mg'),
 'daptomycin':  dict(kieu='sauLoc', mgkg=[6, 10], mau='CK hằng tuần'),
 'gentamicin':  dict(kieu='sauLoc', napkg=2, mgkg=[1, 1.5], mau='Lấy máu đo nồng độ gentamicin TRƯỚC buổi lọc (cho liều nếu < 2 mg/L)'),
 'genta-ie':    dict(kieu='sauLoc', mgkg=[1, 1], mau='Lấy máu đo nồng độ gentamicin TRƯỚC buổi lọc (đích < 1 mg/L)'),
 'ceftriaxone-ie': dict(kieu='khong', h=12, lieu='2 g'),
 'tigecycline': dict(kieu='khong', h=12, nap='100 mg', lieu='50 mg'),
 'amikacin':    dict(kieu='sauLoc', mgkg=[5, 7.5], mau='Lấy máu đo nồng độ amikacin TRƯỚC buổi lọc'),
 'levofloxacin': dict(kieu='q48', nap='750 mg', lieu='500 mg'),
 'ciprofloxacin': dict(kieu='ngay', lieu='TM 400 mg hoặc uống 500 mg'),
 'moxifloxacin': dict(kieu='khong', h=24, lieu='400 mg'),
 'azithromycin': dict(kieu='khong', h=24, lieu='500 mg'),
 'clarithromycin': dict(kieu='ngay', lieu='500 mg'),
 'doxycycline': dict(kieu='khong', h=12, lieu='100 mg'),
 'metronidazole': dict(kieu='q', h=12, lieu='500 mg'),
 'metro-tc':    dict(kieu='q', h=8, lieu='500 mg'),
 'clindamycin': dict(kieu='khong', h=8, lieu='600 mg'),
 'clinda-po':   dict(kieu='khong', h=6, lieu='300–450 mg uống'),
 'rifampicin':  dict(kieu='khong', h=8, lieu='300 mg uống'),
 'fluconazole': dict(kieu='sauLoc', nap='800 mg', lieu='400 mg'),
 'caspofungin': dict(kieu='khong', h=24, nap='70 mg', lieu='50 mg'),
 'micafungin':  dict(kieu='khong', h=24, lieu='100 mg'),
 'anidulafungin': dict(kieu='khong', h=24, nap='200 mg', lieu='100 mg'),
 'oseltamivir': dict(kieu='sauLoc', lieu='30 mg uống'),
 'remdesivir':  dict(kieu='khong', h=24, nap='200 mg', lieu='100 mg'),
 'vanco-po':    dict(kieu='khong', h=6, lieu='125 mg uống'),
 'vanco-po-tc': dict(kieu='khong', h=6, lieu='500 mg uống'),
 'fidaxomicin': dict(kieu='khong', h=12, lieu='200 mg uống'),
}

# Cách pha. lo: dạng thuốc thường gặp; hn: hoàn nguyên; pha: dung dịch pha loãng; tg: thời gian truyền tối thiểu;
# kv: điều cần tránh khi pha. Nguồn: tờ hướng dẫn sử dụng (LABEL); biệt dược khác: ĐỐI CHIẾU tờ hướng dẫn tại khoa.
PHA = {
 'ampicillin':  dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g', pha='50–100 mL NaCl 0,9%', tg='15–30 phút', kv='Không pha glucose (kém ổn định); dùng trong 1 giờ'),
 'ampi-sul':    dict(lo='Lọ 1,5 g', hn='3,2 mL nước cất/1,5 g', pha='50–100 mL NaCl 0,9%', tg='15–30 phút', kv='Không pha glucose'),
 'oxacillin':   dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g', pha='100 mL NaCl 0,9%', tg='30 phút', kv=''),
 'pip-tazo':    dict(lo='Lọ 4,5 g (dạng 2,25 g: lọ 2,25 g)', hn='20 mL nước cất/4,5 g (10 mL/2,25 g)', pha='50–150 mL NaCl 0,9% hoặc G5%', tg='30 phút (hoặc kéo dài 4 giờ)', kv='Không pha Ringer lactat (trừ biệt dược có EDTA); tương kỵ aminoglycoside cùng dây'),
 'cefazolin':   dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g', pha='50–100 mL NaCl 0,9% hoặc G5%', tg='30 phút (hoặc tiêm TM chậm 3–5 phút)', kv=''),
 'cefuroxime':  dict(lo='Lọ 750 mg', hn='8 mL nước cất/750 mg', pha='50–100 mL NaCl 0,9%', tg='30 phút', kv=''),
 'ceftriaxone-ie': dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g', pha='50–100 mL NaCl 0,9% hoặc G5%', tg='30 phút', kv='Không pha hoặc truyền cùng dây với dung dịch chứa canxi'),
 'genta-ie': dict(lo='Ống 80 mg/2 mL', hn='Không cần', pha='50–100 mL NaCl 0,9%', tg='30 phút', kv='Không trộn chung beta-lactam'),
 'ceftriaxone': dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g', pha='50–100 mL NaCl 0,9% hoặc G5%', tg='30 phút', kv='Không pha hoặc truyền cùng dây với dung dịch chứa canxi (Ringer lactat, calci gluconat)'),
 'cefotaxime':  dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g', pha='50–100 mL NaCl 0,9%', tg='20–60 phút', kv=''),
 'ceftazidime': dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g (có sinh khí, chờ tan hết)', pha='50–100 mL NaCl 0,9%', tg='30 phút', kv=''),
 'cefepime':    dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g', pha='50–100 mL NaCl 0,9%', tg='30 phút', kv=''),
 'cefop-sul':   dict(lo='Lọ 1 g (0,5 + 0,5)', hn='10 mL nước cất/1 g', pha='50–100 mL NaCl 0,9%', tg='15–60 phút', kv=''),
 'caz-avi':     dict(lo='Lọ 2,5 g', hn='10 mL nước cất/2,5 g', pha='100 mL NaCl 0,9% (rút liều cần dùng)', tg='2 giờ', kv=''),
 'ertapenem':   dict(lo='Lọ 1 g', hn='10 mL nước cất/1 g', pha='50 mL NaCl 0,9% (500 mg: rút 5 mL)', tg='30 phút', kv='Không pha glucose'),
 'meropenem':   dict(lo='Lọ 500 mg hoặc 1 g', hn='10 mL nước cất/500 mg (20 mL/1 g)', pha='50–100 mL NaCl 0,9%', tg='15–30 phút (hoặc kéo dài 3 giờ)', kv='Pha xong dùng ngay, nhất là khi truyền kéo dài'),
 'imipenem':    dict(lo='Lọ 500 mg', hn='Lắc với 10 mL dịch truyền', pha='100 mL NaCl 0,9%', tg='20–30 phút (1 g: 40–60 phút)', kv='Truyền nhanh gây buồn nôn, nôn'),
 'aztreonam':   dict(lo='Lọ 1 g', hn='3 mL nước cất/1 g', pha='50–100 mL NaCl 0,9%', tg='20–60 phút', kv=''),
 'vancomycin':  dict(lo='Lọ 500 mg hoặc 1 g', hn='10 mL nước cất/500 mg (20 mL/1 g)', pha='≤ 5 mg/mL (ngoại vi), ≤ 10 mg/mL (trung tâm)', tg='≤ 10 mg/phút, không dưới 60 phút (1 g ≈ 100 phút)', kv='Truyền nhanh: phản ứng truyền (đỏ bừng, tụt huyết áp)'),
 'teicoplanin': dict(lo='Lọ 200/400 mg + ống dung môi', hn='Bơm dung môi chậm, lăn nhẹ, không lắc', pha='Tiêm TM 3–5 phút hoặc pha 100 mL', tg='30 phút', kv=''),
 'linezolid':   dict(lo='Túi 600 mg/300 mL pha sẵn', hn='Không cần', pha='Truyền nguyên túi', tg='30–120 phút', kv=''),
 'daptomycin':  dict(lo='Lọ 500 mg', hn='10 mL NaCl 0,9%, để yên 10 phút, xoay nhẹ', pha='50 mL NaCl 0,9%', tg='30 phút (hoặc tiêm TM 2 phút)', kv='Không pha glucose'),
 'gentamicin':  dict(lo='Ống 80 mg/2 mL', hn='Không cần', pha='100 mL NaCl 0,9%', tg='30–60 phút', kv='Không trộn chung beta-lactam'),
 'amikacin':    dict(lo='Ống 500 mg/2 mL', hn='Không cần', pha='100–200 mL NaCl 0,9%', tg='30–60 phút', kv='Không trộn chung beta-lactam'),
 'levofloxacin': dict(lo='Chai 500 mg/100 mL hoặc 750 mg/150 mL', hn='Không cần', pha='Truyền nguyên chai', tg='500 mg ≥ 60 phút; 750 mg ≥ 90 phút', kv='Truyền nhanh: tụt huyết áp, buồn nôn, nôn'),
 'ciprofloxacin': dict(lo='Chai 200 mg/100 mL hoặc 400 mg/200 mL', hn='Không cần', pha='Truyền nguyên chai', tg='60 phút', kv='Truyền vào tĩnh mạch lớn (kích ứng tĩnh mạch)'),
 'moxifloxacin': dict(lo='Chai 400 mg/250 mL', hn='Không cần', pha='Truyền nguyên chai', tg='60 phút', kv=''),
 'azithromycin': dict(lo='Lọ 500 mg', hn='4,8 mL nước cất', pha='250 mL NaCl 0,9% (2 mg/mL)', tg='≥ 60 phút', kv='Không tiêm bolus'),
 'metronidazole': dict(lo='Chai 500 mg/100 mL', hn='Không cần', pha='Truyền nguyên chai', tg='30–60 phút', kv=''),
 'clindamycin': dict(lo='Ống 300 mg/2 mL hoặc 600 mg/4 mL', hn='Không cần', pha='600 mg trong 50–100 mL NaCl 0,9%', tg='≥ 20 phút (≤ 30 mg/phút)', kv='Không tiêm TM không pha loãng'),
 'tigecycline': dict(lo='Lọ 50 mg', hn='5,3 mL NaCl 0,9%', pha='100 mL NaCl 0,9%', tg='30–60 phút', kv=''),
 'doxycycline': dict(lo='Lọ 100 mg', hn='10 mL nước cất', pha='100–250 mL NaCl 0,9%', tg='1–4 giờ', kv='Tránh ánh sáng'),
 'colistin':    dict(lo='Lọ 1 triệu IU (≈ 33 mg CBA)', hn='3 mL nước cất, xoay nhẹ', pha='50–100 mL NaCl 0,9%', tg='30–60 phút', kv='Đơn vị: 1 triệu IU ≈ 33 mg CBA; ghi rõ đơn vị trong y lệnh'),
 'polymyxin-b': dict(lo='Lọ 500.000 IU', hn='2 mL nước cất', pha='300–500 mL G5%', tg='60–90 phút', kv=''),
 'tmp-smx':     dict(lo='Ống 80/400 mg/5 mL', hn='Không cần', pha='Mỗi ống 125 mL G5%', tg='60–90 phút', kv='Không pha NaCl 0,9% (dễ tủa)'),
 'rifampicin':  dict(lo='Lọ 600 mg', hn='10 mL nước cất', pha='500 mL G5% hoặc NaCl 0,9%', tg='3 giờ', kv=''),
 'fluconazole': dict(lo='Chai 200 mg/100 mL hoặc 400 mg/200 mL', hn='Không cần', pha='Truyền nguyên chai', tg='≤ 200 mg/giờ (400 mg ≥ 2 giờ)', kv=''),
 'caspofungin': dict(lo='Lọ 50 mg hoặc 70 mg (bảo quản lạnh)', hn='10,5 mL nước cất', pha='250 mL NaCl 0,9% (35–50 mg: có thể 100 mL)', tg='≈ 1 giờ', kv='Không pha glucose'),
 'micafungin':  dict(lo='Lọ 50 mg hoặc 100 mg', hn='5 mL NaCl 0,9%, xoay nhẹ, không lắc', pha='100 mL NaCl 0,9%', tg='1 giờ', kv='Che ánh sáng túi truyền'),
 'anidulafungin': dict(lo='Lọ 100 mg', hn='30 mL nước cất', pha='100 mg trong 250 mL; 200 mg trong 500 mL NaCl 0,9% hoặc G5%', tg='100 mg ≥ 90 phút; 200 mg ≥ 180 phút', kv=''),
 'ampho-lipo':  dict(lo='Lọ 50 mg', hn='12 mL nước cất, lắc mạnh 30 giây', pha='G5% qua màng lọc 5 µm, nồng độ 1–2 mg/mL', tg='2 giờ (dung nạp tốt: 1 giờ)', kv='Chỉ pha G5%, không pha NaCl (tủa); không trộn thuốc khác'),
 'aciclovir':   dict(lo='Lọ 250 mg hoặc 500 mg', hn='10 mL nước cất/250 mg (25 mg/mL)', pha='Pha loãng ≤ 7 mg/mL (500 mg trong ≥ 100 mL)', tg='≥ 1 giờ', kv='Không tiêm nhanh (tủa tinh thể ở ống thận)'),
 'remdesivir':  dict(lo='Lọ bột 100 mg', hn='19 mL nước cất', pha='100 hoặc 250 mL NaCl 0,9%', tg='30–120 phút', kv=''),
}
PHA['metro-tc'] = PHA['metronidazole']
