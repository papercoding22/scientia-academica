# IE221 — BT04 · Hướng dẫn cách làm

| | |
|---|---|
| Bài tập | [BT04 · T037](README.md) |
| Buổi giao | ❓ chưa xác nhận |
| Hạn nộp | **2026-11-30 20:00**, giờ Việt Nam |
| Ước lượng | Khoảng **15–25 phút** để viết và kiểm tra với Python quen thuộc; thời gian nộp tùy LMS |

---

## Mục lục

- [Đề yêu cầu gì](#đề-yêu-cầu-gì)
- [Kiến thức cần có](#kiến-thức-cần-có)
- [Cách làm](#cách-làm)
- [Kiểm tra kết quả](#kiểm-tra-kết-quả)
- [Checklist trước khi nộp](#checklist-trước-khi-nộp)

---

## Đề yêu cầu gì

**Đề hỏi:** Mô phỏng một lần xổ 6/45, dò từng vé người mua và thống kê tổng tiền thưởng.

**Đầu ra:** Một chương trình nhận nhiều vé, tạo một dãy trúng thưởng, cho biết kết quả từng vé và tổng tiền nhận được. Slide có ví dụ in tiền thưởng; giao diện và định dạng file nộp BT04 chưa được xác nhận.

**Công cụ:** Python 3 với thư viện chuẩn `random`; chạy file `.py` bằng `python3 <tên-file>.py` hoặc dùng notebook nếu LMS cho phép.

**Nguồn:** [Chapter 7, trang 28–29](../../materials/slides/Chapter7.pdf#page=28). Tên BT04 và hạn do người dùng cung cấp; chưa đối chiếu LMS.

## Kiến thức cần có

| Cần biết | Dùng để làm gì |
|---|---|
| `random.sample` | Chọn 6 số khác nhau trong dải 1–45 |
| `set` và phép giao `&` | Đếm số trùng, không phụ thuộc thứ tự |
| `try` / `except ValueError` | Xử lý người dùng nhập chữ khi cần số; [Chapter 7, trang 10–13](../../materials/slides/Chapter7.pdf#page=10) |
| `dict` | Ánh xạ số trùng sang tiền thưởng |

**Trực giác:** Đếm các số xuất hiện trên cả hai dãy. Giống như so hai danh sách mã vé và đếm những mã có trong cả hai danh sách.

Ví dụ vé `10-18-26-33-39-44` và dãy xổ `10-19-22-39-40-44` có chung `10`, `39`, `44` → **3 số**. Về hình thức, số trùng là kích thước của giao hai tập hợp: `len(set(vé) & set(dãy_xổ))`. Thử riêng:

```python
ticket = [10, 18, 26, 33, 39, 44]
draw = [10, 19, 22, 39, 40, 44]
print(len(set(ticket) & set(draw)))  # 3
```

## Cách làm

**Các bước:**

1. **Nhập vé:** Nhập số lượng vé `n`, rồi nhận 6 số cho từng vé. Kiểm tra mỗi vé có đúng 6 số nguyên, mỗi số nằm trong `1..45`, và không số nào lặp trong cùng vé. Nếu sai, báo lỗi và nhập lại vé đó. Có thể chọn quy ước `n >= 1`; slide chưa nêu xử lý `n = 0`.
2. **Xổ một lần:** Tạo một dãy chung cho tất cả vé bằng `random.sample(range(1, 46), 6)`. `46` là cận trên bị loại; `sample` tránh trùng số. Sắp xếp khi in nếu muốn dễ nhìn, nhưng thứ tự không ảnh hưởng kết quả.
3. **Dò từng vé:** Tính số trùng bằng giao hai `set`. Tra bảng thưởng: `3 → 30.000`, `4 → 300.000`, `5 → 10.000.000`, `6 → 10.000.000.000` đồng. Đề không nói dưới 3 số: có thể tạm quy ước 0 đồng và ghi rõ giả định này khi cần.
4. **Thống kê:** Cộng tiền thưởng của **từng vé**, kể cả hai vé có cùng dãy số. In dãy xổ, số trùng và thưởng từng vé, rồi in tổng tiền thưởng. Tổng giá mua là `n × 10.000` đồng nếu muốn hiển thị thêm; slide không yêu cầu tính lãi/lỗ.
5. **Xử lý nhập sai:** Bắt `ValueError` khi chuyển chữ sang số; kiểm tra riêng số lượng, phạm vi và số trùng. Chỉ dùng `try`/`except` ở phần có thể phát sinh lỗi, không che mọi lỗi bằng `except:` trống.

**Thế nào là đủ:** Slide yêu cầu đúng 6 số hợp lệ mỗi vé và mỗi lần xổ, cho phép nhiều vé trùng nhau, áp đúng 4 mức thưởng và thống kê tiền nhận được. Đây là checklist đối chiếu đề, **không phải rubric chấm điểm đã công bố**. Chưa có transcript buổi giao BT04 trong repo để xác nhận tiêu chí bổ sung.

**Bẫy thường gặp:** Dùng `range(1, 45)` sẽ bỏ số 45; dùng `random.randint` 6 lần mà không kiểm tra sẽ có thể trùng số; biến toàn bộ vé thành một `set` sẽ làm mất vé trùng; tính từng vé với dãy xổ khác nhau sẽ sai mô hình một lần xổ.

## Kiểm tra kết quả

Để kiểm tra có thể lặp lại, tạm cố định dãy xổ `10-19-22-39-40-44`, rồi trả lại random khi chạy chính thức. Các kết quả dưới đây là **kỳ vọng**, chưa phải kết quả chạy chương trình:

| Vé thử | Số trùng | Tiền thưởng kỳ vọng |
|---|---:|---:|
| `1-2-3-4-5-6` | 0 | 0 đồng theo giả định trên |
| `10-1-2-3-4-5` | 1 | 0 đồng theo giả định trên |
| `10-19-1-2-3-4` | 2 | 0 đồng theo giả định trên |
| `10-18-26-33-39-44` | 3 | 30.000 đồng |
| `10-19-22-39-1-2` | 4 | 300.000 đồng |
| `10-19-22-39-40-1` | 5 | 10.000.000 đồng |
| `44-40-39-22-19-10` | 6 | 10.000.000.000 đồng |

Thử thêm **2 vé giống nhau** `10-18-26-33-39-44`: mỗi vé thưởng 30.000 đồng, tổng **60.000 đồng**. Kiểm tra nhập chữ, thiếu số, lặp số trong vé, số `0` và `46`; chương trình cần thông báo và cho nhập lại. Xác minh cả `1` và `45` được chấp nhận.

## Checklist trước khi nộp

- [ ] Chạy chương trình và đối chiếu các tình huống ở bảng trên.
- [ ] Đối chiếu BT04 trên LMS: cá nhân/nhóm, định dạng và tên file; các mục này chưa có nguồn xác nhận.
- [ ] Với **BT01**, giảng viên cho nộp code Python hoặc notebook và yêu cầu comment họ tên, MSSV ([L01, 53:27–53:32 và 56:03–56:21](../../lectures/_raw/L01.txt)); kiểm tra LMS xem BT04 có yêu cầu tương tự không.
- [ ] Tự giải thích được cách đếm số trùng và cộng thưởng. Giảng viên nhấn mạnh cần đọc, hiểu code AI tạo ([L01, 52:49–53:08](../../lectures/_raw/L01.txt)); chưa có rubric riêng BT04.
- [ ] Tải file lên đúng bài trên LMS trước **20:00** và kiểm tra trạng thái nộp.
