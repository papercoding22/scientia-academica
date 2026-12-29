# IE104 — Lab 3 · Phân tích yêu cầu đề bài

| | |
|---|---|
| Đề gốc | [`brief/BTTH 4 PHP_MySQL.pdf`](brief/BTTH%204%20PHP_MySQL.pdf) (8 trang) |
| Dữ liệu mẫu | [`resources/quanlynhansu.sql`](resources/quanlynhansu.sql) |
| Tổng quan bài | [`README.md`](README.md) |
| Ngày phân tích | 2026-12-29 — đọc đề, hình và file SQL; chưa chạy code |

> **Quy ước:** 📄 đề ghi rõ (chữ hoặc hình) · 💡 suy luận của AI, đề không nói · ❓ cần hỏi giảng viên.

---

## Mục lục

- [1. Tóm tắt](#1-tóm-tắt)
- [2. Ràng buộc chung](#2-ràng-buộc-chung)
- [3. Mô hình dữ liệu](#3-mô-hình-dữ-liệu)
- [4. Phần III — Hướng dẫn chung](#4-phần-iii--hướng-dẫn-chung)
- [5. Phần IV — Thực hành](#5-phần-iv--thực-hành)
- [6. Phần V — Bài tập làm thêm](#6-phần-v--bài-tập-làm-thêm)
- [7. Mâu thuẫn và lỗi trong đề](#7-mâu-thuẫn-và-lỗi-trong-đề)
- [8. Điểm cần xác minh](#8-điểm-cần-xác-minh)

---

## 1. Tóm tắt

Xây website quản lý nhân sự gồm **12 bài**, thao tác thêm, đọc, sửa, xoá trên 4 bảng MySQL qua giao diện web.

| Phần | Số bài | Đề cho sẵn | Phải tự làm |
|---|---:|---|---|
| III. Hướng dẫn chung | 4 | Code mẫu gần đủ | Gõ lại, sửa lỗi trong code mẫu |
| IV. Thực hành | 6 | Hình giao diện + yêu cầu | Toàn bộ |
| V. Làm thêm | 2 | Hình giao diện + yêu cầu | Toàn bộ |

| Thao tác | CONGTY | CHINHANH | PHONGBAN | NHANVIEN |
|---|---|---|---|---|
| Thêm | III.1 | IV.2 | IV.3 | IV.4 |
| Liệt kê, tìm | — | III.2, IV.5 | V.1 | III.3, III.4 |
| Sửa | — | V.2 | — | IV.1 |
| Xoá | IV.6 | kéo theo ở IV.6 | kéo theo ở IV.6 | III.4, kéo theo ở IV.6 |

---

## 2. Ràng buộc chung

| Yêu cầu | Nguồn |
|---|---|
| Dùng HTML, jQuery, PHP và MySQL | 📄 trang 1 |
| Database tên `quanlynhansu` | 📄 trang 1 |
| Kết nối bằng MySQLi hướng đối tượng, tách ra file `connect.php` | 📄 trang 2 |
| Hiển thị đúng tiếng Việt (`set_charset`) | 📄 trang 2 |
| Danh sách công ty, chi nhánh, phòng ban trong ô chọn phải đọc từ CSDL, không viết cứng | 📄 IV.2–IV.6, V.1–V.2 |
| Thư mục bài làm tên `Tên sinh viên_Mã số sinh viên` | [`brief/notes.md`](brief/notes.md) |

Đề bắt buộc jQuery nhưng **không code mẫu nào dùng tới**. 💡 Chỗ hợp lý để dùng: xoá dòng không tải lại trang (III.4),
lọc phòng ban theo chi nhánh (IV.4), nạp thông tin chi nhánh vào form (V.2).

---

## 3. Mô hình dữ liệu

```
CONGTY ──1:n── CHINHANH ──1:n── PHONGBAN ──1:n── NHANVIEN
MaCongTy (PK)  MaChiNhanh (PK)  MaPhong (PK)     MaNhanVien (PK)
TenCongTy      TenChiNhanh      TenPhong         TenNhanVien
DiaChi         DiaChi           MaChiNhanh (FK)  LuongThang
               MaCongTy (FK)                     GioiTinh (1 = nam, 0 = nữ)
                                                 MaPhong (FK)
```

Hệ quả từ file SQL:

- **Thứ tự thêm:** công ty → chi nhánh → phòng ban → nhân viên. **Thứ tự xoá:** ngược lại, vì khoá ngoại
  không có `ON DELETE CASCADE`.
- Mọi cột chuỗi là `varchar(40)`; mã do người dùng tự nhập nên có thể trùng khoá chính.
- `NHANVIEN` chỉ lưu `MaPhong`. Ô "Tên chi nhánh" ở IV.4 không được lưu trực tiếp.

| Dữ liệu mẫu | Nội dung |
|---|---|
| 4 công ty | `CT01`, `CT02`, `CT03`, `CT20` |
| 5 chi nhánh | `CN01`, `CN02`, `CN03`, `CN05` thuộc `CT01`; `CT10` thuộc `CT03` |
| 1 phòng ban | `MP01` thuộc `CN01` |
| 3 nhân viên | `NV01`, `NV02`, `NV03`, đều thuộc `MP01` |

Chỉ có một phòng ban, nên cần thêm dữ liệu qua IV.3 trước khi thử IV.4 và V.1.

---

## 4. Phần III — Hướng dẫn chung

| Bài | Đầu vào | Xử lý | Đầu ra | Kiểm tra với dữ liệu mẫu |
|---|---|---|---|---|
| **III.1** Thêm công ty | Mã, tên, địa chỉ | `INSERT` vào `CONGTY`; Reset làm mới các ô | "Thêm thành công" / "Thêm không thành công" | Thêm `CT05` được; thêm lại `CT01` phải báo không thành công |
| **III.2** Chi nhánh của `CT01` | Không có, mã cố định | `SELECT` theo `MaCongTy` | Bảng STT, Mã chi nhánh, Tên chi nhánh | Ra **4 dòng**; hình trong đề chỉ có 2 vì dữ liệu khác |
| **III.3** Tìm nhân viên | Chuỗi cần tìm | Tìm tên **chứa** chuỗi | Mã và tên, hoặc "Tìm không thấy" | `nguyễn xuân tùng` → `NV01`; `Nguyễn Xuân` khớp cả 3 người |
| **III.4** Xoá nhân viên | Bấm link "Xóa" ở một dòng | `DELETE` theo `MaNhanVien` | Dòng biến mất trên trang **và** trong CSDL | Xoá `NV03` → còn 2 dòng, tải lại trang vẫn còn 2 |

**Điểm dễ bỏ sót**

- **III.3:** code mẫu chỉ in dòng đầu tiên. 💡 Tên khớp nhiều người thì nên in hết.
- **III.4:** code mẫu chuyển sang `xoanhanvien.php` rồi chỉ in thông báo. Yêu cầu "xóa dòng tương ứng trên trang web"
  cần thêm bước quay lại danh sách, hoặc dùng jQuery Ajax để gỡ dòng.

---

## 5. Phần IV — Thực hành

| Bài | Đầu vào | Xử lý | Kiểm tra với dữ liệu mẫu |
|---|---|---|---|
| **IV.1** Xem và cập nhật nhân viên | Link "View" cạnh "Xóa" ở III.4 → form: mã, tên, lương, giới tính (checkbox), mã phòng ban (ô chọn) | Nạp sẵn dữ liệu cũ; "Cập nhật" → `UPDATE`, **không cho sửa mã** | View `NV03`: checkbox không tích, phòng `MP01`; sửa lương rồi mở lại thấy giá trị mới |
| **IV.2** Thêm chi nhánh | Mã, tên, địa chỉ, công ty (ô chọn theo tên) | `INSERT` vào `CHINHANH`, lưu `MaCongTy` | Ô chọn có 4 công ty |
| **IV.3** Thêm phòng ban | Mã, tên, chi nhánh (ô chọn theo tên) | `INSERT` vào `PHONGBAN`, lưu `MaChiNhanh` | Ô chọn có 5 chi nhánh |
| **IV.4** Thêm nhân viên | Chi nhánh, phòng ban (ô chọn), mã, tên, lương, giới tính (checkbox) | `INSERT` vào `NHANVIEN`; tích = nam, không tích = nữ | Thêm một nam, một nữ → `GioiTinh` là 1 và 0 |
| **IV.5** Liệt kê chi nhánh | Công ty (ô chọn), nút "Liệt kê" | `SELECT` theo công ty đã chọn; bảng STT, Tên chi nhánh | `CNTT1` → 4 dòng; `Điện máy Sài Gòn` → không có dòng nào |
| **IV.6** Xoá công ty | Công ty (ô chọn), nút "Xóa" | Xoá công ty và **mọi** dữ liệu liên quan | Xoá `CNTT1` → mất thêm 4 chi nhánh, 1 phòng ban, 3 nhân viên; chi nhánh của `CT03` còn nguyên |

IV.2, IV.3 và IV.4 có thêm nút Reset theo hình 📄.

**Điểm dễ bỏ sót**

- **IV.1:** ô mã nên dùng `readonly`; ô `disabled` không được gửi lên khi submit.
- **IV.1, IV.4:** checkbox không tích thì trình duyệt không gửi gì, phải kiểm tra bằng `isset`.
- **IV.2, IV.3:** ô chọn hiển thị **tên** nhưng `value` phải là **mã**, vì tên không phải khoá.
- **IV.4:** 💡 ô phòng ban nên chỉ hiện phòng của chi nhánh đang chọn; đề không ghi rõ điều này.
- **IV.6:** 💡 nên đặt bốn lệnh xoá trong một transaction, để lỗi giữa chừng không làm mất dữ liệu nửa vời.
  Thử xong phải import lại file SQL.

---

## 6. Phần V — Bài tập làm thêm

| Bài | Đầu vào | Xử lý | Kiểm tra với dữ liệu mẫu |
|---|---|---|---|
| **V.1** Liệt kê phòng ban | Công ty và chi nhánh (2 ô chọn), nút "Liệt kê" | **Kiểm tra chi nhánh thuộc công ty** rồi mới liệt kê; bảng STT, Tên phòng ban | `CNTT1` + `CN01` → `Kỹ thuật`; `Chứng khoáng` + `CN01` → không liệt kê |
| **V.2** Sửa chi nhánh | Chọn chi nhánh → form: mã (bị khoá), tên mới, địa chỉ, công ty (ô chọn) | `UPDATE` theo `MaChiNhanh`; được đổi cả công ty | Sửa địa chỉ `CN03`, chọn lại thấy giá trị mới |

- **V.1:** đề không nói hiển thị gì khi chi nhánh không thuộc công ty. 💡 Nên báo rõ, phân biệt với trường hợp
  chi nhánh đúng nhưng chưa có phòng ban.
- **V.2:** đề không nói form được nạp lúc nào. 💡 Nạp ngay khi đổi ô chọn, bằng jQuery.

---

## 7. Mâu thuẫn và lỗi trong đề

| # | Chỗ | Đề ghi | Vấn đề | Cách xử lý đề xuất |
|---|---|---|---|---|
| 1 | Trang 1, 2 | Sơ đồ và `connect.php` dùng `quanlynhanvien` | Phần chữ và file SQL dùng `quanlynhansu` | Dùng `quanlynhansu` |
| 2 | III.1 | `<input tyle="Reset">` | Gõ nhầm, nút thành ô nhập chữ | `type="reset"` |
| 3 | III.1 | `type="input"` | Không phải kiểu hợp lệ, trình duyệt tự coi là `text` | `type="text"` |
| 4 | III.1 | Kiểm tra lỗi kết nối bằng `$connect->errno` | Thuộc tính đúng là `connect_errno` | Sửa theo dòng 5 |
| 5 | III.1, III.4 | Báo lỗi trong nhánh `else` | Từ PHP 8.1, MySQLi mặc định ném exception khi lỗi, nên trùng mã sẽ dừng trang thay vì vào `else` | Dùng `try/catch` |
| 6 | III.3 | Yêu cầu "chứa chuỗi" | Code mẫu và phần hướng dẫn so sánh `=`; với dữ liệu mẫu, `nguyễn xuân tùng` sẽ không ra `Nguyễn Xuân Tùng 22` | `LIKE '%…%'` |
| 7 | III.4 | Tiêu đề cột "STT", "Mã chi nhánh" | Dữ liệu bên dưới là mã và tên nhân viên | Đổi thành "Mã nhân viên", "Tên nhân viên" |
| 8 | III.4 | "xóa nhân viên theo tên" | Code xoá theo mã | Xoá theo mã |
| 9 | Toàn bộ | Ghép `$_GET` thẳng vào SQL | SQL injection; tên có dấu `'` cũng làm hỏng câu lệnh | Prepared statement |
| 10 | III.1, III.4 | Thêm và xoá bằng `GET` | Tải lại trang là gửi lại lệnh | 💡 Dùng `POST` cho thao tác ghi |

Dòng 9 và 10 vẫn chạy được nếu làm y như mẫu; đây là đề xuất cải thiện, không phải yêu cầu của đề.

---

## 8. Điểm cần xác minh

> ❓ **CẦN XÁC MINH** với giảng viên hoặc trên Elearning:

1. Hạn nộp và nơi nộp.
2. Phần nào bắt buộc: cả III, IV, V hay chỉ IV?
3. Nộp những gì: chỉ code PHP, hay kèm file SQL và ảnh chụp? Nén `.zip` hay `.rar`?
4. Có cần `index` liên kết tới các bài như lab 2 không?
5. Giao diện phải giống hình (nền hồng, tiêu đề xanh nhạt) hay được dùng Bootstrap như lab 2?
6. Đề ghi môn "Phát triển ứng dụng Web" và "Buổi thực hành số 4", không phải tên môn IE104. Đây có đúng là đề được giao không?

Đề **không có tiêu chí chấm điểm**; các phép kiểm tra ở mục 4–6 do AI suy ra từ yêu cầu và dữ liệu mẫu.
