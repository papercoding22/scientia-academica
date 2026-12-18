# IE221 — BT05: hàm — bài tập cơ bản và QLNV không OOP

| | |
|---|---|
| Tên bài | Hàm: Bài #1–#3 và QLNV cơ bản (không dùng OOP) |
| Môn | `IE221` Kỹ thuật lập trình Python |
| Buổi học | ❓ chưa xác nhận — thuộc Chapter 5 (Hàm) |
| **Hạn nộp** | **❓ chưa biết** |
| Tỷ trọng | Thuộc nhóm điểm quá trình |
| Hình thức | ❓ cá nhân hay nhóm chưa xác nhận |
| **File nộp** | `❓ chưa có` — mẫu tên chưa có chỉ dẫn ([IMPORTANT_NOTES mục 4](../../IMPORTANT_NOTES.md)) |
| **Task** | **T041** — trạng thái chỉ xem ở [bảng task học kỳ](../../../../../admin/tasks-2026-2027-S1.md) |
| Nguồn đề | Người dùng xác định BT05 là [Chapter 5, trang 57–62](../../materials/slides/Chapter5.pdf#page=57) |
| Hướng dẫn | [Cách làm và kiểm tra](GUIDE.md) |
| Bài làm | [Lời giải và kết quả chạy](SOLUTION.md) · [Notebook](solution.ipynb) · [mã Python](solution.py) |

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

**Bài #1** ([trang 57](../../materials/slides/Chapter5.pdf#page=57)) — viết 5 hàm:

1. Tính căn bậc `n` của một số thực.
2. Tính bình phương của một số dương.
3. Kiểm tra một số có phải **số chẵn âm**: đúng trả `True`, sai trả `False`.
4. Kiểm tra một số: âm và lẻ → `-1`; dương và chẵn → `1`; còn lại → `0`.
5. Nhập một giá trị thuộc đoạn `[-89, 90]`; sai thì bắt nhập lại.

**Bài #2** ([trang 58](../../materials/slides/Chapter5.pdf#page=58)) — sắp xếp danh sách
`[('Tiền Giang', 63), ('Long An', 62), ('Vĩnh Long', 64), ('Bình Dương', 60)]` tăng dần theo số.

**Bài #3** ([trang 59–60](../../materials/slides/Chapter5.pdf#page=59)) — với dãy `seqA`, viết hàm:

1. Khởi tạo tự động `N` phần tử gồm số nguyên và số thực, cả âm lẫn dương. `N` ngẫu nhiên trong 30–80;
   giá trị ngẫu nhiên trong −79 đến 39; số thực làm tròn 2 chữ số thập phân.
2. Kiểm tra kiểu dữ liệu từng phần tử.
3. Thống kê số lượng phần tử trong `seqA`.
4. Sắp xếp `seqA` thành `seqB` tăng dần.
5. Tính trung bình các phần tử trong `seqA`.
6. Trên `seqB`: `N` chẵn → trung bình hai phần tử giữa; `N` lẻ → phần tử giữa.
7. Tính khoảng cách giữa max và min trong `seqA` hoặc `seqB`.
8. So sánh kết quả câu 5 và câu 6.

Được dùng thư viện/hàm hỗ trợ. **Yêu cầu sinh viên tự thiết kế kiểu dữ liệu lưu kết quả trả về.**

**QLNV cơ bản** ([trang 61–62](../../materials/slides/Chapter5.pdf#page=61)) — quản lý tối đa 300 nhân viên,
2 loại (văn phòng, bán hàng), lưu mã, họ tên, lương cơ bản, lương hằng tháng:
NV văn phòng = lương CB + số ngày làm × 150.000 đ; NV bán hàng = lương CB + số sản phẩm × 18.000 đ.
Chức năng: (1) khởi tạo tự động, chỉ cung cấp `maNV, hoTen, luongCB`; (2) xuất danh sách; (3) tính lương;
(4) tìm theo mã; (5) tìm NV lương hằng tháng cao nhất; (6) tìm NV bán hàng lương thấp nhất.
Hướng dẫn trang 62: **không dùng OOP**; chọn kiểu dữ liệu cho một nhân viên và cho nhiều nhân viên; thiết kế hàm.

Slide không nêu định dạng file nộp, cách tổ chức 4 bài trong file hay giao diện nhập liệu.

> *Nguồn: Chapter5.pdf, trang 57–62. Việc đây là BT05 do người dùng xác định ngày 2026-12-18; chưa đối chiếu LMS.*

---

## Checklist

- [ ] Đối chiếu đề, hạn nộp, mẫu tên file và hình thức nộp trên LMS
- [ ] Ghi comment họ tên + MSSV trong file nộp (quy định BT01, chưa rõ áp dụng cho BT05)
- [x] Bài #1: 5 hàm, có docstring và kiểm tra đầu vào
- [x] Bài #2: sắp xếp theo số
- [x] Bài #3: 8 hàm, mỗi hàm trả kết quả có kiểu dữ liệu tự thiết kế
- [x] QLNV: 6 chức năng, không dùng `class`
- [ ] Nộp đúng hạn

---

## Hướng tiếp cận

Hàm thuần (tham số → `return`), phần in tách riêng; Bài #3 trả `dict`/`list` tự thiết kế; QLNV dùng `list` các `dict`.
Cách làm ở [GUIDE.md](GUIDE.md), lời giải và giả định ở [SOLUTION.md](SOLUTION.md).

---

## Ghi chú trong quá trình làm

| Ngày | Việc đã làm | Vướng ở đâu |
|---|---|---|
| 2026-12-18 | Viết lời giải 4 bài, chạy kiểm tra và trường hợp biên | Chưa chạy trong kernel Jupyter (máy chưa cài) |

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
