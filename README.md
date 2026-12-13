# Sổ tay sử dụng kháng sinh

Sổ tay cho bác sĩ: phác đồ kinh nghiệm theo hội chứng, nhiễm khuẩn liên quan tim mạch can thiệp và mạch máu, chỉnh liều ở bệnh thận mạn chưa lọc máu và lọc máu chu kỳ, kèm công cụ tính lộ trình kháng sinh trên bản web.

- Bản web (GitHub Pages): https://thai-binh-duong-1992.github.io/So-tay-khang-sinh/
- Bản PDF A5: `so-tay-khang-sinh.pdf`

## Dựng lại

```
cd src
python3 export.py && node test_engine.js   # dữ liệu cho công cụ tính + kiểm thử
python3 build.py && node pdf.js            # PDF A5, kiểm tràn trang
python3 web.py                             # bản web vào src/web/
cp web/* web/.nojekyll ..                  # chép ra gốc kho
```

Mỗi lần cập nhật: tăng `CACHE` trong `web.py`, dựng lại cả PDF và web, đẩy cùng một commit.

## Cấu trúc nguồn

- `data.py`: liều 46 thuốc theo mức CrCl và lọc máu chu kỳ, tương tác với thuốc tim mạch (nguồn duy nhất cho bảng PDF và công cụ web).
- `syn.py`: 22 phác đồ kinh nghiệm theo hội chứng.
- `engine.js`: tính CrCl Cockcroft-Gault, eGFR CKD-EPI 2021, chọn thuốc, tính liều; `test_engine.js` kiểm thử.
- `pages.py`: các trang viết tay; `refs.py`: tài liệu tham khảo (DOI đối chiếu PubMed).

Công cụ hỗ trợ quyết định, không thay thế đánh giá lâm sàng, kháng sinh đồ và phác đồ bệnh viện.
