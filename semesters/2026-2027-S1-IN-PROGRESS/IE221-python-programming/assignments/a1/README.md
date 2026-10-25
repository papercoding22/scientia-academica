# IE221 — BT 01: môi trường và nhập xuất cơ bản

| | |
|---|---|
| Môn / lớp | IE221 — Kỹ thuật lập trình Python · `IE221.G11.CN1.CNTT` |
| Buổi học | [L01 — 2026-10-19](../../lectures/L01-python-foundations.md) |
| Mở bài | **2026-10-19 00:00**, giờ Việt Nam |
| Hạn nộp | **2026-10-20 22:00**, giờ Việt Nam |
| Task | **T028** — [bảng task học kỳ](../../../../../admin/tasks-2026-2027-S1.md) |
| Hình thức | Cá nhân; thuộc nhóm điểm quá trình, tỷ trọng riêng ❓ |
| Trạng thái | **Đã hoàn thành bài làm và kiểm tra ngày 2026-10-25; chờ người dùng nộp** — hạn đã qua, chưa có xác nhận nộp LMS |
| File nộp | File code `.py` hoặc notebook `.ipynb` theo lời giảng viên; mẫu tên ❓ |
| Nguồn | [Nội dung LMS do người dùng cung cấp ngày 2026-10-25](brief/bt01-lms.txt); [transcript L01](../../lectures/_raw/L01.txt), 51:54–53:32 và 56:03–56:21 |

---

## Mục lục

