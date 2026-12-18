# IE221 — BT05 · Lời giải

| | |
|---|---|
| Đề bài | [BT05 · T041](README.md) · [Chapter 5, trang 57–62](../../materials/slides/Chapter5.pdf#page=57) |
| Hạn | **❓ chưa biết** |
| Bài làm | [Notebook](solution.ipynb) (4 mục, mỗi mục một cell hàm + một cell chạy) · [mã Python tương ứng](solution.py) |
| Bản nộp | Notebook có họ tên, MSSV trong `submission/` trên máy, không theo dõi bằng Git |
| Trạng thái | Đã chạy và kiểm tra bằng Python 3.9; chưa xác nhận nộp LMS |

---

## Mục lục

- [Nguyên tắc chung](#nguyên-tắc-chung)
- [Bài #1](#bài-1)
- [Bài #2](#bài-2)
- [Bài #3](#bài-3)
- [QLNV cơ bản](#qlnv-cơ-bản)
- [Kiểm tra đã chạy](#kiểm-tra-đã-chạy)
- [Bạn cần thao tác trên máy](#bạn-cần-thao-tác-trên-máy)

---

## Nguyên tắc chung

Mọi hàm nhận dữ liệu qua tham số, trả kết quả bằng `return`, có docstring và type hint
([trang 16, 18](../../materials/slides/Chapter5.pdf#page=16)). Phần `print` nằm riêng trong các hàm `demo_*`,
nên các hàm có thể kiểm tra tự động và dùng lại được. Lỗi đầu vào báo bằng `ValueError` thay vì trả giá trị đặc biệt.

## Bài #1

| Hàm | Cách làm | Kết quả chạy |
|---|---|---|
| `can_bac_n(x, n)` | Tách dấu khi `x < 0` và `n` lẻ; `n` chẵn với số âm, hoặc `n = 0` → lỗi | `27,3 → 3.0` · `-8,3 → -2.0` · `-4,2` → lỗi |
| `binh_phuong_so_duong(x)` | `x <= 0` → lỗi | `3 → 9` · `-2` → lỗi |
| `la_chan_am(x)` | `return x < 0 and x % 2 == 0` | `-4 → True` · `-3`, `4`, `0` → `False` |
| `phan_loai_am_le_duong_chan(x)` | `if/if/return 0` | `-3 → -1` · `4 → 1` · `3`, `-4`, `0` → `0` |
| `nhap_trong_doan()` | `while True` + `try float()`; đoạn đóng `[-89, 90]` | nhập `100`, `abc`, `-89` → nhắc 2 lần, nhận `-89.0` |

`nhap_trong_doan` nhận thêm tham số `nhap=input` để có thể chạy thử không cần bàn phím; khi nộp dùng mặc định `input`.

## Bài #2

`sap_xep_theo_so(ds, giam_dan=False)` dùng `sorted(ds, key=lambda cap: cap[1])` và cho kết quả
`Bình Dương 60 → Long An 62 → Tiền Giang 63 → Vĩnh Long 64`.

Phần demo có in thêm phản chứng: `sorted()` không có `key` tình cờ ra đúng thứ tự với 4 tỉnh của đề
(B < L < T < V), nhưng sai ngay khi thêm `('An Giang', 70)`.

## Bài #3

Kiểu dữ liệu trả về (phần đề yêu cầu tự thiết kế):

| Câu | Hàm | Trả về |
|---|---|---|
| 1 | `khoi_tao_seq(seed=None)` | `list` int/float; `seed` để tái lập khi kiểm tra |
| 2 | `kiem_tra_kieu(seq)` | `list` các `(giá trị, 'int'/'float')` |
| 3 | `thong_ke(seq)` | `dict` `tong`, `int`, `float`, `am`, `duong`, `bang_0` |
| 4 | `sap_xep(seq)` | `list` mới; `seqA` giữ nguyên |
| 5 | `trung_binh(seq)` | `float` |
| 6 | `gia_tri_giua(seqB)` | `float`: trung vị, tự cài rồi đối chiếu `statistics.median` |
| 7 | `khoang_cach_max_min(seq)` | `dict` `max`, `min`, `khoang_cach` |
| 8 | `so_sanh(tb, giua)` | `dict` hai giá trị, chênh lệch và kết luận lệch trái/phải |

**Giả định:**

- Mỗi phần tử có 50% khả năng là `int`, 50% là `float`.
- "Thống kê số lượng" được hiểu là tổng số phần tử **cộng với** phân loại theo kiểu và theo dấu.
- Câu 7 tính trên `seqA`; `seqB` cho cùng kết quả vì chỉ là dãy đã sắp xếp.

Một lần chạy mẫu: N = 62 (28 int, 34 float); trung bình −16,4129; giá trị giữa −17,45, trùng với `statistics.median`;
max − min = 39 − (−79) = 118; trung bình > giá trị giữa → lệch phải. Mỗi lần chạy ra số khác vì dãy ngẫu nhiên.

## QLNV cơ bản

Trả lời câu hỏi trang 62: **1 nhân viên = `dict`**, **nhiều nhân viên = `list` các `dict`**. Không có `class` nào.

```python
{"maNV": "VP01", "hoTen": "Nguyễn Văn An", "luongCB": 5_000_000,
 "loai": "Văn phòng", "soNgay": 22, "luongHT": 8_300_000}
```

| # | Hàm | Kết quả với 6 nhân viên mẫu |
|---|---|---|
| 1 | `khoi_tao_tu_dong()` → `tao_nv` + `them_nv` | 6 nhân viên; `them_nv` chặn người thứ 301 và mã trùng |
| 2 | `xuat_ds(ds)` | Bảng; lương HT = 0 vì đề xếp "xuất" trước "tính lương" |
| 3 | `tinh_luong_ds(ds)` | VP01 **8.300.000** · BH01 **5.800.000** · BH03 **5.960.000** |
| 4 | `tim_nv(ds, ma)` | `BH02` tìm thấy · `X99` → không tìm thấy |
| 5 | `tim_luong_max(ds)` | **VP03** 9.100.000 |
| 6 | `tim_bh_luong_min(ds)` | **BH01** 5.800.000; lọc bằng `filter` + `lambda` |

`tinh_luong(nv)` phải `if nv["loai"] == ...` để chọn công thức. BT08 xoá đúng nhánh `if` này bằng đa hình,
nên đọc hai bài cạnh nhau sẽ thấy OOP giải quyết vấn đề gì.

## Kiểm tra đã chạy

- Chạy `solution.py` đầy đủ với dữ liệu nhập `100`, `abc`, `-89`.
- Thực thi lần lượt các cell code của bản nộp với dữ liệu nhập `42`.
- Script kiểm tra riêng:
  - Dãy cố định `[3, -1.5, 2, 10]`: TB 3,375, giữa 2,5, max − min 11,5; `seqA` không bị sửa.
  - N lẻ `[1, 2, 9]` → 2.
  - 500 seed: `30 ≤ N ≤ 80`, mọi giá trị trong `[-79, 39]`, số thực tối đa 2 chữ số thập phân, các tổng đếm khớp nhau, `gia_tri_giua` khớp `statistics.median`.
  - Chặn nhân viên thứ 301; danh sách rỗng trả `[]`.

Máy chưa có Jupyter nên **chưa chạy trong kernel Jupyter**.

## Bạn cần thao tác trên máy

- [ ] Mở notebook trong `submission/` bằng VS Code, **Run All**; cell Bài #1 sẽ hỏi nhập một số.
- [ ] Đọc hiểu code trước khi nộp ([L01, 52:49–53:08](../../lectures/_raw/L01.txt)).
- [ ] Xem trên LMS: hạn nộp, định dạng (`.py`/`.ipynb`), và có cần nộp cả 4 bài trong một file không. Tên `BT05-<Họ tên>-<MSSV>.ipynb` theo cách đặt của BT04, **chưa xác nhận**.
- [ ] Nộp trước hạn và báo lại để đánh dấu T041.
