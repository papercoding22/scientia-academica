# IE104 — Bài thực hành 3 (đề ghi "Buổi thực hành số 4")

| | |
|---|---|
| Tên bài | Kết nối CSDL MySQL bằng PHP: thêm, xoá, sửa, truy vấn qua giao diện Web |
| Môn | `IE104` Internet và công nghệ Web |
| Buổi học | ❓ |
| **Hạn nộp** | **❓ chưa biết** |
| Tỷ trọng | ❓ |
| **File nộp** | Thư mục [`Nguyễn Quốc Trung_25730081/`](Nguyễn%20Quốc%20Trung_25730081/) (tên theo [`brief/notes.md`](brief/notes.md)) — định dạng nén ❓ |
| **Task** | Chưa có ID — người dùng chọn chưa thêm vào [`admin/tasks-2026-2027-S1.md`](../../../../../admin/tasks-2026-2027-S1.md) (2026-12-29) |

> 📌 **Về số bài:** đề PDF ghi "BUỔI THỰC HÀNH SỐ 4" và tên file là `BTTH 4`; thư mục giữ tên `lab3`
> theo quyết định của người dùng ngày 2026-12-29.

---

## Mục lục

- [Yêu cầu đề bài](#yêu-cầu-đề-bài)
- [Checklist](#checklist)
- [Hướng tiếp cận](#hướng-tiếp-cận)
- [Ghi chú trong quá trình làm](#ghi-chú-trong-quá-trình-làm)
- [Sau khi có điểm](#sau-khi-có-điểm)
- [Thư mục](#thư-mục)

---

## Yêu cầu đề bài

Đề bài gốc: [`brief/BTTH 4 PHP_MySQL.pdf`](brief/BTTH%204%20PHP_MySQL.pdf) (8 trang, có hình giao diện mẫu).
Phân tích chi tiết từng bài, lỗi trong đề và điểm cần hỏi: [`requirements-analysis.md`](requirements-analysis.md).

Website quản lý nhân sự, database `quanlynhansu`, dùng HTML, jQuery, PHP và MySQL.

```
CONGTY 1──n CHINHANH 1──n PHONGBAN 1──n NHANVIEN
```

**III. Hướng dẫn chung** (đề có code mẫu, trang 1–5)

| Bài | Yêu cầu chính |
|---|---|
| 1 | Thêm công ty; nút Reset làm mới các ô nhập |
| 2 | Liệt kê chi nhánh của công ty `CT01` ra bảng |
| 3 | Tìm nhân viên có tên chứa chuỗi nhập vào |
| 4 | Liệt kê nhân viên, link "Xóa" xoá nhân viên trong CSDL |

**IV. Thực hành** (trang 6–7)

| Bài | Yêu cầu chính |
|---|---|
| 1 | Thêm link View vào bài III.4 → form thông tin nhân viên, "Cập nhật" vào CSDL; không cho sửa mã nhân viên |
| 2 | Thêm chi nhánh cho một công ty (tên công ty lấy từ CSDL) |
| 3 | Thêm phòng ban cho một chi nhánh (tên chi nhánh lấy từ CSDL) |
| 4 | Thêm nhân viên cho phòng ban; ô giới tính được chọn = nam, ngược lại = nữ |
| 5 | Chọn công ty → liệt kê các chi nhánh |
| 6 | Xoá công ty cùng toàn bộ dữ liệu liên quan |

**V. Bài tập làm thêm** (trang 8)

| Bài | Yêu cầu chính |
|---|---|
| 1 | Liệt kê phòng ban của chi nhánh, có kiểm tra chi nhánh thuộc công ty đã chọn |
| 2 | Sửa thông tin một chi nhánh |

> ❓ **CẦN XÁC MINH:** hạn nộp, buổi giao bài, phần nào bắt buộc nộp (III, IV, V), định dạng nén.

---

## Checklist

- [ ] Đọc kỹ đề, xác định đúng yêu cầu
- [ ] Tạo database `quanlynhansu`, import [`resources/quanlynhansu.sql`](resources/quanlynhansu.sql)
- [x] Phần III — 4 bài
- [x] Phần IV — 6 bài
- [x] Phần V — 2 bài làm thêm
- [x] Chạy lại cả 12 bài bằng PHP Homebrew và MySQL 8.4
- [ ] Chạy thử trên XAMPP (tuỳ chọn)
- [x] Đặt tên thư mục nộp `Tên sinh viên_Mã số sinh viên`
- [ ] Kiểm tra lại trước khi nộp
- [ ] Nộp đúng hạn

---

## Hướng tiếp cận

Kế hoạch, cách chạy và kết quả thử: [`PLAN.md`](PLAN.md).

**Chỗ cần để ý trong đề và file SQL** (AI đối chiếu ngày 2026-12-29):

- Code mẫu `connect.php` nối tới `quanlynhanvien`, trong khi đề và file SQL đều dùng `quanlynhansu` → sửa tên database.
- File SQL không có lệnh `CREATE DATABASE` → phải tạo database trước khi import.
- Nút Reset trong code mẫu gõ nhầm `tyle="Reset"` → phải là `type="reset"`.
- Bài III.3 yêu cầu tên **chứa** chuỗi, nhưng code mẫu so sánh bằng `=` → cần `LIKE '%…%'`.
- Khoá ngoại trong file SQL không có `ON DELETE CASCADE` → bài IV.6 phải xoá theo thứ tự
  nhân viên → phòng ban → chi nhánh → công ty, nên đặt trong một transaction.
- Code mẫu ghép thẳng `$_GET` vào câu SQL → dễ bị SQL injection; prepared statement an toàn hơn.

---

## Ghi chú trong quá trình làm

| Ngày | Việc đã làm | Vướng ở đâu |
|---|---|---|
| 2026-12-29 | Viết đủ 12 bài, thử đạt trên PHP 8.6 và MySQL 8.4 | Chưa thử trên XAMPP |

---

## Sau khi có điểm

| | |
|---|---|
| Điểm | ❓ |
| Nhận xét của giảng viên | |
| Sai ở đâu, vì sao | |

---

## Thư mục

| | |
|---|---|
| [`brief/`](brief/) | Đề bài gốc và lời dặn đặt tên thư mục nộp — **chỉ đọc** |
| [`resources/`](resources/) | `quanlynhansu.sql`: cấu trúc bảng và dữ liệu mẫu |
| [`images/`](images/) | Ảnh chụp quá trình làm bài |
