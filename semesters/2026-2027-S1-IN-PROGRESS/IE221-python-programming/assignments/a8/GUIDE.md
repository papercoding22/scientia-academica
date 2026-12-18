# IE221 — BT08 · Hướng dẫn cách làm

| | |
|---|---|
| Bài tập | [BT08 · T040](README.md) |
| Buổi giao | ❓ chưa xác nhận |
| **Hạn nộp** | **2026-12-21 23:00** (Thứ Hai), giờ Việt Nam |
| Ước lượng | Khoảng **1,5–2 giờ**: 30 phút dựng class, 45 phút làm 8 chức năng, 30 phút kiểm tra |

> File này hướng dẫn **cách làm**. Cần kết quả hoàn chỉnh → nhờ AI làm luôn,
> lời giải sẽ nằm ở [`SOLUTION.md`](SOLUTION.md).

---

## Mục lục

- [Đề yêu cầu gì](#đề-yêu-cầu-gì)
- [Kiến thức cần có](#kiến-thức-cần-có)
- [Bước 1 — Dựng 4 class nhân viên](#bước-1--dựng-4-class-nhân-viên)
- [Bước 2 — Class CongTy và 8 chức năng](#bước-2--class-congty-và-8-chức-năng)
- [Bước 3 — Chương trình chính và kiểm tra](#bước-3--chương-trình-chính-và-kiểm-tra)
- [Bẫy thường gặp](#bẫy-thường-gặp)
- [Checklist trước khi nộp](#checklist-trước-khi-nộp)

---

## Đề yêu cầu gì

**Đề hỏi:** Viết lại bài QLNV, lần này **bắt buộc dùng đủ 4 tính chất OOP**. Bài này xuất hiện 3 lần trong
Chapter 8 với độ khó tăng dần, nên mức thầy kỳ vọng nằm ở chỗ chênh lệch giữa các lần:

| Trang | Phiên bản | Thêm gì |
|---|---|---|
| [43](../../materials/slides/Chapter08%20-%20OOP.pdf#page=43) | class và object | 6 chức năng |
| [78](../../materials/slides/Chapter08%20-%20OOP.pdf#page=78) | + đóng gói, kế thừa | thêm chức năng 5, 6 (cập nhật) |
| [93–94](../../materials/slides/Chapter08%20-%20OOP.pdf#page=93) | + **đa hình, trừu tượng** | thêm `abcNhanVien`; thiết kế **5 class** |

→ Phần chấm thực chất là **thiết kế class đúng sơ đồ trang 94**. 8 chức năng chỉ là phần vỏ chương trình.

**Đầu ra:** Một file `.py` hoặc `.ipynb` chạy được, in kết quả của cả 8 chức năng.
Định dạng và mẫu tên file nộp BT08 chưa xác nhận. BT01 nộp `.py`/`.ipynb` và ghi họ tên, MSSV trong comment
([IMPORTANT_NOTES mục 4](../../IMPORTANT_NOTES.md)).

## Kiến thức cần có

| Cần biết | Slide Chapter 8 |
|---|---|
| `super().__init__(...)` trong lớp con | [trang 51](../../materials/slides/Chapter08%20-%20OOP.pdf#page=51) |
| `_x` protected · `__x` private (bị name mangling) | [trang 61–69](../../materials/slides/Chapter08%20-%20OOP.pdf#page=61) |
| `@property` + `@x.setter` | [trang 70–77](../../materials/slides/Chapter08%20-%20OOP.pdf#page=70) |
| Đa hình qua override | [trang 80–84](../../materials/slides/Chapter08%20-%20OOP.pdf#page=80) |
| `ABC` + `@abstractmethod`; method trừu tượng **không để private** | [trang 88–90](../../materials/slides/Chapter08%20-%20OOP.pdf#page=88) |

Mẫu `Hinh(ABC)` → `Tron`, `Vuong` ở trang 90 có cấu trúc giống hệt `abcNhanVien` → `NVVanPhong`, `NVBanHang`:
cứ thay "chu vi/diện tích" bằng "tính lương" là ra khung bài.

---

## Bước 1 — Dựng 4 class nhân viên

Bám đúng sơ đồ trang 94 (`-` private · `#` protected · `+` public):

| Class | Thuộc tính | Phương thức |
|---|---|---|
| `abcNhanVien(ABC)` | — | `@abstractmethod tinhLuongHT()` |
| `NhanVien(abcNhanVien)` | `_maNV`, `_hoTen`, `_luongCB`, `_luongHT` | `xuatThongTin()` |
| `NVVanPhong(NhanVien)` | `__soNgay` | override `tinhLuongHT()`, `xuatThongTin()` |
| `NVBanHang(NhanVien)` | `__soSanPham` | override `tinhLuongHT()`, `xuatThongTin()` |

1. `abcNhanVien` chỉ khai báo `tinhLuongHT` bằng `@abstractmethod`, thân hàm là `pass`.
2. `NhanVien.__init__(self, maNV, hoTen, luongCB)` gán các thuộc tính `_protected`, đặt `_luongHT = 0`.
   **Không** viết `tinhLuongHT` cụ thể ở đây. Như vậy `NhanVien` vẫn là lớp trừu tượng: không ai tạo được
   một "nhân viên chung chung" không có loại.
3. Thêm `@property` cho `maNV`, `hoTen`, `luongHT` (chỉ đọc) và `luongCB` (có setter, từ chối số âm).
   Setter này chính là chỗ chức năng 5 gọi vào.
4. Lớp con gọi `super().__init__(maNV, hoTen, luongCB)`, rồi khởi tạo `__soNgay = 0` / `__soSanPham = 0`.
   Đề chỉ cho truyền 3 tham số (chức năng 1), nên giá trị mặc định 0 là **giả định của mình**, không phải yêu cầu của đề.
5. `tinhLuongHT()` tính theo công thức, **gán vào `self._luongHT`** rồi trả về giá trị đó.
6. `xuatThongTin()` của lớp con gọi `super().xuatThongTin()` rồi in thêm số ngày hoặc số sản phẩm
   (đây là "ghi đè không hoàn toàn", trang 56–60).
7. `NVVanPhong` thêm property `soNgay` có setter (chức năng 6); `NVBanHang` thêm `soSanPham` cho đối xứng.

**Thế nào là đủ:** gọi `NhanVien(...)` hoặc `abcNhanVien()` phải ném `TypeError`. Đó là bằng chứng
tính trừu tượng thật sự có tác dụng, nên in nó ra trong phần demo.

---

## Bước 2 — Class CongTy và 8 chức năng

`CongTy` có `__maCT`, `__tenCT`, `__dsNV` (list), cùng hằng `MAX_NV = 300`.

| # | Method gợi ý | Điểm mấu chốt |
|---|---|---|
| 1 | `themNV(nv)` + `khoiTaoTuDong()` | Chặn khi `len(dsNV) >= 300`; tạo sẵn vài NV của cả 2 loại rồi gán số ngày/số SP để có dữ liệu demo |
| 2 | `xuatDS()` | `for nv in dsNV: nv.xuatThongTin()` — **không** `if isinstance` |
| 3 | `tinhLuong()` | `for nv in dsNV: nv.tinhLuongHT()`: **đây là đa hình** |
| 4 | `timNV(maNV)` | Trả về object hoặc `None`; các chức năng 5, 6 dùng lại hàm này |
| 5 | `capNhatLuongCB(maNV, luong)` | Gán qua property setter; **tính lại lương** sau khi gán |
| 6 | `capNhatSoNgay(maNV, soNgay)` | Mã không tồn tại hoặc là NV bán hàng → báo lỗi; ở đây dùng `isinstance` là hợp lệ |
| 7 | `timLuongMax()` | `max(dsNV, key=lambda nv: nv.luongHT)` |
| 8 | `timNVBHLuongMin()` | Lọc `isinstance(nv, NVBanHang)` rồi `min(...)`; danh sách rỗng → `None` |

Gợi ý mã NV: cho nhân viên văn phòng mã `VP01`… và nhân viên bán hàng mã `BH01`… để người chấm nhìn là biết loại.
Đây là quy ước tự đặt, không có trong đề.

---

## Bước 3 — Chương trình chính và kiểm tra

Viết `main()` chạy lần lượt cả 8 chức năng và in tiêu đề cho từng chức năng. Chạy thẳng (không cần menu
`input`) giúp người chấm chạy một lần là thấy hết. Slide không yêu cầu menu: đây là lựa chọn của mình.

Kiểm tra tối thiểu bằng số tính tay:

| Trường hợp | Kỳ vọng |
|---|---|
| VP: lương CB 5.000.000, 22 ngày | 5.000.000 + 22 × 150.000 = **8.300.000** |
| BH: lương CB 4.000.000, 100 SP | 4.000.000 + 100 × 18.000 = **5.800.000** |
| Cập nhật lương CB của VP trên thành 6.000.000 | lương HT → **9.300.000** ngay sau khi cập nhật |
| `capNhatSoNgay` cho mã NV bán hàng | báo lỗi, không đổi dữ liệu |
| Tìm mã không tồn tại | báo "không tìm thấy", không crash |
| Thêm NV thứ 301 | bị từ chối |
| `NhanVien('X', 'Y', 1)` | `TypeError` |

---

## Bẫy thường gặp

- **Lương HT bị cũ.** `_luongHT` là giá trị lưu sẵn, nên sau chức năng 5, 6 phải tính lại; nếu không,
  chức năng 7, 8 sẽ trả kết quả sai. Cách khác là không lưu mà để property `luongHT` tính mỗi lần đọc,
  nhưng sơ đồ trang 94 có thuộc tính `# Lương hằng tháng`, nên giữ thuộc tính sẽ bám sơ đồ hơn.
- **`__soNgay` bị name mangling.** Trong `NVVanPhong` nó thành `_NVVanPhong__soNgay`, ở ngoài
  class không truy cập được. Vì vậy phải có property cho `soNgay`, đừng gọi `nv.__soNgay`.
- **Thuộc tính của `NhanVien` để private (`__maNV`)** thì lớp con không đọc được. Sơ đồ ghi `#`, nên dùng `_maNV`.
- **Viết `tinhLuongHT` cụ thể trong `NhanVien`** khiến lớp này thành lớp thường. Bài vẫn chạy nhưng mất ý nghĩa trừu tượng.
- **`if type(nv) == NVVanPhong` trong `tinhLuong`/`xuatDS`** là phản đa hình, đúng thứ bài này muốn tránh.
- **Abstract method đặt tên `__tinhLuongHT`**: slide trang 89 dặn "quyền hạn không để private".

---

## Checklist trước khi nộp

- [ ] Đủ 5 class đúng tên và quan hệ như trang 94
- [ ] `ABC` + `@abstractmethod`; demo `TypeError` khi tạo `NhanVien`
- [ ] Cả 8 chức năng chạy và in kết quả; bảng kiểm tra ở bước 3 khớp số
- [ ] Comment họ tên + MSSV đầu file (quy định BT01; ❓ chưa rõ áp dụng cho BT08)
- [ ] Đối chiếu định dạng, mẫu tên file và hình thức nộp trên LMS
- [ ] Nộp trước **2026-12-21 23:00**
