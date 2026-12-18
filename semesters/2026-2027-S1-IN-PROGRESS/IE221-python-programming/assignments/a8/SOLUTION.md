# IE221 — BT08 · Lời giải

| | |
|---|---|
| Đề bài | [BT08 · T040](README.md) · [Chapter 8, trang 93–94](../../materials/slides/Chapter08%20-%20OOP.pdf#page=93) |
| Hạn | **2026-12-21 23:00** (Thứ Hai), giờ Việt Nam |
| Bài làm | [Notebook](solution.ipynb) · [mã Python tương ứng](solution.py) |
| Bản nộp | Notebook có họ tên, MSSV trong `submission/` trên máy, không theo dõi bằng Git |
| Trạng thái | Đã chạy và kiểm tra bằng Python 3.9; chưa xác nhận nộp LMS |

---

## Mục lục

- [Thiết kế](#thiết-kế)
- [8 chức năng](#8-chức-năng)
- [Kết quả chạy](#kết-quả-chạy)
- [Bạn cần thao tác trên máy](#bạn-cần-thao-tác-trên-máy)

---

## Thiết kế

Bám đúng sơ đồ trang 94: 5 class, `-` private · `#` protected · `+` public.

```mermaid
classDiagram
    abcNhanVien <|-- NhanVien
    NhanVien <|-- NVVanPhong
    NhanVien <|-- NVBanHang
    CongTy o-- "0..300" NhanVien
    class abcNhanVien {
        <<abstract>>
        +tinhLuongHT()*
    }
    class NhanVien {
        #_maNV
        #_hoTen
        #_luongCB
        #_luongHT
        +xuatThongTin()
    }
    class NVVanPhong {
        -__soNgay
        +tinhLuongHT()
        +xuatThongTin()
    }
    class NVBanHang {
        -__soSanPham
        +tinhLuongHT()
        +xuatThongTin()
    }
    class CongTy {
        -__maCT
        -__tenCT
        -__dsNV
        +8 chức năng
    }
```

| Tính chất | Ở đâu trong code | Tại sao làm vậy |
|---|---|---|
| Trừu tượng | `abcNhanVien(ABC)` + `@abstractmethod tinhLuongHT`; `NhanVien` **không** cài method này | Không ai tạo được "nhân viên chung chung": `NhanVien(...)` ném `TypeError`, có in ra trong phần minh họa |
| Đóng gói | `_protected` ở lớp cha, `__private` ở lớp con và `CongTy`; `@property` + setter kiểm tra số âm | Lớp con cần đọc `_luongCB`; `__soNgay` chỉ lớp văn phòng dùng. Setter là "cửa" duy nhất cho chức năng 5, 6 |
| Kế thừa | `super().__init__(...)`; `xuatThongTin` lớp con gọi `super().xuatThongTin()` rồi in thêm | Ghi đè không hoàn toàn (trang 56–60): phần chung viết một lần |
| Đa hình | `CongTy.tinhLuong` và `xuatDS` chỉ gọi `nv.tinhLuongHT()` / `nv.xuatThongTin()` | Thêm loại nhân viên thứ ba không phải sửa `CongTy` |

`isinstance` chỉ xuất hiện ở chức năng 6 và 8, nơi **đề yêu cầu theo loại** (số ngày chỉ NV văn phòng có;
chỉ xét NV bán hàng). Đây là luật nghiệp vụ, không phải chỗ thay thế đa hình.

## 8 chức năng

| # | Method | Ghi chú |
|---|---|---|
| 1 | `khoiTaoTuDong(duLieu)` → `themNV` | Constructor chỉ nhận `maNV, hoTen, luongCB`; số ngày/số SP gán qua property sau. `themNV` chặn nhân viên thứ 301 và mã trùng |
| 2 | `xuatDS()` | In bảng; trước bước 3, lương HT = 0 đúng thứ tự đề |
| 3 | `tinhLuong()` | Đa hình |
| 4 | `timNV(maNV)` | Trả object hoặc `None` |
| 5 | `capNhatLuongCB(maNV, luong)` | Gán qua setter rồi **tính lại lương HT** để chức năng 7, 8 không dùng số cũ |
| 6 | `capNhatSoNgay(maNV, soNgay)` | NV bán hàng → `TypeError`; mã sai → `LookupError` |
| 7 | `timLuongMax()` | Trả **danh sách** mọi người cùng mức cao nhất (đề không nói về trường hợp bằng nhau) |
| 8 | `timNVBHLuongMin()` | Lọc NV bán hàng trước; không có ai → danh sách rỗng |

**Giả định** (đề không nói, tự quyết):

- Số ngày và số sản phẩm mặc định 0.
- Chương trình chạy thẳng cả 8 chức năng với 6 nhân viên mẫu, không làm menu `input`.
- Mã `VPxx`/`BHxx` và tên nhân viên là dữ liệu mẫu tự đặt.

## Kết quả chạy

`python3 solution.py`, các số chính:

| Bước | Kết quả | Tính tay |
|---|---|---|
| 3 | VP01 **8.300.000** · BH01 **5.800.000** · BH03 **5.960.000** | 5tr + 22×150k · 4tr + 100×18k · 3,8tr + 120×18k |
| 5 | VP01 lương CB 6tr → lương HT **9.300.000**; `X99` và lương âm báo lỗi | 6tr + 22×150k |
| 6 | VP02 25 ngày → **9.750.000**; BH01 báo lỗi | 6tr + 25×150k |
| 7 | **VP02** 9.750.000 | cao hơn VP01 9,3tr và VP03 9,1tr |
| 8 | **BH01** 5.800.000 | thấp hơn BH03 5,96tr và BH02 7,2tr |
| Trừu tượng | `Can't instantiate abstract class NhanVien with abstract method tinhLuongHT` | |

Đã kiểm tra thêm bằng script riêng: nhân viên thứ 301 bị từ chối, mã trùng bị từ chối, `abcNhanVien()` lỗi,
nhiều người cùng lương cao nhất đều được trả về, công ty không có NV bán hàng trả `[]`, `__soNgay` đã bị
đổi tên thành `_NVVanPhong__soNgay`. Code của notebook được chạy bằng `exec`; máy chưa có Jupyter nên **chưa chạy trong kernel Jupyter**.

## Bạn cần thao tác trên máy

- [ ] Mở notebook trong `submission/` bằng VS Code (kernel Python 3), **Run All**, đối chiếu với bảng kết quả ở trên.
- [ ] Đọc hiểu code trước khi nộp: thầy từng dặn phải hiểu code, kể cả code AI tạo ([L01, 52:49–53:08](../../lectures/_raw/L01.txt)).
- [ ] Kiểm tra trên LMS định dạng (`.py` hay `.ipynb`) và mẫu tên file BT08. Tên `BT08-<Họ tên>-<MSSV>.ipynb` hiện theo cách đặt của BT04, **chưa xác nhận là mẫu giảng viên yêu cầu**.
- [ ] Nộp trước **2026-12-21 23:00** và xem LMS đã xác nhận bài nộp chưa.
