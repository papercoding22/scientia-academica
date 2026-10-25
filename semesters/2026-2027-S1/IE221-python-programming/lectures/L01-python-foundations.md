# L01 — Nền tảng Python và tổ chức môn học (Python foundations)

| | |
|---|---|
| Môn | IE221 — Kỹ thuật lập trình Python |
| Buổi / ngày | **01 · 2026-10-19** — người dùng xác nhận ngày học vào 2026-10-25 |
| Giảng viên | Nghi Hoàng Khoa |
| Transcript | [`_raw/L01.txt`](_raw/L01.txt), từ 00:03 đến 62:19; giữ nguyên bản người dùng cung cấp |
| Slide / giáo trình | Chưa có file trong [`materials/`](../materials/) tại lúc xử lý |
| Bài tập | [BT 01 — T028](../assignments/a1/README.md), hạn **2026-10-20 22:00** |
| Mốc nhóm | **T029** — hoàn thiện đăng ký nhóm, hạn **2026-10-26**, giờ chốt ❓ |

**Cách đọc nguồn:** `[T mm:ss–mm:ss]` chỉ lời giảng trong transcript; mốc phút trên 59 được giữ theo file gốc.
`[P1]`–`[P6]`, `[J]` là tài liệu chính thức được liệt kê ở mục Nguồn. Phần giải thích, ví dụ và code tự đặt
đều ghi **ngoài slide**; không coi chúng là lời giảng viên hay đề bài được giao. Transcript có lỗi nhận dạng,
đặc biệt ở tên riêng, số người trong nhóm và các đoạn im lặng 18:21–45:31.

---

## Mục lục

