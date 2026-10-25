# IE221 — Flashcard

Bản đọc trong repo. Bản import Anki: [`flashcards.csv`](flashcards.csv)

| | |
|---|---|
| Số thẻ | **13** |
| Cập nhật | **2026-10-25** |

**Nguồn:** [L01 — 2026-10-19](../lectures/L01-python-foundations.md), gồm transcript và nguồn chính thức được link trong note. Phần bổ sung ngoài slide được ghi trong từng thẻ; đây là thẻ học kiến thức, không phải danh sách chủ đề chắc chắn thi.

---

## Tag

`L01` + chủ đề: `translation`, `python3`, `environment`, `notebook`, `binding`, `identifiers`, `input-output`, `type`, `comments`, `indentation`.

## Thẻ

### Thẻ 1

**Mặt trước:** Trong CPython, source, bytecode và machine code khác nhau thế nào?

**Mặt sau:** Source là mã Python người viết. CPython compile source thành bytecode để interpreter thực thi. Bytecode không phải tập lệnh mà CPU trực tiếp hiểu. Bổ sung ngoài slide: Python Glossary.

**Tag:** L01 translation

### Thẻ 2

**Mặt trước:** Vì sao nói Python interpreted không có nghĩa CPython không có bước compile?

**Mặt sau:** Hai vai trò có thể cùng tồn tại: CPython compile source thành bytecode rồi interpreter thực thi. compile() tạo code object; exec() thực thi nó. Bổ sung ngoài slide: Python Built-in Functions/Glossary.

**Tag:** L01 translation

### Thẻ 3

**Mặt trước:** Python 3: 7 / 2 và 7 // 2 có kết quả gì? // có luôn là cắt phần lẻ không?

**Mặt sau:** 7 / 2 = 3.5; 7 // 2 = 3. // là floor division, không nên hiểu là cắt phần lẻ cho mọi số âm. Nguồn: L01 12:23–13:11 và Python Expressions.

**Tag:** L01 python3

### Thẻ 4

**Mặt trước:** IDE, notebook và kernel có vai trò gì khác nhau?

**Mặt sau:** IDE hỗ trợ soạn thảo/debug/project. Notebook tổ chức nội dung thành cell. Kernel là process thực thi mã gửi từ notebook và giữ trạng thái. Nguồn: L01 15:49–17:25; kernel là bổ sung ngoài slide từ Jupyter.

**Tag:** L01 environment

### Thẻ 5

**Mặt trước:** Notebook chạy x = 1, y = x + 1, rồi x = 10. y bằng bao nhiêu? Làm sao để y = 11?

**Mặt sau:** y vẫn bằng 2. Phải chạy lại cell y = x + 1 sau khi x thành 10. Thứ tự thực thi quyết định trạng thái; vị trí cell không tự cập nhật giá trị. Ví dụ tự đặt ngoài slide, đã chạy mô phỏng namespace Python.

**Tag:** L01 notebook

### Thẻ 6

**Mặt trước:** Sau value = 7; alias = value; value = "bảy", hai tên tham chiếu giá trị/kiểu nào?

**Mặt sau:** value tham chiếu "bảy" kiểu str; alias vẫn tham chiếu 7 kiểu int. Phép gán lại một tên không thay binding của tên kia. Nguồn nền: L01 46:28–48:33; diễn giải name binding ngoài slide từ Python Execution model.

**Tag:** L01 binding

### Thẻ 7

**Mặt trước:** del value có lập tức xóa object nếu alias vẫn tham chiếu object đó không?

**Mặt sau:** Không. del xóa binding của value; alias còn dùng được. Đọc value sau đó gây NameError. Bổ sung ngoài slide: Python Simple statements; ví dụ đã chạy trong demo binding.

**Tag:** L01 binding

### Thẻ 8

**Mặt trước:** Trong các tên score, Score, 2score, for, score_2, tên nào là identifier hợp lệ?

**Mặt sau:** score, Score và score_2 hợp lệ; score và Score khác nhau. 2score bắt đầu bằng số; for là keyword. Không suy thành Python chỉ cho phép chữ ASCII. Nguồn: L01 47:38–48:22 và Python Lexical analysis.

**Tag:** L01 identifiers

### Thẻ 9

**Mặt trước:** Nhập ký tự 7 bằng input() thì nhận str hay int?

**Mặt sau:** str. input() không tự biến chữ số thành số. Muốn xử lý như số cần chuyển kiểu phù hợp và xử lý dữ liệu không hợp lệ. Nguồn: L01 48:33–49:43 và Python Built-in Functions.

**Tag:** L01 input-output

### Thẻ 10

**Mặt trước:** print("A", "B") khác print("A" + "B") ở đâu?

**Mặt sau:** Cách đầu truyền hai đối số, mặc định in A B với dấu cách. Cách sau nối hai string trước, rồi in AB. Dấu phẩy không phải toán tử nối string. Nguồn: L01 48:33–49:43; ví dụ đã chạy.

**Tag:** L01 input-output

### Thẻ 11

**Mặt trước:** type(value) quan sát hay chuyển đổi kiểu dữ liệu?

**Mặt sau:** Quan sát: trả type object, không chuyển kiểu. Ví dụ type("7").__name__ là str. Nguồn: L01 48:33–49:43 và Python Built-in Functions; thuật ngữ ASR style/size được đối chiếu là type().

**Tag:** L01 type

### Thẻ 12

**Mặt trước:** Dấu # trong Python có luôn bắt đầu comment không?

**Mặt sau:** Chỉ bắt đầu comment khi nằm ngoài string literal; comment kéo dài đến hết dòng vật lý. Bổ sung đối chiếu Python Lexical analysis cho phần comment tại L01 49:43–51:47.

**Tag:** L01 comments

### Thẻ 13

**Mặt trước:** Indentation trong Python và quy tắc 4 spaces khác nhau thế nào?

**Mặt sau:** Indentation hợp lệ xác định khối lệnh và có thể đổi hành vi chương trình. 4 spaces mỗi cấp là khuyến nghị PEP 8; parser không chỉ chấp nhận đúng 4 spaces. Nguồn: L01 49:43–51:47; đối chiếu Python Lexical analysis/PEP 8.

**Tag:** L01 indentation
