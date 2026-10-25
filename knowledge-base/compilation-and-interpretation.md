# Biên dịch và thông dịch (Compilation & interpretation)

**Xuất hiện ở:** [IE221 — L01](../semesters/2026-2027-S1/IE221-python-programming/lectures/L01-python-foundations.md) · [IT007 — L08](../semesters/2025-2026-S3/IT007-operating-systems/lectures/L08-memory-management.md).

Phần giải thích và ví dụ là **ngoài slide**, dùng tài liệu Python để làm rõ lời giảng IE221;
liên hệ IT007 nhằm phân biệt bước dịch mã với bước link/load.

---

## Mục lục

- [Một câu](#một-câu)
- [Analogy](#analogy)
- [Ví dụ nhỏ nhất](#ví-dụ-nhỏ-nhất)
- [Định nghĩa hình thức](#định-nghĩa-hình-thức)
- [Code](#code)
- [Khi nào dùng / không dùng](#khi-nào-dùng--không-dùng)
- [Nhầm lẫn thường gặp](#nhầm-lẫn-thường-gặp)
- [Liên quan](#liên-quan)
- [Nguồn](#nguồn)
- [Bảng so sánh](#bảng-so-sánh)

---

## Một câu

Viết ra yêu cầu chưa khiến máy làm được; cần có bước chuyển cách biểu diễn và cơ chế thực hiện yêu cầu đó.

## Analogy

Một công thức nấu ăn có thể được **chuyển thành phiếu thao tác cho bếp**, rồi người bếp **thực hiện từng thao tác**.
Phiếu thao tác tương ứng với đầu ra của compiler; người thực hiện tương ứng với interpreter.
Hai vai trò có thể nằm trong cùng một quy trình.

*Chỗ analogy vỡ:* compiler/interpreter tuân theo quy tắc hình thức; chúng không tự hiểu ý định hay sửa yêu cầu như người đầu bếp.

## Ví dụ nhỏ nhất

Với CPython, xét `result = 7 / 2`:

| Bước | Đầu vào | Kết quả quan sát |
|---|---|---|
| 1. `compile()` | Chuỗi mã nguồn | Một code object, chưa thực hiện phép gán |
| 2. `exec()` | Code object và namespace | Thực thi mã, gắn `result` với `3.5` |
| 3. Đọc namespace | Tên `result` | Nhận giá trị `3.5` |

```mermaid
flowchart LR
  S["Source Python"] -->|"compile"| B["Code object chứa bytecode"]
  B -->|"exec"| I["CPython interpreter thực thi"]
  I --> R["result = 3.5"]
```

Bytecode là tập lệnh cho interpreter của implementation; **không phải mã máy mà CPU trực tiếp hiểu**.
Interpreter cũng là chương trình đang chạy trên máy thật.

## Định nghĩa hình thức

**Compilation:** chuyển chương trình từ một biểu diễn nguồn sang biểu diễn đích theo quy tắc của ngôn ngữ.
Đích có thể là mã máy hoặc biểu diễn trung gian; không bắt buộc là executable.

**Interpretation:** thực thi hành vi của chương trình thông qua một interpreter.
Một hệ thống có thể compile trước rồi interpret kết quả; hai khái niệm không loại trừ nhau.

Tài liệu Python mô tả `compile()`:

> “Compile the source into a code or AST object.” — [Built-in Functions](https://docs.python.org/3/library/functions.html#compile)

Python Glossary mô tả bytecode:

> “Python source code is compiled into bytecode, the internal representation of a Python program in the CPython interpreter.” — [bytecode](https://docs.python.org/3/glossary.html#term-bytecode)

**Phạm vi:** pipeline ví dụ là **CPython**; không khẳng định mọi implementation Python đều có cơ chế bên trong giống nhau.
Chỉ biết một ngôn ngữ có compiler hay interpreter chưa đủ để kết luận tốc độ của chương trình cụ thể.

## Code

Ví dụ tự đặt, Python 3, không cần thư viện ngoài:

```python
source = "result = 7 / 2"
code = compile(source, "<vi-du>", "exec")
namespace = {}
exec(code, namespace)
print(type(code).__name__)
print(namespace["result"])
```

Đã chạy bằng demo dùng chung, từ root repo:

```bash
python3 semesters/2026-2027-S1/IE221-python-programming/code/L01/python-basics.py --demo translation
```

Kết quả: `code`, rồi `3.5`. `compile()` tạo code object; `exec()` mới thực thi phép gán trong source.

## Khi nào dùng / không dùng

| Dùng để | Chưa đủ để |
|---|---|
| Phân biệt lỗi khi xử lý source với lỗi lúc thực thi | Khẳng định ngôn ngữ nào luôn nhanh hơn |
| Hiểu vì sao CPython có bytecode dù thường được gọi là interpreted | Kết luận bytecode chạy trực tiếp trên mọi CPU |
| Nhận diện compiler, interpreter trong pipeline cụ thể | Suy ra cách mọi implementation vận hành |

## Nhầm lẫn thường gặp

- “Đã compile thì đầu ra phải là mã máy” → đầu ra có thể là bytecode hoặc biểu diễn khác.
- “Python interpreted nên không compile” → CPython có bước compile thành bytecode.
- “Compile, link và load là một” → đó là các vai trò khác nhau. Trong mô hình chương trình native của IT007 L08,
  linker ghép module, loader đưa chương trình vào bộ nhớ; không nên ép nguyên mô hình đó lên mọi runtime.

## Liên quan

- [IE221 — L01, ngôn ngữ lập trình và chương trình dịch](../semesters/2026-2027-S1/IE221-python-programming/lectures/L01-python-foundations.md) — nguồn khởi phát và link quay lại buổi học.
- [IT007 — L08, quản lý bộ nhớ](../semesters/2025-2026-S3/IT007-operating-systems/lectures/L08-memory-management.md) — mục 2/3 có pipeline compile → link → load và address binding.

## Nguồn

- IE221, [transcript L01, 2026-10-19](../semesters/2026-2027-S1/IE221-python-programming/lectures/_raw/L01.txt), **05:07–06:21**: giới thiệu chương trình dịch; không lấy thuật ngữ ASR lỗi làm định nghĩa chuẩn.
- [Python Built-in Functions — compile/exec](https://docs.python.org/3/library/functions.html#compile).
- [Python Glossary — bytecode](https://docs.python.org/3/glossary.html#term-bytecode) và [interpreted](https://docs.python.org/3/glossary.html#term-interpreted).
- IT007 L08 là liên hệ giữa các môn, không phải lời giảng IE221. Các nguồn Python đã đối chiếu ngày **2026-10-25**.

## Bảng so sánh

| Vai trò | Việc chính | Trong ví dụ CPython |
|---|---|---|
| Compiler | Chuyển biểu diễn chương trình | Source → code object chứa bytecode |
| Interpreter | Thực thi hành vi chương trình | Thực thi code object, tạo binding `result` |
| Linker / loader | Ghép module / nạp chương trình trong mô hình native | Không được minh họa bởi ví dụ `compile()` / `exec()` này |
