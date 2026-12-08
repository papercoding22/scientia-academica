# IE104 — Bài thực hành 2

| | |
|---|---|
| Tên bài | Lập trình web với Javascript và JQuery |
| Môn | `IE104` Internet và công nghệ Web |
| Buổi học | ❓ |
| **Hạn nộp** | **❓ chưa biết** |
| Tỷ trọng | Thuộc nhóm điểm quá trình |
| **File nộp** | Thư mục [`Nguyễn Quốc Trung - 25730081/`](Nguyễn%20Quốc%20Trung%20-%2025730081/) (nén lại khi nộp Elearning — định dạng nén ❓) |
| Trạng thái | 🔄 đã có bản làm đủ 10 câu, chưa nộp |

> ✅ Đã ghi vào [`admin/tasks-2026-2027-S1.md`](../../../../../admin/tasks-2026-2027-S1.md) — hạn nộp còn ❓.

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

Đề bài gốc: [`brief/BTTH2_Javascript_JQuery.pdf`](brief/BTTH2_Javascript_JQuery.pdf) (9 trang).
Mục tiêu: dùng Javascript và jQuery để xây dựng trang web.

**Yêu cầu nộp** (người dùng cung cấp ngày 2026-12-08):

1. Thư mục nộp Elearning đặt tên `Tên Sinh Viên - Mã Số Sinh Viên`, chứa các file bài tập.
2. Có `index.html` link tới các file bài tập.
3. Dùng JavaScript và jQuery; được dùng Bootstrap cho giao diện.

**III. Thực hành tại lớp**

| Câu | Yêu cầu chính | File |
|---|---|---|
| 1 | Form tính lương tháng = Lương × Hệ số (JS) | `cau1.html` |
| 2 | Thực đơn chọn nhiều thức ăn/nước uống + thời điểm; "Tính tiền" in bảng món và tổng, ban đêm +10% | `cau2.html` |
| 3 | Nhà hàng 3 bàn: ngày giờ hệ thống, chọn bàn + món → thêm dòng (SL, Tiền), Xóa dòng, In hóa đơn ra trang khác | `cau3.html` → `cau3-hoa-don.html` |
| 4 | Mua vé phim: giá vé = giá suất chiếu × hệ số phòng, chọn nhiều ghế, in vé ra trang khác | `cau4.html` → `cau4-thong-tin-ve.html` |
| 5 | Giỏ hàng nền `#FFEDCA`: sửa SL/đơn giá tự tính thành tiền, tổng tiền, Xóa dòng | `cau5.html` |
| 6 | Đăng ký tour nền `#FFDD99`: trẻ em = ½ giá tour, in thông tin ra trang khác | `cau6.html` → `cau6-thong-tin-dang-ky.html` |
| 7 | Đăng ký CV nền `#FFACCA`: thêm kỹ năng, thanh mức độ 0–100 bước 10, hiển thị trang CV | `cau7.html` → `cau7-cv.html` |

**IV. Bài tập làm thêm**

| Câu | Yêu cầu chính | File |
|---|---|---|
| 1 | Máy tính cơ bản: 2 dòng hiển thị, nút `<button>`, CE, Del | `lam-them-1.html` |
| 2 | Slideshow 8–10 ảnh, hiện 5, tự trượt phải → trái, mũi tên dịch 1 ảnh | `lam-them-2.html` |
| 3 | To-do list: thêm, click đánh dấu hoàn thành, X để xóa | `lam-them-3.html` |

> ❓ **CẦN XÁC MINH:** hạn nộp, buổi giao bài, có bắt buộc làm phần IV không, và định dạng nén
> (.zip/.rar) khi nộp Elearning. Chưa có transcript buổi nào nhắc tới bài này.

---

## Checklist

- [ ] Đọc kỹ đề, xác định đúng yêu cầu
- [x] Làm đủ 7 câu tại lớp + 3 câu làm thêm, có `index.html` link tới tất cả
- [x] Chạy thử từng trang bằng Chrome headless — số liệu khớp ví dụ trong đề
- [ ] Tự mở `index.html` bằng Chrome, bấm thử từng câu
- [ ] Hỏi/kiểm tra hạn nộp và định dạng nén trên Elearning
- [ ] Nén thư mục `Nguyễn Quốc Trung - 25730081/` rồi nộp
- [ ] Kiểm tra lại trước khi nộp
- [ ] Nộp đúng hạn

---

## Hướng tiếp cận

Người dùng yêu cầu AI làm hoàn chỉnh (2026-12-08), code viết đơn giản, rõ ràng, có chú thích tiếng Việt.

- **Thư viện để sẵn trong `lib/`** (jQuery 3.7.1, Bootstrap 5.3.3) → mở file trực tiếp, không cần Internet.
- **Hàm dùng chung** ở `js/common.js`: định dạng tiền `109.000`, ngày giờ `Thứ 2, 06/07/2020, 11:00`, lưu/đọc dữ liệu.
- **"In ra trang web khác"** (câu 3, 4, 6, 7): trang form lưu object vào `localStorage` (dạng JSON) rồi
  `window.open()` trang kết quả; trang kết quả đọc lại và hiển thị. Đây là cách đơn giản nhất khi chưa có server.
- **Phần tử thêm động** (nút Xóa, thanh mức độ, công việc mới) dùng `$(document).on("click", ".class", …)`
  vì chúng chưa tồn tại lúc trang tải.
- **Câu 3:** ô Món ăn có dòng `-- Chọn món --` và tự quay về sau mỗi lần chọn — nếu không, chọn lại
  cùng một món sẽ không phát sinh sự kiện `change`.
- **Tự thêm ngoài hình mẫu:** câu 4 thêm ô *Khách hàng* (trang vé cần, form mẫu không có);
  câu 6 đặt tên nhân viên cố định trong code (form mẫu không có ô này); slideshow dùng 10 ảnh SVG tự tạo ở `images/`.

---

## Ghi chú trong quá trình làm

| Ngày | Việc đã làm | Vướng ở đâu |
|---|---|---|
| | | |

Ảnh thực hành: [`images/`](images/) — đặt tên tiếng Anh mô tả (`step3-ping-result.png`)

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
| [`brief/`](brief/) | Đề bài gốc từ giảng viên — **chỉ đọc** |
| [`resources/`](resources/) | Tài liệu tham khảo |
| [`images/`](images/) | Ảnh chụp quá trình làm bài |