- [Yêu cầu đề bài](#yêu-cầu-đề-bài)
- [Checklist](#checklist)
- [Bài làm và cách chạy](#bài-làm-và-cách-chạy)
  - [File để nộp](#file-để-nộp)
  - [Chạy notebook](#chạy-notebook)
  - [Chạy file Python](#chạy-file-python)
- [Quy định nộp bài](#quy-định-nộp-bài)
- [Ghi chú và kết quả](#ghi-chú-và-kết-quả)
- [Thư mục](#thư-mục)

---

## Yêu cầu đề bài

**Mục tiêu trên LMS:** giúp học viên phản xạ, làm quen với Jupyter, PyCharm và Colab.

1. Chuẩn bị nơi sử dụng Jupyter Notebook/Lab: Azure, Google Colab hoặc VS Code + Jupyter Notebook trên máy, theo các lựa chọn trong đề gốc.
2. Nhập thông tin từ bàn phím, in ra chuỗi và kiểm tra kiểu dữ liệu nhận được.
3. Nhập hai string; dùng dấu `,` hoặc toán tử `+` trong `print()` để kết hợp và hiển thị chúng.
4. Nhập rồi xuất thông tin bằng cách lồng `input()` trong `print()`.

Đề nguyên văn được giữ ở [`brief/bt01-lms.txt`](brief/bt01-lms.txt). Các nền tảng được chép theo LMS;
khả năng đăng ký/sử dụng hiện tại của từng dịch vụ chưa được kiểm tra.

## Checklist

- [x] Chuẩn bị Python 3.12.14, kernel Jupyter local và extension Jupyter cho VS Code; đã chạy thật 4 cell.
- [x] Câu 2: nhập bằng `input()`, xuất bằng `print()`, kiểm tra bằng `type()`.
- [x] Câu 3: nhập hai string và thể hiện cả dấu `,` lẫn toán tử `+`.
- [x] Câu 4: lồng trực tiếp `input()` trong `print()`.
- [x] Comment họ tên và MSSV trong hai file nộp riêng theo L01 53:27–53:32; thư mục này được gitignore.
- [x] Chạy toàn bộ chương trình và 4 cell; kiểm tra dữ liệu tiếng Việt, chuỗi số, chuỗi rỗng.
- [ ] Đối chiếu file nộp, hạn nộp và trạng thái trên LMS.

## Bài làm và cách chạy

| Bản trong repo | Nội dung |
|---|---|
| [`solution.ipynb`](solution.ipynb) | Đủ 4 câu, có giải thích ngắn và output từ lần chạy kernel Jupyter thật |
| [`solution.py`](solution.py) | Cùng code với notebook, chạy liên tục trong terminal; chỉ dùng thư viện chuẩn |

### File để nộp

Hai file dưới đây đã có **comment họ tên và MSSV**, chỉ lưu trên máy trong `submission/`:

- [Notebook nộp bài](submission/BT01-NguyễnQuốcTrung-25730081.ipynb) — có sẵn kết quả chạy minh họa.
- [File Python nộp bài](submission/BT01-NguyễnQuốcTrung-25730081.py) — bản thay thế nếu chọn nộp `.py`.

Nộp một trong hai định dạng theo lựa chọn được LMS cho phép. Tên file xuất theo **mẫu mặc định của repo**;
chưa có mẫu tên riêng của giảng viên trong nguồn hiện có. Nếu LMS có chỉ dẫn thêm, đối chiếu trước khi upload.
Các file `solution.*` tracked giữ chỗ trống thông tin cá nhân; file trong `submission/` mới là bản đã điền để nộp.

### Chạy notebook

1. Mở file `.ipynb` trong VS Code.
2. Chọn **Select Kernel → Python Environments** và Python tại `.venv/bin/python` của thư mục `a1/`.
   Nếu chưa thấy, dùng mục nhập đường dẫn interpreter để chọn file này.
3. Chạy lần lượt 4 code cell từ trên xuống; nhập thông tin khi cell yêu cầu.

Đã cài extension `ms-toolsai.jupyter` và `ipykernel` trong `.venv/`. Việc chạy kiểm tra được thực hiện qua
kernel Jupyter; chưa thao tác chạy cell bằng giao diện VS Code. Phương án local trong đề không cần tài khoản Azure/Colab.

### Chạy file Python

Mở terminal tại `assignments/a1/`:

```bash
python3 solution.py
```

Nhập lần lượt 4 dòng, ví dụ:

```text
123
Xin chào
Python
Tôi đang học Python
```

| Câu | Kết quả cần nhận thấy |
|---|---|
| 1 | In phiên bản Python; phép kiểm tra `2 + 3` cho kết quả `5` |
| 2 | In `123` và kiểu `<class 'str'>`; `input()` chưa tự chuyển sang số |
| 3 | Dấu phẩy cho `Xin chào Python`; `+` cho `Xin chàoPython` vì không tự thêm khoảng trắng |
| 4 | In `Giá trị vừa nhập: Tôi đang học Python` |

Đọc lại phần `input()`, `print()` và `type()` trong [note L01](../../lectures/L01-python-foundations.md) khi cần đối chiếu.

## Quy định nộp bài

- Nộp **file code**; giảng viên chấp nhận file Python hoặc notebook, theo transcript 56:03–56:21.
- Trong file có comment họ tên và MSSV, theo transcript 53:27–53:32. Đã điền trong bản nộp local, không điền trong file tracked.
- Giảng viên nhấn mạnh tự code và hiểu code; có thể hỏi lại và trừ điểm nếu không nắm nội dung, theo 52:49–53:08 và 59:24–59:58.
- ❓ Mẫu tên file và giới hạn/số file upload trên LMS chưa có trong nguồn đã cung cấp.
- ❓ Người dùng đã nộp hay chưa, ngày nộp và điểm số chưa được xác nhận.

## Ghi chú và kết quả

| Mục | Thông tin |
|---|---|
| Hoàn thiện bài làm | **2026-10-25** — 4 câu đã có code và chạy kiểm tra |
| Kiểm tra notebook | Kernel Python 3.12.14 / ipykernel 7.4.0; 4 cell chạy tuần tự, execution count 1–4, không lỗi |
| Kiểm tra `.py` | 3 lượt: dữ liệu tiếng Việt, chuỗi số, chuỗi rỗng; bản nộp riêng cũng đã chạy thử |
| Ngày nộp thực tế | ❓ |
| Điểm | ❓ |
| Nhận xét | ❓ |

## Thư mục

| Thư mục | Công dụng |
|---|---|
| [`brief/`](brief/) | Đề LMS gốc — chỉ đọc |
| [`resources/`](resources/) | Tài liệu tham khảo |
| [`images/`](images/) | Ảnh quá trình làm bài, tên tiếng Anh mô tả nội dung |
| `submission/` | Hai file nộp đã điền thông tin — local only, được gitignore |
| `.venv/` | Môi trường Python và kernel Jupyter local — được gitignore |