- [Tóm tắt một đoạn](#tóm-tắt-một-đoạn)
- [Gốc rễ của cả buổi](#gốc-rễ-của-cả-buổi)
- [Nội dung chính](#nội-dung-chính)
  - [1. Ngôn ngữ lập trình và chương trình dịch (Programming language & translator)](#1-ngôn-ngữ-lập-trình-và-chương-trình-dịch-programming-language--translator)
  - [2. Python 3 và phạm vi ứng dụng (Python 3 & applications)](#2-python-3-và-phạm-vi-ứng-dụng-python-3--applications)
  - [3. Môi trường phát triển và notebook (IDE & notebook)](#3-môi-trường-phát-triển-và-notebook-ide--notebook)
  - [4. Tên, phép gán và kiểu dữ liệu (Name binding, assignment & type)](#4-tên-phép-gán-và-kiểu-dữ-liệu-name-binding-assignment--type)
  - [5. Nhập, xuất và kiểm tra kiểu (Built-in input, output & type inspection)](#5-nhập-xuất-và-kiểm-tra-kiểu-built-in-input-output--type-inspection)
  - [6. Chú thích và cấu trúc khối lệnh (Comments & indentation)](#6-chú-thích-và-cấu-trúc-khối-lệnh-comments--indentation)
- [Bảng tổng hợp](#bảng-tổng-hợp)
- [Sơ đồ](#sơ-đồ)
- [Gợi ý thi](#gợi-ý-thi)
- [Deadline phát sinh](#deadline-phát-sinh)
- [Chỗ chưa rõ](#chỗ-chưa-rõ)
- [Liên kết](#liên-kết)
- [Nguồn](#nguồn)
- [Tự kiểm tra](#tự-kiểm-tra)

---

## Tóm tắt một đoạn

Buổi đầu nối việc viết mã với cách chương trình được dịch và thực thi, rồi giới thiệu Python 3, môi trường làm việc
và các thao tác nền: gán tên, nhập/xuất, kiểm tra kiểu, comment và indentation. Với dev đã biết lập trình, phần cần
chú ý là **tên gắn với object**, `input()` trả về `str`, và indentation quyết định cấu trúc chương trình.
Môn có **10 buổi**, dự kiến 8 buổi học 10 chương và 2 buổi cho đồ án; **không thi**, điểm quá trình 50% và đồ án 50%
`[T 00:59–01:17; 01:50–02:07]`. Cuối buổi giao BT 01 cá nhân; đề và hạn chính xác đã được đối chiếu với LMS.

## Gốc rễ của cả buổi

**Chuỗi suy luận dưới đây là diễn giải ngoài slide**, không phải trích lời giảng viên.

```mermaid
flowchart TD
  A["Con người cần mô tả công việc cho máy"] --> B["Ngôn ngữ lập trình và chương trình dịch"]
  B --> C["Python 3 cần một môi trường thực thi"]
  C --> D["Notebook hoặc IDE tổ chức việc viết và chạy"]
  D --> E["Tên gắn với object để giữ kết quả"]
  E --> F["Nhập, xuất và kiểm tra kiểu để xử lý dữ liệu đúng"]
  F --> G["Indentation giữ đúng khối lệnh; comment ghi ý định"]
```

## Nội dung chính

### 1. Ngôn ngữ lập trình và chương trình dịch (Programming language & translator)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** con người viết ý định, còn CPU thực thi các lệnh của kiến trúc máy.
- **Vấn đề gốc:** một dòng dễ đọc như `result = 7 / 2` chưa phải lệnh máy của CPU.
- **Sự thật nền:** CPU có tập lệnh cụ thể; mã nguồn cần được xử lý theo quy tắc ngôn ngữ.
- **Suy luận:** cần một lớp chuyển đổi/thực thi nối mã nguồn với hành vi trên máy.
- **Nếu thiếu lớp đó:** tệp văn bản chứa phép tính vẫn chỉ là dữ liệu, chưa tạo ra kết quả 3.5.

**Trong bài giảng:** chương trình dịch nằm giữa mã nguồn và việc thực thi `[T 05:07–06:21]`.
**Định nghĩa đối chiếu — ngoài slide:** Python mô tả `compile()` là:
> “Compile the source into a code or AST object.” `[P2]`

Compiler chuyển một biểu diễn chương trình sang biểu diễn khác; interpreter thực thi hành vi chương trình.
Hai cách có thể cùng tồn tại. Trong CPython, mã nguồn được biên dịch thành bytecode rồi được interpreter thực thi
`[P5]`. **Bytecode không đồng nghĩa mã máy của CPU**; từ “by code” ở `[T 06:18]` không đủ rõ để dùng làm định nghĩa.

| Các mức được giảng viên giới thiệu | Ý cần giữ | Nguồn |
|---|---|---|
| Machine code | Gần phần cứng, biểu diễn bằng bit | `[T 08:19–08:52]` |
| Assembly | Dùng tên lệnh dễ nhớ hơn mã bit | `[T 08:55–09:32]` |
| Ngôn ngữ bậc cao | Mô tả thuật toán gần cách diễn đạt của con người hơn | `[T 09:36–10:22]` |
| Ngôn ngữ hướng tác vụ, ví dụ SQL | Nêu yêu cầu xử lý dữ liệu ở mức cao | `[T 10:26–11:25]` |
| Công cụ AI tạo code | Giảng viên liên hệ với cách mô tả yêu cầu bằng ngôn ngữ tự nhiên | `[T 11:28–11:56]` |

> ❓ **CẦN XÁC MINH:** phần “thế hệ thứ năm” đang là cách liên hệ trong lời giảng; chưa có slide để đối chiếu.
> Không đồng nhất mọi công cụ AI tạo code với định nghĩa chuẩn của fifth-generation programming language.

#### 💡 Giải thích dễ hiểu

**Trực giác:** cần một người chuyển bản yêu cầu thành các bước máy làm được.
**Analogy:** thực đơn ghi món ăn → người bếp diễn giải → dụng cụ và thao tác nấu thực hiện món ăn.
*Chỗ analogy vỡ:* compiler và interpreter làm theo quy tắc hình thức, không tự suy đoán ý người viết như người đầu bếp.

**Ví dụ tự đặt — ngoài slide:** `result = 7 / 2` → code object → thực thi → `result` nhận 3.5.

#### 💻 Code & thực tế

Chạy từ root repo:
```bash
python3 semesters/2026-2027-S1/IE221-python-programming/code/L01/python-basics.py --demo translation
```
Kết quả đã chạy: `code`, rồi `3.5`. Code dùng `compile()` và `exec()` để tách hai bước quan sát được.
**Trong production — ngoài slide:** cần phân biệt lỗi ở bước dịch và lỗi khi chạy, thay vì quy mọi lỗi cho “Python không hiểu code”.

#### ✍️ Bài tập

**Bài tự đặt · Hiểu:** một chương trình vừa có compiler vừa có interpreter có mâu thuẫn không?
> 🔑 **Kiến thức mở khoá:** đầu ra của compiler có thể là biểu diễn trung gian, không nhất thiết là executable chứa mã máy.
<details><summary>Hướng giải</summary>

Không. CPython là ví dụ: source → bytecode → interpreter. Ví dụ `translation` đã chạy minh họa bước tạo code object rồi thực thi.

</details>

**Chốt mục:** phân biệt **mã nguồn, bytecode, mã máy**; xem thêm [note dùng chung](../../../../knowledge-base/compilation-and-interpretation.md).

### 2. Python 3 và phạm vi ứng dụng (Python 3 & applications)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** cùng một đoạn mã cần có cách hiểu nhất quán khi được chạy.
- **Vấn đề gốc:** khác phiên bản ngôn ngữ có thể khác hành vi, dù biểu thức nhìn giống nhau.
- **Sự thật nền:** phiên bản quyết định ngữ nghĩa; runtime cụ thể thực hiện ngữ nghĩa đó.
- **Suy luận:** xác định Python 3 và môi trường thực thi trước khi so sánh kết quả.
- **Nếu bỏ qua:** lấy kết quả chia số nguyên từ Python 2 để dự đoán Python 3 sẽ sai.

Giảng viên chọn **Python 3.x**, đối chiếu Python 2 với Python 3 qua Unicode và phép chia
`[T 12:23–13:11]`. Theo Python 3, `/` thực hiện phép chia thông thường; `//` là floor division `[P3]`.
Ví dụ số dương trong buổi: `7 / 2` là `3.5`; `7 // 2` là `3`.

Python được liên hệ với backend, dữ liệu, AI, tự động hóa và ứng dụng desktop `[T 13:14–15:30; 57:27–57:55]`.
Đây là các phạm vi ứng dụng, không phải khẳng định mọi công việc trong đó đều phải dùng Python.
Các tên framework, mốc lịch sử và con số thu nhập trong transcript chưa đủ rõ để chép thành dữ kiện chuẩn.

#### 💡 Giải thích dễ hiểu

**Trực giác:** biết đúng bộ luật đang dùng trước khi phán kết quả đúng hay sai.
**Analogy:** cùng một nước đi nhưng hai phiên bản luật chơi có thể xử lý khác nhau.
*Chỗ analogy vỡ:* ngữ nghĩa Python do đặc tả ngôn ngữ quy định; không thể tự chọn luật tùy ý trong một lần chạy.

| Biểu thức Python 3 | Kết quả | Ý nghĩa |
|---|---:|---|
| `7 / 2` | `3.5` | Phép chia thông thường |
| `7 // 2` | `3` | Floor division với hai toán hạng nguyên |

#### 💻 Code & thực tế

Chạy script trên với `--demo python3`; kết quả đã chạy lần lượt là `Việt Nam`, `3.5`, `3`.
**Trong production — ngoài slide:** ghi phiên bản/runtime của project để người khác tái hiện được môi trường; không lấy biểu đồ tuyển dụng cũ làm thông tin thị trường hiện tại.

#### ✍️ Bài tập

**Bài tự đặt · Hiểu:** muốn giữ phần lẻ của `7` chia `2` trong Python 3 thì chọn `/` hay `//`?
> 🔑 **Kiến thức mở khoá:** hai toán tử có ngữ nghĩa khác nhau, không phải hai cách viết của cùng phép toán.
<details><summary>Hướng giải</summary>

Chọn `/`, được 3.5. Chọn `//` với hai số nguyên dương này được 3. Hai kết quả đã được chạy kiểm tra.

</details>

**Chốt mục:** dùng Python 3; đừng hiểu `//` là “cắt phần lẻ” cho mọi trường hợp số âm.

### 3. Môi trường phát triển và notebook (IDE & notebook)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** việc soạn mã và việc thực thi mã là hai vai trò khác nhau.
- **Vấn đề gốc:** đổi giao diện soạn thảo không tự đổi ngôn ngữ hoặc runtime đang chạy.
- **Sự thật nền:** IDE hỗ trợ soạn thảo/debug/project; notebook cần một kernel để chạy cell.
- **Suy luận:** chọn công cụ thuận tiện nhưng vẫn kiểm tra kernel, môi trường và thứ tự thực thi.
- **Nếu bỏ qua:** notebook nhìn đúng từ trên xuống vẫn có thể giữ giá trị từ lần chạy cell trước.

Giảng viên giới thiệu terminal, IDE, notebook và Colab; khuyến khích notebook hoặc VS Code,
có thể dùng Colab khi máy yếu `[T 15:49–17:25]`. Nội dung LMS còn nêu PyCharm, Jupyter Notebook/Lab và các lựa chọn ở BT 01.

**Định nghĩa đối chiếu — ngoài slide:**
> “Kernels are programming language specific processes that run independently and interact with the Jupyter Applications and their user interfaces.” `[J]`

Một notebook gồm các cell được gửi cho kernel. Trạng thái trong kernel phụ thuộc **thứ tự chạy thực tế**;
diễn giải về trạng thái cell dưới đây là phần bổ sung, không phải nội dung đã ghi rõ trong transcript.

#### 💡 Giải thích dễ hiểu

**Trực giác:** trang giấy và nơi thực hiện phép tính là hai thứ khác nhau.
**Analogy:** các cell là những phiếu việc, kernel là người giữ sổ kết quả; gửi lại một phiếu không tự làm lại các phiếu khác.
*Chỗ analogy vỡ:* kernel thực thi mã chính xác theo lệnh; không tự đoán cell nào bạn muốn cập nhật theo.

| Lần chạy | Cell | Trạng thái sau chạy |
|---|---|---|
| 1 | `x = 1` | `x = 1` |
| 2 | `y = x + 1` | `x = 1`, `y = 2` |
| 3 | `x = 10` | `x = 10`, `y` vẫn là `2` |
| 4 | Chạy lại `y = x + 1` | `x = 10`, `y = 11` |

#### 💻 Code & thực tế

`--demo notebook` **mô phỏng namespace dùng chung bằng Python**, không cần cài Jupyter.
Kết quả đã chạy: `10 2`, `10 11`, `NameError` sau khi thử đọc `x` trong namespace mới.
**Trong production — ngoài slide:** restart kernel và chạy toàn bộ cell theo thứ tự giúp phát hiện phụ thuộc vào trạng thái cũ.

#### ✍️ Bài tập

**Bài tự đặt · Phân tích:** sau lần chạy thứ 3 trong bảng, có thể kết luận `y = 11` chỉ vì cell chứa `y = x + 1` nằm dưới cell `x` không?
> 🔑 **Kiến thức mở khoá:** vị trí hiển thị không thay thế thứ tự thực thi và trạng thái kernel.
<details><summary>Hướng giải</summary>

Không. `y` vẫn bằng 2 cho đến khi cell tính `y` được chạy lại; bảng trace và ví dụ đã chạy cho cùng kết quả.

</details>

**Chốt mục:** IDE/notebook là công cụ; kernel/runtime mới thực hiện mã.

### 4. Tên, phép gán và kiểu dữ liệu (Name binding, assignment & type)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** chương trình cần dùng lại các kết quả đã tính.
- **Vấn đề gốc:** phải có cách tham chiếu một giá trị ở những lệnh sau.
- **Sự thật nền:** Python biểu diễn dữ liệu bằng object; tên có thể được gắn rồi gắn lại với object.
- **Suy luận:** phép gán tạo/thay đổi binding, còn kiểu dữ liệu thuộc về object đang được tham chiếu.
- **Nếu hiểu sai:** dễ tưởng đổi `value` sang chuỗi cũng làm mọi tên khác từng trỏ tới số 7 đổi theo.

**Định nghĩa chuẩn — ngoài slide:**
> “Names refer to objects. Names are introduced by name binding operations.” `[P1]`

Giảng viên giới thiệu phép gán không cần khai báo kiểu trước, `del` và quy tắc đặt tên `[T 46:28–48:33]`.
`del name` xóa binding của tên; **không có nghĩa lập tức xóa object khi còn tên khác tham chiếu** `[P4]`.

Với các tên ASCII dùng trong ví dụ: phân biệt hoa/thường; có thể dùng chữ, số, `_`; không bắt đầu bằng số;
không có khoảng trắng, `+`, `$`; không trùng keyword. `score` và `Score` là hai tên khác nhau `[T 47:38–48:22; P3]`.
Python còn hỗ trợ nhiều identifier Unicode; “chỉ được dùng chữ ASCII” không phải quy tắc tổng quát.

#### 💡 Giải thích dễ hiểu

**Trực giác:** đổi nhãn đang chỉ vào đâu không đồng nghĩa sửa mọi thứ từng mang nhãn đó.
**Analogy:** hai thẻ tên cùng chỉ một ngăn; chuyển một thẻ sang ngăn khác không kéo thẻ còn lại theo.
*Chỗ analogy vỡ:* object không phải chiếc hộp vật lý; aliasing với object mutable còn liên quan các thao tác sửa nội dung, chưa học sâu ở buổi này.

```text
value = 7; alias = value:       value ─┐
                                     ├──> object 7 (int)
                               alias ┘
value = "bảy":                 value ───> object "bảy" (str)
                               alias ───> object 7 (int)
del value:                     alias ───> object 7 vẫn được tham chiếu
```

#### 💻 Code & thực tế

`--demo binding` đã cho `str int`, `7`, `NameError` theo thứ tự.
`--demo identifiers` đã xác nhận `score`, `Score`, `score_2` hợp lệ; `2score`, `for` không hợp lệ.
**Trong production — ngoài slide:** theo dõi kiểu của object tại ranh giới nhập dữ liệu; tên biến dễ đọc không bảo đảm object có kiểu bạn mong đợi.

#### ✍️ Bài tập

**Bài tự đặt · Phân tích:** trong sơ đồ trên, sau `del value`, đọc `alias` có lỗi không? Đọc `value` thì sao?
> 🔑 **Kiến thức mở khoá:** mỗi binding được quản lý riêng; xóa một tên không xóa binding của tên khác.
<details><summary>Hướng giải</summary>

`alias` vẫn là 7; đọc `value` gây `NameError`. Đây cũng là kết quả thực chạy của demo `binding`.

</details>

**Chốt mục:** **tên → object → kiểu của object**; tránh biến analogy “hộp chứa” thành khẳng định Python giữ kiểu cố định cho tên.

### 5. Nhập, xuất và kiểm tra kiểu (Built-in input, output & type inspection)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** chương trình nhận dữ liệu người dùng và đưa kết quả ra ngoài.
- **Vấn đề gốc:** hình thức hiển thị giống nhau chưa bảo đảm hai giá trị có cùng kiểu.
- **Sự thật nền:** `input()` trả chuỗi; toán tử xử lý theo kiểu object, không theo ý người nhập.
- **Suy luận:** kiểm tra kiểu trước khi chọn thao tác; phân biệt hiển thị nhiều object với nối string.
- **Nếu bỏ qua:** thấy ký tự `7` trên màn hình rồi dùng nó như số có thể gây kết quả sai hoặc `TypeError`.

Giảng viên giới thiệu `print()`, `input()`, hàm kiểm tra kiểu và hai cách kết hợp chuỗi `[T 48:33–49:43]`.
Từ “style/size” trong transcript được đối chiếu theo chức năng kiểm tra kiểu và tài liệu chính thức là **`type()`**.

**Định nghĩa chuẩn — ngoài slide:**
> “With one argument, return the type of an object.” — `type()` `[P2]`

| Hàm / thao tác | Ý nghĩa cần nhớ |
|---|---|
| `input(prompt)` | Đọc một dòng, bỏ newline cuối và trả `str`; không tự biến chữ số thành số |
| `print(a, b)` | Hiển thị các object, mặc định ngăn bằng một dấu cách |
| `a + b` với hai `str` | Tạo string nối liền; không tự thêm dấu cách |
| `type(value)` | Trả type object, ví dụ `<class 'str'>`; không thay đổi kiểu dữ liệu |

#### 💡 Giải thích dễ hiểu

**Trực giác:** nhìn giống số chưa có nghĩa bên trong đã là số.
**Analogy:** tờ phiếu ghi “7” là chữ trên giấy; muốn dùng như số lượng phải hiểu và chuyển nó theo đúng quy tắc.
*Chỗ analogy vỡ:* Python không tự suy luận ý nghĩa tờ phiếu; kiểu `str` là thông tin của object, không phải nhận xét bằng mắt.

| Giá trị / biểu thức tự đặt | Kết quả |
|---|---|
| `type("7").__name__` | `str` |
| `print("A", "B")` | `A B` |
| `print("A" + "B")` | `AB` |
| `"Điểm: " + 7` | `TypeError` |

#### 💻 Code & thực tế

`--demo builtins` dùng dữ liệu cố định để tập trung vào khác biệt kiểu và cách hiển thị.
Kết quả đã chạy: `Điểm: 7`, `str`, `A B`, `AB`, `TypeError`.
**Trong production — ngoài slide:** dữ liệu từ giao diện/API cũng cần kiểm tra và chuyển kiểu theo hợp đồng đầu vào; hình thức hiển thị không thay cho validation.

#### ✍️ Bài tập

**Bài tự đặt · Hiểu:** `print("Điểm:", 7)` và `print("Điểm:" + 7)` có cùng hành vi không?
> 🔑 **Kiến thức mở khoá:** `print()` nhận nhiều object; còn phép `+` được thực hiện trước khi gọi hàm và phải hợp lệ theo kiểu.
<details><summary>Hướng giải</summary>

Không. Cách đầu hiển thị `Điểm: 7`; cách sau lỗi `TypeError` ngay khi tính phép cộng. Hai hành vi đã được chạy kiểm tra.

</details>

**Chốt mục:** dấu `,` phân tách đối số; dấu `+` thực hiện một phép toán trước khi `print()` chạy.

### 6. Chú thích và cấu trúc khối lệnh (Comments & indentation)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** người đọc cần biết ý định, còn trình xử lý cần biết lệnh nào cùng một khối.
- **Vấn đề gốc:** ghi chú không được trở thành lệnh; lệnh dưới `if` phải có phạm vi rõ ràng.
- **Sự thật nền:** `#` bắt đầu comment ngoài string; indentation tham gia xác định nhóm statement.
- **Suy luận:** comment phục vụ người đọc, indentation tham gia ngữ nghĩa chương trình.
- **Nếu nhầm:** lệch lề có thể làm code lỗi hoặc đổi nhánh mà một lệnh thuộc về.

**Định nghĩa chuẩn — ngoài slide:**
> “A comment starts with a hash character (#) that is not part of a string literal” `[P3]`.

Python dùng mức indentation để nhóm statement `[P3]`. **4 spaces mỗi cấp là khuyến nghị PEP 8**, không phải
khẳng định parser chỉ chấp nhận đúng 4 spaces `[P6]`. Dùng spaces nhất quán; không trộn tab và spaces tùy tiện.
Trong buổi, giảng viên nói về comment, thụt lề, lỗi indentation và khuyên không ghép nhiều statement bằng `;`
khi trình bày code vì khó bảo trì `[T 49:43–51:47]`.

#### 💡 Giải thích dễ hiểu

**Trực giác:** cách xếp dòng cho biết việc nào thuộc cùng một nhóm điều kiện.
**Analogy:** danh sách việc có mục con; việc thụt vào dưới mục “nếu trời mưa” mới phụ thuộc điều kiện đó.
*Chỗ analogy vỡ:* trên giấy lệch lề đôi khi vẫn đoán được ý; Python xử lý theo cấu trúc cú pháp thực tế.

```python
x = 1
if x > 0:
    print("Dương")
    print("Trong khối")
print("Ngoài khối")
```

| Bước | `x > 0` | Lệnh được chạy |
|---|---|---|
| 1 | `True` | Hai lệnh cùng thụt vào dưới `if` |
| 2 | Không còn phụ thuộc điều kiện | Lệnh `print("Ngoài khối")` |

#### 💻 Code & thực tế

`--demo blocks` đã in `Dương`, `Trong khối`, `Ngoài khối`; sau đó bắt được `IndentationError`
ở ví dụ thiếu thụt lề. Code hoàn chỉnh: [`../code/L01/python-basics.py`](../code/L01/python-basics.py).
**Trong production — ngoài slide:** formatter giữ style đồng nhất; review vẫn phải kiểm tra lệnh có thuộc đúng nhánh hay không.

#### ✍️ Bài tập

**Bài tự đặt · Vận dụng:** nếu đổi `x = 1` thành `x = -1`, ba dòng output trên còn dòng nào?
> 🔑 **Kiến thức mở khoá:** chỉ các lệnh trong khối `if` phụ thuộc điều kiện; lệnh cuối nằm ngoài khối.
<details><summary>Hướng giải</summary>

`-1 > 0` là `False`, nên bỏ hai lệnh trong khối và chỉ in `Ngoài khối`.

</details>

**Chốt mục:** indentation là cấu trúc, không chỉ trang trí; 4 spaces là style được khuyến nghị.

## Bảng tổng hợp

| Phân biệt | Điều cần giữ | Bẫy |
|---|---|---|
| Source / bytecode / machine code | Ba biểu diễn khác nhau | Gọi mọi mã nhị phân là bytecode |
| Python / IDE / kernel | Ngôn ngữ / công cụ / nơi thực thi | Đổi editor rồi tưởng đã đổi runtime |
| Tên / object / kiểu | Tên tham chiếu object; object có kiểu | Nghĩ tên có kiểu cố định hoặc `del` xóa mọi alias |
| `input()` / `type()` | Nhận `str` / quan sát kiểu | Tưởng `type()` chuyển kiểu |
| Dấu `,` / `+` | Nhiều đối số / phép nối trước khi in | Bỏ qua khoảng trắng hoặc lỗi kiểu |
| Comment / indentation | Giải thích ý định / xác định khối | Tưởng thụt lề chỉ để đẹp |

## Sơ đồ

```text
Mã nguồn → bước dịch/thực thi → object và tên trong môi trường chạy
                               ↑                         ↓
                        input(): str               print(): hiển thị
                               └──── type(): quan sát ───┘
Indentation quyết định statement thuộc khối nào ở toàn bộ luồng trên.
```

## Gợi ý thi

**Không có câu nào xác nhận một chủ đề “sẽ thi”.** Giảng viên nói rõ **không thi, dùng đồ án**
`[T 01:05–01:17]`. Vì vậy không gán nhãn “chắc chắn ra đề” cho nội dung kỹ thuật của buổi.

**Lời dặn ảnh hưởng đánh giá:** tự viết và hiểu code để đọc/kiểm tra code do AI tạo; giảng viên có thể hỏi lại,
trừ điểm nếu không nắm kiến thức `[T 52:49–53:08; 59:24–59:58]`. Đã ghi ở mục 3/4 của
[`IMPORTANT_NOTES.md`](../IMPORTANT_NOTES.md); đây là yêu cầu hiểu bài, không phải tuyên bố cấm AI hoàn toàn.

## Deadline phát sinh

| Task / việc | Mốc tuyệt đối | Nguồn và phạm vi |
|---|---|---|
| **T028 — BT 01 cá nhân** | **2026-10-20 22:00** | LMS người dùng cung cấp; mở 2026-10-19 00:00; trạng thái nộp ❓ |
| **T029 — hoàn thiện đăng ký nhóm** | **2026-10-26**, giờ ❓ | `[T 02:48–02:50]`: một tuần kể từ buổi học 2026-10-19; trạng thái hoàn tất ❓ |
| Thực hành môi trường, ghi phím tắt vào chat | 30 phút trong buổi **2026-10-19** | `[T 18:04–18:21]`; hoạt động tại lớp, không phải hạn nộp ngoài buổi học |
| Mở đăng ký đề tài đồ án | Buổi sau, dự kiến **2026-10-26** theo thời khóa biểu | `[T 58:58–60:05]`; là mốc mở đăng ký, **chưa có hạn cuối** |

T028/T029 đã có trong [`admin/tasks-2026-2027-S1.md`](../../../../admin/tasks-2026-2027-S1.md).
T028 nằm trong nhóm quá hạn do ngày chốt đã qua và **chưa xác minh trạng thái nộp**, không khẳng định người dùng chưa nộp.
Hai dòng lịch thi khởi tạo **T023/T024** đã được ghi rõ không áp dụng theo lời giảng viên và giữ làm lịch sử.

## Chỗ chưa rõ

> ❓ **CẦN XÁC MINH:** số thành viên tối đa. `[T 02:36]` nhận dạng “10 bạn một nhóm”, còn `[T 04:01]`
> lại là “tối ... 30 người”; chưa chọn một con số làm quy định. `[T 04:09]` nói tối thiểu một người nhưng cũng cần đối chiếu thông báo nhóm.

- ❓ Tỷ lệ riêng của điểm danh, bài cá nhân và bài nhóm bên trong **50% quá trình**; điều kiện đạt/dự bảo vệ.
- ❓ Giờ chốt T029, link đăng ký nhóm, kết quả đăng ký của người dùng.
- ❓ Mẫu tên file nộp BT 01, trạng thái nộp/điểm T028; chưa có file bài làm.
- ❓ Đề tài, rubric và hạn cuối đồ án. Các ví dụ web, game, thời tiết, ứng dụng desktop chỉ là gợi ý, chưa phải đề tài đã chốt.
- ❓ Địa chỉ Gmail giảng viên, các mốc lịch sử Python, số liệu thị trường, tên một số công cụ trong bản nhận dạng.
- Phạm vi note: chỉ dựa trên transcript người dùng cung cấp đến **62:19**; không bổ sung lời giảng từ kết quả nhận dạng video chưa được xác minh.

## Liên kết

- [Thông tin môn](../README.md) · [Ghi chú quan trọng](../IMPORTANT_NOTES.md).
- [BT 01 — T028](../assignments/a1/README.md) · [đề LMS gốc](../assignments/a1/brief/bt01-lms.txt).
- [Flashcard L01](../exam-prep/flashcards.md) · [CSV Anki](../exam-prep/flashcards.csv).
- [Biên dịch và thông dịch](../../../../knowledge-base/compilation-and-interpretation.md) — note dùng chung.

## Nguồn

- **[T]** [Transcript gốc `_raw/L01.txt`](_raw/L01.txt); ngày học được người dùng xác nhận **2026-10-19**.
- **[LMS]** [BT 01](../assignments/a1/brief/bt01-lms.txt), nội dung người dùng cung cấp ngày **2026-10-25**.
- **[P1]** [Python Language Reference — Naming and binding](https://docs.python.org/3/reference/executionmodel.html#naming-and-binding).
- **[P2]** [Python — Built-in Functions](https://docs.python.org/3/library/functions.html): `compile`, `input`, `print`, `type`.
- **[P3]** [Python — Lexical analysis](https://docs.python.org/3/reference/lexical_analysis.html): tên, comment, indentation;
  [phép nhân/chia](https://docs.python.org/3/reference/expressions.html#binary-arithmetic-operations) cho `/` và `//`.
- **[P4]** [Python — Simple statements](https://docs.python.org/3/reference/simple_stmts.html): assignment và `del`.
- **[P5]** [Python Glossary — bytecode / interpreted](https://docs.python.org/3/glossary.html#term-bytecode).
- **[P6]** [PEP 8 — Indentation](https://peps.python.org/pep-0008/#indentation).
- **[J]** [Jupyter — Kernels](https://docs.jupyter.org/en/latest/projects/kernels.html#kernels).

Các nguồn đối chiếu ngoài transcript được kiểm tra ngày **2026-10-25**. Chúng phục vụ làm rõ khái niệm,
không thay thế bằng chứng về nội dung, quy định hay deadline do giảng viên công bố.

## Tự kiểm tra

**1.** Vì sao nói “Python thông dịch” không có nghĩa CPython không có bước biên dịch?
<details><summary>Đáp án</summary>

CPython biên dịch source thành bytecode rồi interpreter thực thi bytecode; compiler và interpreter có thể nằm trong cùng pipeline.

</details>

**2.** Notebook đã chạy `x = 1`, `y = x + 1`, rồi `x = 10`. `y` là bao nhiêu và làm sao có `y = 11`?
<details><summary>Đáp án</summary>

`y` vẫn là 2; phải chạy lại cell `y = x + 1` sau khi `x` thành 10. Đây là khác biệt giữa thứ tự hiển thị và thứ tự thực thi.

</details>

**3.** Sau `a = 7; b = a; a = "bảy"; del a`, `b` có giá trị và kiểu gì? Đọc `a` có kết quả gì?
<details><summary>Đáp án</summary>

`b` vẫn là 7, kiểu `int`; đọc `a` gây `NameError`. Gán lại và xóa tên `a` không thay binding của `b`.

</details>

**4.** Người dùng nhập ký tự `7` qua `input()`. Vì sao `print("Điểm:", value)` có thể chạy còn `"Điểm:" + 7` thì lỗi?
<details><summary>Đáp án</summary>

`input()` trả `str`; `print()` nhận nhiều object để hiển thị. Còn phép `+` giữa `str` và `int` không hợp lệ và gây `TypeError` trước khi in.

</details>

**5.** Bốn spaces là bắt buộc của parser hay khuyến nghị style? Nếu một lệnh được đưa ra ngoài khối `if`, điều gì thay đổi?
<details><summary>Đáp án</summary>

Bốn spaces mỗi cấp là khuyến nghị PEP 8. Cấu trúc indentation hợp lệ mới quyết định khối; đưa lệnh ra ngoài `if` làm lệnh đó không còn phụ thuộc điều kiện của `if`.

</details>
