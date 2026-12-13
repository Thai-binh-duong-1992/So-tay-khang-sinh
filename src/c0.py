# -*- coding: utf-8 -*-
# Khung sổ tay kháng sinh. Mỗi trang: (phần, id, tiêu đề, html)
# [[KEY]] hoặc [[KEY1,KEY2]] = tài liệu tham khảo; {{id}} = "trang N" có link.
SECS = {
 'M': ('Mở đầu', 'navy2'),
 'A': ('Nguyên tắc dùng kháng sinh', 'B'),
 'B': ('Hội chứng nhiễm khuẩn thường gặp', 'D'),
 'C': ('Tim mạch can thiệp & mạch máu', 'A'),
 'D': ('Bệnh thận mạn & lọc máu chu kỳ', 'C'),
 'E': ('Công cụ & phụ lục', 'F'),
}
P = []
def page(sec, id, title, html):
    P.append(dict(sec=sec, id=id, title=title, html=html))
