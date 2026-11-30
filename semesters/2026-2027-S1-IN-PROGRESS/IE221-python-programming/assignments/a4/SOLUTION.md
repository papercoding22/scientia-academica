# IE221 — BT04 · Lời giải

| | |
|---|---|
| Đề bài | [BT04 · T037](README.md) · [Chapter 7, trang 28–29](../../materials/slides/Chapter7.pdf#page=28) |
| Hạn | **2026-11-30 20:00**, giờ Việt Nam |
| Bài làm | [Notebook](solution.ipynb) · [mã Python tương ứng](solution.py) |
| Bản nộp | Notebook có thông tin cá nhân trong `submission/` trên máy, không theo dõi bằng Git |
| Trạng thái | Đã chạy kiểm tra trong kernel Jupyter; chưa xác nhận nộp LMS |

---

## Cách giải

1. Nhập số vé và 6 số cho mỗi vé; kiểm tra số nguyên, phạm vi 1–45 và không trùng trong cùng vé. Nếu sai thì yêu cầu nhập lại.
2. Dùng `random.sample(range(1, 46), 6)` để xổ **một dãy chung**, mỗi số chỉ xuất hiện một lần. Danh sách vé giữ riêng từng vé nên hai vé giống nhau vẫn được tính hai lần.
3. Với mỗi vé, `len(set(ve) & set(day_trung))` đếm số trùng không phụ thuộc thứ tự. Tra bảng thưởng của slide rồi cộng thưởng từng vé. Giá mua là **10.000 đồng/vé**.

**Giả định:** Slide chỉ quy định giải cho 3–6 số trùng; bài làm quy ước dưới 3 số nhận 0 đồng. Chương trình yêu cầu mua ít nhất một vé; slide không nêu trường hợp mua 0 vé. Tổng tiền mua vé được hiển thị thêm, không trừ vào tổng tiền thưởng.

## Chạy và kiểm tra

1. Mở notebook trong VS Code hoặc Jupyter, chọn kernel Python 3, rồi chạy cell code. Nếu dùng VS Code, có thể chọn Python của môi trường `.venv` đã chuẩn bị cho BT01.
2. Nhập số vé khi được hỏi. Mỗi vé nhập 6 số nguyên **cách nhau bằng dấu cách**, ví dụ `10 18 26 33 39 44`.
3. Xem dãy xổ, kết quả từng vé, tổng tiền mua và tổng tiền thưởng. Kết quả mỗi lần chạy có thể khác vì dãy xổ ngẫu nhiên.

Đã chạy notebook trong kernel Jupyter với dữ liệu nhập qua stdin. Trong phép thử cố định dãy xổ `10-19-22-39-40-44`, hai vé `10-18-26-33-39-44` đều trùng 3 số: tổng thưởng **60.000 đồng**, tổng tiền mua **20.000 đồng**. Việc cố định dãy chỉ dùng trong kiểm tra; notebook nộp vẫn xổ ngẫu nhiên.

Đã kiểm tra các mức trùng 0–6 và số tiền tương ứng, dữ liệu sai được yêu cầu nhập lại, biên 1/45 và 100 mẫu từ `random.sample` có 6 số khác nhau trong 1–45. Notebook đã được kiểm tra cấu trúc; chưa kiểm tra chạy bằng giao diện VS Code hay LMS.

## Bạn cần thao tác trên máy

- [ ] Mở bản notebook trong `submission/`, chạy thử một lượt và đọc lại code. Thầy từng nhấn mạnh cần hiểu code AI tạo ([L01, 52:49–53:08](../../lectures/_raw/L01.txt)).
- [ ] Kiểm tra LMS có quy định tên file hoặc thông tin cá nhân riêng cho BT04 không. Tên bản nộp hiện theo mẫu dự phòng của repo, **chưa xác nhận là mẫu giảng viên yêu cầu**.
- [ ] Upload notebook vào đúng BT04 trước hạn và kiểm tra LMS xác nhận đã nộp. Chưa thực hiện upload.
