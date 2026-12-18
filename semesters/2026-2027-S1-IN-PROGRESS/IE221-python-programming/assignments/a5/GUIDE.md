# IE221 — BT05 · Hướng dẫn cách làm

| | |
|---|---|
| Bài tập | [BT05 · T041](README.md) |
| Buổi giao | ❓ chưa xác nhận |
| **Hạn nộp** | **❓ chưa biết** |
| Ước lượng | Khoảng **2–2,5 giờ**: Bài #1–#2 30 phút · Bài #3 60 phút · QLNV 45 phút · kiểm tra 15 phút |

> File này hướng dẫn **cách làm**. Cần kết quả hoàn chỉnh → nhờ AI làm luôn,
> lời giải sẽ nằm ở [`SOLUTION.md`](SOLUTION.md).

---

## Mục lục

- [Đề yêu cầu gì](#đề-yêu-cầu-gì)
- [Kiến thức cần có](#kiến-thức-cần-có)
- [Bài #1 — 5 hàm cơ bản](#bài-1--5-hàm-cơ-bản)
- [Bài #2 — Sắp xếp theo số](#bài-2--sắp-xếp-theo-số)
- [Bài #3 — Thống kê dãy seqA](#bài-3--thống-kê-dãy-seqa)
- [QLNV cơ bản — không OOP](#qlnv-cơ-bản--không-oop)
- [Checklist trước khi nộp](#checklist-trước-khi-nộp)

---

## Đề yêu cầu gì

4 bài độc lập, cùng một chủ đề: **thiết kế hàm**. Mỗi hàm làm một việc, nhận đầu vào qua tham số
và trả kết quả bằng `return`, không `print` bên trong (Input → Process → Output, [trang 16](../../materials/slides/Chapter5.pdf#page=16)).
Bài lớn tách từ trên xuống thành các hàm con (Top Down Design, [trang 15](../../materials/slides/Chapter5.pdf#page=15)).

| Bài | Đầu ra | Trọng tâm chấm (suy luận từ đề) |
|---|---|---|
| #1 | 5 hàm + vài lời gọi thử | Xử lý đúng điều kiện biên |
| #2 | 1 hàm sắp xếp | `sorted` + `key=lambda` |
| #3 | 8 hàm | **"Tự thiết kế datatype lưu kết quả trả về"**: dòng duy nhất đề in hai lần |
| QLNV | 6 chức năng | **Chọn kiểu dữ liệu** cho 1 NV và nhiều NV, không `class` |

**Gợi ý tổ chức:** một notebook với 4 mục, mỗi mục một cell hàm và một cell chạy thử, giống cách nộp BT04.
Định dạng nộp BT05 chưa xác nhận.

**Liên hệ BT08:** QLNV ở đây là **phiên bản đầu** của bài BT08 (T040). Làm bằng `dict` trước rồi so với
bản OOP sẽ thấy rõ OOP giải quyết vấn đề gì.

## Kiến thức cần có

| Cần biết | Slide Chapter 5 |
|---|---|
| `sorted(iterable, key=..., reverse=...)` | [trang 12](../../materials/slides/Chapter5.pdf#page=12), [54](../../materials/slides/Chapter5.pdf#page=54) |
| `filter`, `map` + `lambda` | [trang 8](../../materials/slides/Chapter5.pdf#page=8), [13](../../materials/slides/Chapter5.pdf#page=13), [48–56](../../materials/slides/Chapter5.pdf#page=48) |
| Trả nhiều giá trị, type hint, docstring | [trang 18](../../materials/slides/Chapter5.pdf#page=18), [23](../../materials/slides/Chapter5.pdf#page=23) |
| Tham số mặc định, keyword | [trang 29–30](../../materials/slides/Chapter5.pdf#page=29) |
| `try`/`except ValueError` cho nhập liệu | Chapter 7 ([trang 10–13](../../materials/slides/Chapter7.pdf#page=10)), đã dùng ở BT04 |

---

## Bài #1 — 5 hàm cơ bản

**Các bước:**

1. **Căn bậc n:** `x ** (1 / n)`. Phải xử lý riêng 2 trường hợp:
   - `n == 0` → báo lỗi (`ValueError`).
   - `x < 0`: `n` lẻ → `-(abs(x) ** (1 / n))`; `n` chẵn → không có căn thực, báo lỗi.
2. **Bình phương số dương:** `x ** 2`, nhưng `x <= 0` thì báo lỗi vì đề nói rõ "số dương".
3. **Chẵn âm:** `return x < 0 and x % 2 == 0`. Trả thẳng biểu thức boolean, không cần `if ... return True else return False`.
4. **−1 / 1 / 0:** dùng `if/elif/else` theo đúng thứ tự đề; `0` rơi vào "trường hợp khác".
5. **Nhập trong `[-89, 90]`:** vòng `while True` + `try` chuyển `float(input())`; đúng phạm vi thì `return`.

**Kiểm tra:**

| Gọi | Kỳ vọng |
|---|---|
| `can_bac_n(27, 3)` · `can_bac_n(-8, 3)` | `3.0` · `-2.0` |
| `can_bac_n(-4, 2)` | lỗi, không phải số phức |
| `la_chan_am(-4)` · `la_chan_am(-3)` · `la_chan_am(4)` | `True` · `False` · `False` |
| `phan_loai(-3)` · `phan_loai(4)` · `phan_loai(3)` · `phan_loai(0)` | `-1` · `1` · `0` · `0` |
| nhập `100`, `abc`, `-89` | bắt nhập lại 2 lần, nhận `-89` |

**Bẫy:**

- `(-8) ** (1/3)` trong Python ra **số phức** `1+1.73j`, không phải `-2`.
- `64 ** (1/3)` ra `3.9999999999999996`. Khi in nên `round`, hoặc nhắc rằng đây là sai số dấu phẩy động.
- Đoạn `[-89, 90]` là đoạn đóng: `-89` và `90` đều hợp lệ.

---

## Bài #2 — Sắp xếp theo số

`sorted(ds, key=lambda t: t[1])` → Bình Dương 60, Long An 62, Tiền Giang 63, Vĩnh Long 64.

**Bẫy đáng chú ý:** `sorted(ds)` **không có `key`** cũng ra đúng thứ tự này, vì tuple được so theo phần tử đầu
(tên) và thứ tự chữ cái B < L < T < V tình cờ trùng với thứ tự số. Đề yêu cầu "theo số", nên vẫn phải có `key`.
Muốn chứng minh, thử thêm `('An Giang', 70)`: không có `key` thì tỉnh này lên đầu, đó là sai.

Bản đầy đủ hơn: thêm tham số `giam_dan=False` truyền vào `reverse` để dùng lại được.

---

## Bài #3 — Thống kê dãy seqA

Đây là phần nặng nhất. Thiết kế kiểu dữ liệu trả về **trước**, viết code sau:

| Câu | Hàm gợi ý | Trả về (tự thiết kế) |
|---|---|---|
| 1 | `khoi_tao_seq()` | `list` các `int`/`float` |
| 2 | `kiem_tra_kieu(seq)` | `list[tuple]`: `[(giá trị, 'int'), ...]` |
| 3 | `thong_ke(seq)` | `dict`: `{'tong': N, 'int': .., 'float': .., 'am': .., 'duong': .., 'bang_0': ..}` |
| 4 | `sap_xep(seq)` | `list` mới (`seqB`), **không** sửa `seqA` |
| 5 | `trung_binh(seq)` | `float` |
| 6 | `gia_tri_giua(seqB)` | `float` (đây chính là **trung vị (median)**) |
| 7 | `khoang_cach(seq)` | `float`, `max - min`, như nhau cho `seqA` và `seqB` |
| 8 | `so_sanh(tb, giua)` | `dict`: `{'trung_binh': .., 'trung_vi': .., 'chenh_lech': .., 'ket_luan': 'TB > TV' ...}` |

**Các bước:**

1. Câu 1: `N = random.randint(30, 80)`; mỗi phần tử tung đồng xu `random.choice([True, False])`:
   số nguyên `random.randint(-79, 39)` hoặc số thực `round(random.uniform(-79, 39), 2)`.
   Cho tham số `seed=None` để chạy lại ra cùng một dãy khi kiểm tra.
2. Câu 2–3: duyệt dãy với `type(x).__name__` hoặc `isinstance`. "Thống kê số lượng" mơ hồ nên trả cả tổng
   **và** phân loại; đây là cách hiểu của mình, ghi rõ trong docstring.
3. Câu 4: `sorted(seqA)` trả list mới; `seqA.sort()` sẽ làm hỏng `seqA` mà câu 7, 8 còn dùng.
4. Câu 6: `N // 2` là chỉ số giữa; `N` chẵn lấy trung bình `seqB[N//2 - 1]` và `seqB[N//2]`.
   Tự viết công thức, rồi đối chiếu với `statistics.median` (đề cho dùng thư viện).
5. Câu 8: trung bình > trung vị nghĩa là có vài giá trị lớn kéo trung bình lên (lệch phải), và ngược lại.
   Dải `-79..39` lệch về âm nên thường cả hai đều âm.

**Kiểm tra:** chạy với dãy cố định nhỏ trước, ví dụ `[3, -1.5, 2, 10]`: TB **3.375**, `seqB = [-1.5, 2, 3, 10]`,
giữa **2.5**, max − min **11.5**. Sau đó mới chạy dãy ngẫu nhiên và kiểm tra `30 <= N <= 80`, mọi giá trị trong `[-79, 39]`.

**Bẫy:**

- `round(-5.0, 2)` vẫn là `float`. Một số thực "trông như số nguyên" vẫn phải đếm là `float` ở câu 2–3.
- Dùng `bool` làm phần tử thì `isinstance(True, int)` là `True`. Dãy này không có `bool`, nhưng đừng viết hàm kiểm tra kiểu dựa vào `isinstance(x, int)` nếu muốn tách được `bool`.
- Câu 6 nhận **`seqB`**: truyền `seqA` chưa sắp xếp thì phần tử giữa vô nghĩa.

---

## QLNV cơ bản — không OOP

Trả lời 2 câu hỏi của trang 62 trước khi code:

| Câu hỏi | Chọn | Vì sao |
|---|---|---|
| 1 nhân viên dùng kiểu gì? | `dict`: `{'maNV', 'hoTen', 'luongCB', 'loai', 'soNgay'/'soSP', 'luongHT'}` | Truy cập theo tên trường, dễ đọc hơn tuple `nv[2]` |
| Nhiều nhân viên dùng kiểu gì? | `list` các `dict` | Giữ thứ tự, dễ `max`/`min`/lọc. `dict` theo `maNV` thì tìm nhanh hơn nhưng phải bỏ mã trùng |

**Hàm:** `tao_nv(maNV, hoTen, luongCB, loai)` · `khoi_tao_tu_dong()` (tối đa 300) · `xuat_ds(ds)` ·
`tinh_luong(nv)` + `tinh_luong_ds(ds)` · `tim_nv(ds, ma)` · `tim_luong_max(ds)` · `tim_bh_luong_min(ds)`.

**Các bước:**

1. `tinh_luong(nv)` phân nhánh theo `nv['loai']`: văn phòng `luongCB + soNgay * 150_000`, bán hàng `luongCB + soSP * 18_000`.
   Đây chính là chỗ `if/else` theo loại mà BT08 thay bằng đa hình.
2. Khởi tạo: tạo NV chỉ từ 3 trường, `soNgay`/`soSP` = 0, rồi gán số liệu mẫu. `len(ds) >= 300` thì từ chối.
3. Max/min: `max(ds, key=lambda nv: nv['luongHT'])`; lọc NV bán hàng bằng list comprehension hoặc `filter` + `lambda`, cách sau đúng chủ đề chương.

**Kiểm tra:** dùng cùng bộ số với BT08: VP 5tr + 22 ngày = **8.300.000**; BH 4tr + 100 SP = **5.800.000**.

**Bẫy:**

- Gọi xuất trước khi tính lương thì `luongHT` = 0. Theo đề, "xuất" đứng trước "tính lương", nên chạy theo thứ tự đề hoặc ghi chú rõ.
- `max` trên danh sách rỗng ném `ValueError`; kiểm tra trước khi gọi.
- Đề cấm OOP: không viết `class`, kể cả `dataclass`/`namedtuple` dạng class (`namedtuple` là hàm tạo class, nên tránh).

---

## Checklist trước khi nộp

- [ ] Mỗi hàm có docstring, nhận tham số và `return`; phần `print` nằm ở cell chạy thử
- [ ] Bài #1: chạy đủ bảng kiểm tra, kể cả căn của số âm
- [ ] Bài #2: dùng `key`
- [ ] Bài #3: dãy cố định ra đúng 3.375 / 2.5 / 11.5; `seqA` không bị sửa sau câu 4
- [ ] QLNV: không có `class`; 6 chức năng chạy đúng số
- [ ] Comment họ tên + MSSV đầu file (quy định BT01; ❓ chưa rõ áp dụng cho BT05)
- [ ] Đối chiếu định dạng, mẫu tên file và hạn trên LMS
