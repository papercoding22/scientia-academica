# IE221 — BT08: quản lý nhân viên bằng OOP

| | |
|---|---|
| Tên bài | Quản lý nhân viên bằng OOP (đóng gói, kế thừa, đa hình, trừu tượng) |
| Môn | `IE221` Kỹ thuật lập trình Python |
| Buổi học | ❓ chưa xác nhận — thuộc Chapter 8 (OOP) |
| **Hạn nộp** | **2026-12-21 23:00** (Thứ Hai), giờ Việt Nam — người dùng cung cấp ngày 2026-12-18 |
| Tỷ trọng | Thuộc nhóm điểm quá trình |
| Hình thức | ❓ cá nhân hay nhóm chưa xác nhận |
| **File nộp** | `❓ chưa có` — mẫu tên chưa có chỉ dẫn ([IMPORTANT_NOTES mục 4](../../IMPORTANT_NOTES.md)) |
| **Task** | **T040** — trạng thái chỉ xem ở [bảng task học kỳ](../../../../../admin/tasks-2026-2027-S1.md) |
| Nguồn đề | Người dùng xác định BT08 ở [Chapter 8, trang 94](../../materials/slides/Chapter08%20-%20OOP.pdf#page=94); đề đầy đủ ở [trang 93](../../materials/slides/Chapter08%20-%20OOP.pdf#page=93) |
| Hướng dẫn | [Cách làm và kiểm tra](GUIDE.md) |
| Bài làm | [Lời giải và kết quả chạy](SOLUTION.md) · [Notebook](solution.ipynb) · [mã Python](solution.py) |

---

## Mục lục

- [Yêu cầu đề bài](#yêu-cầu-đề-bài)
- [Gợi ý thiết kế của giảng viên](#gợi-ý-thiết-kế-của-giảng-viên)
- [Checklist](#checklist)
- [Hướng tiếp cận](#hướng-tiếp-cận)
- [Ghi chú trong quá trình làm](#ghi-chú-trong-quá-trình-làm)
- [Sau khi có điểm](#sau-khi-có-điểm)
- [Thư mục](#thư-mục)

---

## Yêu cầu đề bài

Viết chương trình quản lý nhân viên cho một công ty có **tối đa 300 nhân viên**, gồm hai loại:
nhân viên văn phòng và nhân viên bán hàng. Mỗi nhân viên có mã nhân viên, họ tên, lương cơ bản,
lương hằng tháng. Lương hằng tháng:

| Loại | Công thức |
|---|---|
| NV văn phòng | lương cơ bản + số ngày làm việc × **150.000 đ** |
| NV bán hàng | lương cơ bản + số sản phẩm × **18.000 đ** |

Chương trình cần:

1. Khởi tạo tự động các nhân viên, chỉ cung cấp `maNV`, `hoTen`, `luongCB`.
2. Xuất các nhân viên (mã, họ tên, lương cơ bản, lương hằng tháng).
3. Tính lương hằng tháng các nhân viên.
4. Tìm nhân viên theo mã.
5. Cập nhật lương cơ bản theo mã.
6. Cập nhật số ngày làm của nhân viên văn phòng theo mã.
7. Tìm nhân viên có lương hằng tháng cao nhất.
8. Tìm nhân viên bán hàng có lương hằng tháng thấp nhất.

Slide không nêu định dạng file nộp, giao diện (menu hay chạy thẳng) hay giá trị khởi tạo của số ngày/số sản phẩm.

> *Nguồn: [Chapter08 - OOP.pdf, trang 93](../../materials/slides/Chapter08%20-%20OOP.pdf#page=93).
> Việc đây là BT08 do người dùng xác định ngày 2026-12-18; chưa đối chiếu LMS.*

## Gợi ý thiết kế của giảng viên

Trang 94: mọi yêu cầu đều áp dụng OOP, thêm tính trừu tượng; **5 class**.

```mermaid
classDiagram
    class abcNhanVien {
        <<abstract>>
        +tinhLuongHT()*
    }
    class NhanVien {
        #maNV
        #hoTen
        #luongCB
        #luongHT
        +xuatThongTin()
        +tinhLuongHT()
    }
    class NVVanPhong {
        -soNgay
        +xuatThongTin() override
        +tinhLuongHT() override
    }
    class NVBanHang {
        -soSanPham
        +xuatThongTin() override
        +tinhLuongHT() override
    }
    class CongTy {
        -maCongTy
        -tenCongTy
        -danhSachNV
        +khoiTaoNV()
        +xuatNV()
        +tinhLuong()
        +timNV()
    }
    abcNhanVien <|-- NhanVien
    NhanVien <|-- NVVanPhong
    NhanVien <|-- NVBanHang
    CongTy o-- NhanVien
```

Ký hiệu trong sơ đồ: `-` private · `#` protected · `+` public.

> *Nguồn: [Chapter08 - OOP.pdf, trang 94](../../materials/slides/Chapter08%20-%20OOP.pdf#page=94).*

---

## Checklist

- [ ] Đối chiếu đề, hạn nộp, mẫu tên file và hình thức nộp trên LMS
- [ ] Ghi comment họ tên + MSSV trong file nộp (quy định BT01, chưa rõ áp dụng cho BT08)
- [x] Cài đủ 5 class đúng sơ đồ, `abcNhanVien` dùng `abc.ABC` + `@abstractmethod`
- [x] Làm đủ 8 chức năng, kiểm tra giới hạn 300 nhân viên
- [ ] Kiểm tra lại trước khi nộp
- [ ] Nộp đúng hạn

---

## Hướng tiếp cận

> ✍️ Muốn tự làm thì ghi hướng tiếp cận ở đây rồi nhờ AI review;
> muốn có kết quả ngay thì nhờ AI làm luôn (`AGENTS.md` § 6).

Đa hình qua `tinhLuongHT`/`xuatThongTin`; `CongTy` không phân loại nhân viên trừ chức năng 6 và 8.
Chi tiết và giả định ở [lời giải](SOLUTION.md).

---

## Ghi chú trong quá trình làm

| Ngày | Việc đã làm | Vướng ở đâu |
|---|---|---|
| 2026-12-18 | Viết lời giải, chạy kiểm tra 8 chức năng và trường hợp biên | Chưa chạy trong kernel Jupyter (máy chưa cài) |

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
