# L02 — Tổng quan Web và HTML cơ bản (Web overview & HTML)

| | |
|---|---|
| Môn | `IE104` — Internet và công nghệ Web |
| Buổi | 02 |
| Ngày | **2026-10-27** — tiêu đề bản ghi `B2-20261027_183801` |
| Giảng viên | Mai Xuân Hùng |
| Transcript | [L02.docx](_raw/L02.docx), thời lượng ghi trong tài liệu: 3 giờ 30 phút 59 giây |
| Slide | [Bai1_TongQuan.pdf](../materials/slides/Bai1_TongQuan.pdf), [Bai2.1_HTML.pdf](../materials/slides/Bai2.1_HTML.pdf) |
| Ví dụ chạy được | [Trang tổng hợp](../code/L02-html-basics/index.html), [trang chi tiết](../code/L02-html-basics/pages/products/detail.html) |

**Quy ước nguồn:** `[TQ sN]` = trang N của `Bai1_TongQuan.pdf`; `[HTML sN]` = trang N của `Bai2.1_HTML.pdf`; `[L02, phần …]` = đoạn tương ứng trong Word gốc. Transcript chỉ có mốc người nói **0:03**, không có timestamp riêng cho từng chủ đề; không suy ra phút từ vị trí đoạn văn. Các suy luận, ví dụ tự đặt và cập nhật chuẩn hiện nay đều có nhãn **ngoài slide**.

**Phạm vi:** tổng quan Web; HTML đến bảng biểu và nhạc nền. Cuối buổi thầy để **Form** sang buổi sau; không tính s48–s66 là kiến thức đã giảng trong L02. Số bài trong tên slide không phải số buổi học.

---

## Mục lục

- [Tóm tắt một đoạn](#tóm-tắt-một-đoạn)
- [Gốc rễ của cả buổi](#gốc-rễ-của-cả-buổi)
- [Nội dung chính](#nội-dung-chính)
  - [1. Nền tảng Web (Internet, WWW & Client/Server)](#1-nền-tảng-web-internet-www--clientserver)
  - [2. Web tĩnh, Web động và quy trình dự án (Static/Dynamic Web & Web development)](#2-web-tĩnh-web-động-và-quy-trình-dự-án-staticdynamic-web--web-development)
  - [3. Cấu trúc tài liệu (HTML document, Tag & Attribute)](#3-cấu-trúc-tài-liệu-html-document-tag--attribute)
  - [4. Định dạng nội dung (Text formatting, Heading & Paragraph)](#4-định-dạng-nội-dung-text-formatting-heading--paragraph)
  - [5. Ảnh, đường dẫn và liên kết (Image, Relative URL & Hyperlink)](#5-ảnh-đường-dẫn-và-liên-kết-image-relative-url--hyperlink)
  - [6. Danh sách và quan hệ lồng nhau (Ordered/Unordered List & Definition list)](#6-danh-sách-và-quan-hệ-lồng-nhau-orderedunordered-list--definition-list)
  - [7. Bảng dữ liệu và ô gộp (Table, Rowspan & Colspan)](#7-bảng-dữ-liệu-và-ô-gộp-table-rowspan--colspan)
  - [8. Nhạc nền (Background sound)](#8-nhạc-nền-background-sound)
- [Bảng tổng hợp](#bảng-tổng-hợp)
- [Gợi ý thi](#gợi-ý-thi)
- [Thực hành và việc cần làm](#thực-hành-và-việc-cần-làm)
- [Deadline phát sinh](#deadline-phát-sinh)
- [Chỗ chưa rõ](#chỗ-chưa-rõ)
- [Kiểm chứng ví dụ](#kiểm-chứng-ví-dụ)
- [Tự kiểm tra](#tự-kiểm-tra)
- [Liên kết](#liên-kết)

---

## Tóm tắt một đoạn

Web là một dịch vụ trên Internet: browser yêu cầu tài nguyên, server phục vụ và HTML mô tả cấu trúc tài liệu nhận được. Buổi học đi từ các khái niệm mạng, URL, website/web page và quy trình dự án đến cách viết tài liệu HTML, định dạng văn bản, ảnh, đường dẫn, danh sách, liên kết và bảng. Phần thực hành tập trung vào đường dẫn `../`, danh sách lồng nhau, liên kết tới điểm neo và đếm các vị trí đã bị `rowspan`/`colspan` chiếm. Thầy nhấn mạnh phải hiểu code do AI hỗ trợ và chia thành module để bảo trì; **không có lời xác nhận một nội dung cụ thể sẽ thi**. Slide có nhiều cú pháp cũ, vì vậy note giữ kiến thức để đọc tài liệu và ghi riêng cách viết hiện nay.

## Gốc rễ của cả buổi

*Sơ đồ suy luận phục vụ học — ngoài slide; các khái niệm và thứ tự bài có nguồn ở TQ s4–s28, HTML s4–s42.*

```mermaid
flowchart TD
  A["Cần chia sẻ thông tin giữa nhiều máy"] --> B["Internet nối mạng; giao thức quy định trao đổi"]
  B --> C["Web: browser yêu cầu tài nguyên qua HTTP"]
  C --> D["URL xác định tài nguyên; server phục vụ"]
  D --> E["HTML đánh dấu cấu trúc và nội dung"]
  E --> F["Ảnh và liên kết cần đường dẫn đúng"]
  E --> G["Danh sách và bảng cần quan hệ lồng đúng"]
  F --> H["Một website nhiều trang, dễ điều hướng"]
  G --> H
  H --> I["Phân tích, thiết kế và module hóa để bảo trì"]
```

## Nội dung chính

### 1. Nền tảng Web (Internet, WWW & Client/Server)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** hai máy cần trao đổi thông tin dù không cùng địa điểm.
- **Vấn đề gốc:** đường truyền chỉ mang dữ liệu; nó chưa cho biết ai yêu cầu, ai cung cấp hay dữ liệu thuộc dịch vụ nào.
- **Sự thật nền 1:** các bên cần một cơ chế định địa chỉ để gửi dữ liệu tới đích.
- **Sự thật nền 2:** các bên phải thống nhất quy tắc trao đổi.
- **Suy luận:** kết nối mạng + địa chỉ + giao thức ⇒ trao đổi được; phân vai yêu cầu/cung cấp ⇒ mô hình Client/Server.
- **Nếu thiếu:** có kết nối Internet vẫn chưa đủ để browser hiểu một dịch vụ không nói cùng giao thức.

**Định nghĩa hình thức:**

> “Mạng Internet được hiểu là 1 mạng máy tính toàn cầu kết nối các máy tính và kết nối các mạng Lan với nhau để trao đổi thông tin thông qua tập các giao thức gọi chung là TCP/IP (Transmission Control Protocol/Internet Protocol).” `[TQ s7]`

> “Như vậy Web chỉ là một trong những dịch vụ của Internet.” `[TQ s16]`

> “Server: Máy chủ cung cấp thông tin”; “Client: Máy trạm dùng để lấy thông tin trên Server”. `[TQ s8]`

| Khái niệm | Vai trò cần phân biệt | Nguồn |
|---|---|---|
| LAN / WAN | Mạng trong phạm vi cục bộ / mạng diện rộng | TQ s6 |
| IP | Định địa chỉ đầu gửi/nhận trong mạng; slide diễn đạt đơn giản là nhận diện máy tính | TQ s8 |
| HTTP | Giao thức phục vụ trao đổi Web | TQ s10, s15 |
| URL | Địa chỉ tài nguyên; ví dụ trong slide tách giao thức và domain | TQ s9 |
| Browser | Chương trình truy xuất, xem thông tin Web | TQ s12 |
| Web server | Phục vụ Web; ví dụ Apache, IIS | TQ s13 |
| Website / web page | Tập các trang liên quan / một tài liệu trang | TQ s14, s17 |
| Web editor | Công cụ viết source, không thay browser hay server | TQ s18; L02 nhắc NetBeans, VS Code |

**Hiệu chỉnh ngoài slide:** URL có thể trỏ tới ảnh hoặc tài nguyên khác, không chỉ HTML. SMTP phục vụ gửi/chuyển mail, POP3 phục vụ lấy mail; dòng gộp SMTP/POP3 tại TQ s10 không có nghĩa POP3 viết tắt của Simple Mail Transfer Protocol. IP không phải mã định danh vĩnh viễn của một con người/máy.

#### 💡 Giải thích dễ hiểu

**Trực giác:** có đường đi chưa đủ; còn cần biết gửi cho ai và hai bên hiểu nhau thế nào.

**Analogy:** Internet là mạng đường; IP giúp định vị nơi giao; URL giống địa chỉ kèm quầy/món cần lấy; browser là người đặt món, server là quầy phục vụ, HTTP là quy tắc gọi món. **Chỗ analogy vỡ:** một máy có thể làm cả client lẫn server; “địa chỉ” mạng có thể đổi, có proxy và chia sẻ hạ tầng.

**Ví dụ nhỏ nhất — ngoài slide:** mở `http://127.0.0.1:8765/index.html` khi server local đã chạy.

| Bước | Browser | Server | Kết quả |
|---|---|---|---|
| 1 | Yêu cầu `/index.html` | Đọc file | Trả HTML |
| 2 | Phân tích HTML, gặp `images/laptop.svg` | Nhận yêu cầu ảnh riêng | Trả SVG |
| 3 | Hiển thị chữ và ảnh | Chờ yêu cầu tiếp | Một trang có nhiều tài nguyên |

```text
Browser -- yêu cầu index.html --> Server
Browser <-- nội dung HTML ----- Server
Browser -- yêu cầu ảnh --------> Server
Browser <-- dữ liệu ảnh -------- Server
```

#### 💻 Code & thực tế

Từ root repo, chạy server của bộ ví dụ:

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory semesters/2026-2027-S1-IN-PROGRESS/IE104-internet-web-technologies/code/L02-html-basics
```

Mở `http://127.0.0.1:8765/`. Đây là server phục vụ file tĩnh, **không thực thi PHP**. Kết quả chạy thật được ghi ở mục **Kiểm chứng ví dụ**.

**Trong production — ngoài slide:** phân biệt response HTML, request ảnh và endpoint API giúp xác định lỗi nằm ở tài nguyên nào. Khái niệm dùng lại: [Client/Server](../../../../knowledge-base/client-server.md).

#### ✍️ Bài tập

**Bài 1 — Hiểu; tự đặt, ngoài slide.** Một website gồm `index.html`, `detail.html` và một ảnh dùng chung. Có bao nhiêu web page? Ảnh có phải web page thứ ba không?

> 🔑 **Kiến thức mở khoá:** TQ s14 và s17 phân biệt tập trang với một trang; tài nguyên mà browser tải không nhất thiết là HTML.

<details><summary>Hướng giải</summary>

Có 2 web page trong giả thiết. Ảnh là tài nguyên dùng trong trang, không trở thành một web page chỉ vì được tải qua HTTP. Không đồng nhất số request với số trang.

</details>

**Chốt mục:** Internet ≠ WWW; editor ≠ browser ≠ web server; một trang có thể tải nhiều tài nguyên.

### 2. Web tĩnh, Web động và quy trình dự án (Static/Dynamic Web & Web development)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** một trang giới thiệu và một hệ thống đặt hàng phục vụ nhu cầu khác nhau.
- **Vấn đề gốc:** trả một file cố định không tự xử lý đăng nhập, cập nhật hay lưu đơn hàng.
- **Sự thật nền 1:** nghiệp vụ có người dùng, dữ liệu và thứ tự thao tác.
- **Sự thật nền 2:** giao diện đúng hình chưa chứng minh dữ liệu và quy trình đúng.
- **Suy luận:** cần phân tích yêu cầu → thiết kế → triển khai → kiểm thử, thay vì chỉ ghép các trang.
- **Nếu thiếu:** làm nút “Mua” mà chưa xác định lưu đơn và trừ tồn kho ở bước nào sẽ bỏ sót hành vi hệ thống.

**Mô tả trong slide:** Web tĩnh “Dễ phát triển”, “Tương tác yếu”, “Sử dụng HTML”; Web động “Khó phát triển hơn”, “Tương tác mạnh”, “Sử dụng nhiều ngôn ngữ khác nhau”. `[TQ s20]` Đây là mô tả nhập môn, không phải tiêu chí hình thức đầy đủ.

**Làm rõ ngoài slide:** static server có thể trả file có JavaScript và giao diện tương tác. Web động không bắt buộc phải có database; cơ chế sinh/xử lý nội dung theo yêu cầu mới là điểm cần xét. Lời thầy dùng database để minh họa Web động không nên biến thành định nghĩa “có database mới là động”.

**Quy trình nguyên văn** `[TQ s22]`: “Khảo sát hiện trạng” → “Phân tích” → “Thiết kế” → “Lập trình” → “Kiểm thử” → “Công bố, cập nhật và bảo trì”.

| Giai đoạn | Câu hỏi / đầu ra chính | Nguồn |
|---|---|---|
| Khảo sát | Web để làm gì, ai dùng, nội dung nào? | TQ s23 |
| Phân tích | Đối tượng, tương tác, thứ tự; thầy thêm nghiệp vụ và phân quyền | TQ s24; L02, phần phân tích |
| Thiết kế | Cấu trúc website, giao diện, dữ liệu, liên kết, nội dung từng trang | TQ s25 |
| Lập trình | Triển khai các module | TQ s26 |
| Kiểm thử | Chức năng, browser, mạng, tốc độ, link, bảo mật | TQ s27 |
| Công bố và bảo trì | Domain, hosting, cập nhật | TQ s28, s31, s33 |

Thầy nhấn mạnh thiết kế dữ liệu là “trái tim của phần mềm”, cần kiểm soát code AI sinh và module hóa khi bảo trì. `[L02, phần thiết kế CSDL và cuối phần tổng quan]`

#### 💡 Giải thích dễ hiểu

**Trực giác:** xây đúng thứ cần dùng trước, rồi mới làm nó đẹp và chạy nhanh.

**Analogy:** mở quán cần biết khách là ai, bán món gì, ghi đơn ở đâu và ai thu tiền trước khi trang trí bảng hiệu. Website = quán; giao diện = bảng hiệu/quầy; nghiệp vụ = quy trình nhận đơn; dữ liệu = sổ đơn. **Chỗ analogy vỡ:** phần mềm có thể sao chép và thay đổi nhanh; một quy trình không nhất thiết chỉ đi một lượt theo đường thẳng.

**Ví dụ nhỏ nhất — ngoài slide:** mua một laptop.

| Bước | Trạng thái | Câu hỏi cần giải quyết |
|---|---|---|
| 1 | Xem sản phẩm | Giá và tồn kho lấy từ đâu? |
| 2 | Gửi yêu cầu mua | Ai được mua, dữ liệu nào hợp lệ? |
| 3 | Ghi nhận đơn | Đơn đã lưu hay chỉ có thông báo trên UI? |

```text
Yêu cầu nghiệp vụ → Thiết kế dữ liệu + giao diện + module → Code → Kiểm thử → Bảo trì
```

#### 💻 Code & thực tế

**Không áp dụng code riêng** — đây là mô hình quy trình; demo HTML chỉ minh họa giao diện, chưa có backend hoặc nghiệp vụ mua hàng.

**Trong production — ngoài slide:** tách module theo trách nhiệm giúp review, kiểm thử và mô tả thay đổi cho AI trong phạm vi nhỏ. Thầy nói bài của môn **không cần chạy trên Internet**; điều này không tự xác nhận hình thức nộp hay rubric. `[L02, phần công bố website]`

#### ✍️ Bài tập

**Bài 1 — Phân tích; tự đặt, ngoài slide.** Một trang hiển thị “Đặt hàng thành công” sau khi click nhưng không gửi request hay lưu dữ liệu. Nó đã hoàn thành nghiệp vụ đặt hàng chưa?

> 🔑 **Kiến thức mở khoá:** phân tích xác định hành vi và dữ liệu; kiểm thử phải kiểm tra tính đúng của chức năng, không chỉ hình giao diện.

<details><summary>Hướng giải</summary>

Chưa đủ. Thông báo UI chỉ cho biết giao diện đổi trạng thái. Cần yêu cầu nghiệp vụ và bằng chứng lưu đơn thành công để kết luận. Demo của note cũng không được coi là hệ thống bán hàng hoàn chỉnh.

</details>

**Chốt mục:** đừng đồng nhất “có database” với toàn bộ định nghĩa Web động, hoặc “UI chạy” với nghiệp vụ đã hoàn tất.

### 3. Cấu trúc tài liệu (HTML document, Tag & Attribute)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** browser nhận một chuỗi ký tự nhưng phải biết đâu là tiêu đề, đoạn văn, ảnh và metadata.
- **Vấn đề gốc:** chữ thuần không mô tả đủ vai trò và quan hệ của các phần.
- **Sự thật nền 1:** nội dung có cấu trúc bao chứa.
- **Sự thật nền 2:** cùng một loại phần tử có thể cần thông tin bổ sung, như URL của ảnh.
- **Suy luận:** đánh dấu phần tử bằng tag; đặt thông tin bổ sung ở attribute ⇒ browser dựng cấu trúc để hiển thị.
- **Nếu thiếu:** một từ “HTML” không cho biết nó là title, heading hay nội dung đoạn văn.

**Định nghĩa nguyên văn** `[HTML s4]`:

> “HTML=HyperText Markup Language – Ngôn ngữ đánh dấu siêu văn bản – Ngôn ngữ để viết các trang web.”

**Cú pháp nguồn:** `<tên_thẻ>` và `</tên_thẻ>`; `<img>` không có thẻ đóng. Attribute bổ sung tác dụng cho thẻ, được đặt trong thẻ mở. `[HTML s7–s8]`

```text
html
├── head → title, meta: thông tin về tài liệu
└── body → nội dung trang: heading, đoạn văn, ảnh, danh sách, bảng
```

Tài liệu mẫu có `html`, `head`, `title`, `body` ở HTML s10; encoding UTF-8 ở s12. **UTF-8 là character encoding (mã hóa ký tự), không phải tên font** — làm rõ ngoài slide cho đoạn transcript nhận dạng lẫn “phông chữ”.

**Điều kiện và bẫy — ngoài slide:** `<!doctype html>` đặt trước `html`; `meta charset="utf-8"` phải đi cùng file thực sự lưu UTF-8. Trong HTML thông thường, tên tag/attribute không phân biệt hoa thường; không suy rộng sang giá trị `id` hay URL. `img`, `br`, `hr`, `meta` là void element (phần tử không có nội dung/thẻ đóng), không phải tag nào cũng cần đóng.

#### 💡 Giải thích dễ hiểu

**Trực giác:** đánh dấu để máy biết từng phần làm nhiệm vụ gì, thay vì đoán từ vẻ ngoài.

**Analogy:** tài liệu là một cuốn sách; `head` giống thông tin xuất bản; `title` là nhãn trên gáy/tab; `body` là nội dung; tag là nhãn “chương”, “đoạn”, “ảnh”. **Chỗ analogy vỡ:** `head` không phải phần đầu nhìn thấy trên trang; banner đầu trang thường nằm trong `body`.

**Ví dụ nhỏ nhất — ngoài slide:**

| Bước | Source được đọc | Vai trò |
|---|---|---|
| 1 | `<meta charset="utf-8">` | Khai báo cách giải mã ký tự |
| 2 | `<title>L02 — HTML cơ bản</title>` | Tên tab |
| 3 | `<h1>HTML: cấu trúc trước, trình bày sau</h1>` | Heading hiển thị trong body |

#### 💻 Code & thực tế

Đoạn mở đầu trong [index.html](../code/L02-html-basics/index.html):

```html
<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>L02 — HTML cơ bản</title>
```

Đây là **trích đoạn**; chạy file HTML đầy đủ theo lệnh server ở mục 1. `viewport`, cây DOM và cách viết HTML hiện nay là bổ sung ngoài slide.

**Trong production — ngoài slide:** browser có thể sửa source HTML sai khi dựng DOM. Trang hiện được không chứng minh markup đúng; phải xét cây và quan hệ phần tử.

#### ✍️ Bài tập

**Bài 1 — Hiểu; tự đặt, ngoài slide.** Đổi `title` thành “A” nhưng giữ `h1` là “B”. Tab và heading hiện gì? Có nên thêm `</img>` cho đủ cặp không?

> 🔑 **Kiến thức mở khoá:** `title` ở head khác heading trong body; HTML s7 xác nhận `img` không có thẻ đóng.

<details><summary>Hướng giải</summary>

Tab hiện “A”, heading hiện “B”. Không thêm `</img>`: `img` là void element. Thuộc tính `src`, `alt` đặt trên thẻ mở.

</details>

**Chốt mục:** UTF-8 ≠ font; title ≠ h1; browser hiển thị được ≠ HTML đúng cấu trúc.

### 4. Định dạng nội dung (Text formatting, Heading & Paragraph)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** source cần dễ đọc cho người viết, còn tài liệu cần thể hiện đúng ý nghĩa.
- **Vấn đề gốc:** xuống dòng trong source không xác định rõ ranh giới đoạn hay công thức.
- **Sự thật nền 1:** trong cách hiển thị whitespace mặc định, nhiều dấu cách/xuống dòng liên tiếp bị gộp.
- **Sự thật nền 2:** dấu `<` có vai trò mở markup, không chỉ là ký tự toán học.
- **Suy luận:** cần phần tử mô tả đoạn/ngắt dòng/chỉ số và character reference cho ký tự đặc biệt.
- **Nếu thiếu:** `A     B` không tạo được bố cục năm khoảng trắng như người viết tưởng.

**Quy tắc nguồn** `[HTML s14]`:

> “Mọi khoảng trống, dấu xuống dòng trong HTML được thể hiện trên trang web là 1 khoảng trống duy nhất”.

**Giới hạn ngoài slide:** quy tắc này nói về cách hiển thị mặc định thông thường, không áp dụng tuyệt đối cho `<pre>` hoặc CSS `white-space` khác mặc định.

| Mục đích | Cú pháp | Nguồn / lưu ý |
|---|---|---|
| Heading | `h1`…`h6` | HTML s22; không có cấp heading chuẩn `h7` |
| Đoạn / ngắt dòng | `p` / `br` | HTML s22; không thay nhau về ý nghĩa |
| Giữ khoảng trắng | `pre` | HTML s22; lưu ý quy tắc hiển thị ngoài slide |
| Nhóm nội dung | `div` | Không tự mang ý nghĩa như một đoạn `p` |
| Trên / dưới | `sup` / `sub` | HTML s17 |
| Đậm / nghiêng | `b`, `i`, `strong`, `em` | HTML s16; ý nghĩa strong/em khác hình thức b/i — ngoài slide |
| Ký tự đặc biệt | `&lt;`, `&gt;`, `&quot;`, `&copy;`, `&nbsp;` | HTML s14 |
| Comment | `<!-- ghi chú -->` | HTML s14; không hiện thành nội dung trang |
| Font trong slide | `font face/size/color` | HTML s17; là cú pháp cũ |

**Ngoài slide:** dùng CSS thay `font`, `align`, `bgcolor` trong code mới. Cỡ chữ mặc định thay đổi theo browser/CSS; không học kích thước pixel của `h1` như thuộc tính bất biến của HTML.

#### 💡 Giải thích dễ hiểu

**Trực giác:** nói rõ “đây là một đoạn mới” thay vì cố căn chữ bằng dấu cách.

**Analogy:** dấu cách trong bản nháp giống khoảng nghỉ khi nói; xuống đoạn là kết thúc một ý, còn `br` chỉ là ngắt một dòng như địa chỉ nhiều dòng. **Chỗ analogy vỡ:** browser còn chịu CSS, nên hình thức nhìn thấy có thể thay đổi dù ý nghĩa phần tử giữ nguyên.

**Ví dụ nhỏ nhất — ngoài slide:**

| Source | Hiển thị mặc định | Ý nghĩa |
|---|---|---|
| `<p>A     B</p>` | `A B` | Một đoạn |
| `<pre>A     B</pre>` | Giữ 5 dấu cách | Văn bản định dạng sẵn |
| `x<sup>2</sup>` | x² | Chỉ số trên |
| `CO<sub>2</sub>` | CO₂ | Chỉ số dưới |
| `&lt;img&gt;` | `<img>` thành chữ | Không tạo phần tử ảnh |

#### 💻 Code & thực tế

```html
<p id="formula">3x<sup>2</sup> + 5x − 2 = 0<br>C + O<sub>2</sub> = CO<sub>2</sub></p>
<p id="entities">&lt;img&gt; không có thẻ đóng; &copy; 2026.</p>
```

Đoạn này nằm trong demo đầy đủ. **Trong production — ngoài slide:** dùng phần tử theo vai trò nội dung; CSS điều khiển kiểu nhìn. `<strong>` biểu đạt mức quan trọng, không chỉ là “font đậm”.

#### ✍️ Bài tập

**Bài 1 — Vận dụng; nguồn: HTML s71, Bài 4.** Viết ba dòng: phương trình `3x² + 5x − 2 = 0`, phản ứng `C + O₂ = CO₂`, diện tích hình tròn `PI * R²`.

> 🔑 **Kiến thức mở khoá:** `sup` cho số mũ; `sub` cho chỉ số; `p` hoặc `br` tạo ranh giới hiển thị có chủ đích.

<details><summary>Hướng giải</summary>

Dùng `x<sup>2</sup>`, `O<sub>2</sub>`, `CO<sub>2</sub>`, `R<sup>2</sup>`. Ba công thức có thể là ba đoạn `p`. Không nâng/hạ cả chữ O hoặc R; chỉ đặt ký số 2 trong phần tử chỉ số. Hai dòng đầu đã có trong demo; dòng ba cùng quy tắc đã được kiểm tra cấu trúc riêng.

</details>

**Chốt mục:** source xuống dòng không tự tạo `br`; `sub` và `sup` là hai hướng ngược nhau; heading là cấp nội dung, không phải cách chọn font size.

### 5. Ảnh, đường dẫn và liên kết (Image, Relative URL & Hyperlink)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** ảnh và trang đích thường là file khác với tài liệu đang xem.
- **Vấn đề gốc:** chỉ biết tên file chưa đủ nếu nhiều thư mục có cùng tên file.
- **Sự thật nền 1:** browser phải resolve (phân giải) URL tham chiếu từ một base URL.
- **Sự thật nền 2:** trong ví dụ không có `<base>`, base là URL của tài liệu hiện tại.
- **Suy luận:** phải xét thư mục tài liệu trước, rồi xử lý `../` và các đoạn đường dẫn, sau đó mới tới fragment nếu có.
- **Nếu thiếu:** cùng `images/laptop.svg` nhưng đặt trong hai trang ở hai cấp thư mục sẽ trỏ tới hai URL khác nhau.

**Định nghĩa nguyên văn** `[HTML s33]`:

> “Là khả năng cho phép tạo liên kết giữa 1 đối tượng với một phần nội dung. Khi ta kích chuột vào đối tượng thì phần nội dung sẽ được hiện ra.”

| Thành phần | Vai trò | Nguồn |
|---|---|---|
| `<img src="…" alt="…">` | Nhúng ảnh; `src` là URL ảnh, `alt` là văn bản thay thế | HTML s27 |
| `<a href="…">…</a>` | Nội dung có thể click; `href` là đích | HTML s33–s34 |
| `target="_self"` / `_blank` | Ngữ cảnh hiện tại / ngữ cảnh mới, thường là tab | HTML s34; cách browser chọn tab/cửa sổ là bổ sung |
| `href="#specs"` | Tới điểm neo cùng tài liệu | HTML s35 |
| `href="detail.html#specs"` | Tới điểm neo trong tài liệu khác | HTML s36 |

**Làm rõ ngoài slide:** `img` là void element; ví dụ `</IMG>` ở HTML s28 mâu thuẫn s27, không sao chép vào code mới. `alt` không phải tooltip khi hover; dùng `title` nếu thật sự cần tooltip. URL trong HTML dùng `/`; ví dụ đường Windows có `\` không phải mẫu viết URL nên học theo. Điểm neo hiện nay dùng `id` trên phần tử, thay cho `<a name="…">` trong slide.

#### 💡 Giải thích dễ hiểu

**Trực giác:** muốn chỉ đúng một chỗ thì phải biết mình đang đứng ở đâu trước.

**Analogy:** đang ở phòng trong một tòa nhà; `../` là ra ngoài một tầng thư mục, `images/` là đi vào phòng có tên đó, `#specs` là tìm mục bên trong cuốn hồ sơ đã mở. **Chỗ analogy vỡ:** URL không phải đường dẫn ổ đĩa; browser resolve theo URL, không theo thư mục mở trong editor. Có `<base>` sẽ thay điểm xuất phát.

**Cây ví dụ thực tế trong repo — ngoài slide:**

```text
L02-html-basics/
├── index.html
├── images/laptop.svg
└── pages/
    └── products/
        └── detail.html
```

**Trace từ `pages/products/detail.html` tới ảnh:**

| Bước | Phần đã xử lý | Thư mục / tài nguyên hiện tại |
|---|---|---|
| 0 | Bỏ tên file hiện tại | `L02-html-basics/pages/products/` |
| 1 | `../` | `L02-html-basics/pages/` |
| 2 | `../../` | `L02-html-basics/` |
| 3 | `../../images/` | `L02-html-basics/images/` |
| 4 | `../../images/laptop.svg` | Đúng file ảnh |

Trong `index.html`, ảnh chỉ cần `images/laptop.svg`. Liên kết `pages/products/detail.html#specs` chọn **tài liệu trước**, rồi chọn phần tử `id="specs"` trong tài liệu đích.

#### 💻 Code & thực tế

```html
<!-- Trong index.html: ảnh là nội dung của liên kết. -->
<a href="pages/products/detail.html">
  <img src="images/laptop.svg" alt="Laptop minh họa với màn hình màu xanh" width="320" height="200">
</a>
<!-- Trong pages/products/detail.html: -->
<img src="../../images/laptop.svg" alt="Laptop minh họa với màn hình màu xanh" width="320" height="200">
<h2 id="specs">Thông số minh họa</h2>
```

**Trong production — ngoài slide:** kiểm tra URL ảnh đã resolve và HTTP status khi ảnh không hiện; đường dẫn bắt đầu `/` được tính từ gốc origin, không nhất thiết từ gốc thư mục project. Trong CSS, đường dẫn `url(...)` tương đối được tính từ URL stylesheet, khác ví dụ attribute HTML này.

#### ✍️ Bài tập

**Bài 1 — Vận dụng; tự đặt từ bài đường dẫn trên lớp.** Từ `pages/products/detail.html`, `../images/laptop.svg` có đúng không? Viết đường đúng và link về phần sản phẩm ở trang chủ.

> 🔑 **Kiến thức mở khoá:** mỗi `../` lùi đúng một cấp từ thư mục tài liệu; fragment được ghép sau tên trang đích.

<details><summary>Hướng giải</summary>

1. `../images/laptop.svg` sẽ thành `pages/images/laptop.svg`, không có trong cây đã cho.
2. Ảnh đúng: `../../images/laptop.svg`.
3. Link về: `../../index.html#products`; `index.html` phải có `id="products"`.

Đã đối chiếu cả hai chiều bằng phép resolve URL; demo có đúng các file đích này.

</details>

**Chốt mục:** bắt đầu từ vị trí **tài liệu**, không từ editor; `src` nhúng tài nguyên, `href` chỉ đích điều hướng; `#id` là fragment, không phải tên file.

### 6. Danh sách và quan hệ lồng nhau (Ordered/Unordered List & Definition list)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** menu, danh mục và thuật ngữ đều là tập nội dung, nhưng quan hệ khác nhau.
- **Vấn đề gốc:** gõ số hoặc dấu chấm thành chữ không mô tả cấu trúc danh sách cho browser.
- **Sự thật nền 1:** thứ tự có ý nghĩa trong quy trình, có thể không có ý nghĩa trong tập danh mục.
- **Sự thật nền 2:** một mục lớn có thể chứa các mục con; thuật ngữ lại có các mô tả đi kèm.
- **Suy luận:** chọn `ol`/`ul` cho mục `li`; chọn `dl` với `dt`/`dd` cho thuật ngữ–mô tả.
- **Nếu thiếu:** danh sách con đặt ngoài mục cha sẽ làm mất quan hệ bao chứa dự định.

**Mô tả nguyên văn** `[HTML s31]`:

> “Có 2 loại: Danh sách có thứ tự 1,2,3,… (Ordered List) và không có thứ tự (Unordered List).”

HTML s32 bổ sung danh sách định nghĩa: `dl` bao ngoài, `dt` chỉ mẫu/thuật ngữ, `dd` chỉ định nghĩa.

| Loại | Cấu trúc | Dùng khi |
|---|---|---|
| Ordered List | `ol > li` | Vị trí/thứ tự là một phần ý nghĩa |
| Unordered List | `ul > li` | Tập các mục không mang thứ tự bắt buộc |
| Definition list | `dl > dt` và `dl > dd` | Thuật ngữ và mô tả |

**Bẫy transcript:** thầy trao đổi việc đóng tag và một thuật ngữ có nhiều mô tả, nhưng bản nhận dạng khiến `dt`/`dd` dễ bị hiểu lồng vào nhau. **Làm rõ theo cấu trúc HTML hiện nay — ngoài slide:** `dd` không phải con của `dt`; chúng là các phần tử cùng cấp trong `dl`. Một `dt` có thể đi cùng nhiều `dd`. Với danh sách lồng, `ul` con đặt **trong `li` cha**, trước `</li>`.

#### 💡 Giải thích dễ hiểu

**Trực giác:** không chỉ liệt kê tên; phải chỉ ra mục nào thuộc mục nào.

**Analogy:** mục lục cuốn sách: chương lớn có các mục con; còn bảng thuật ngữ có từ và các lời giải nghĩa. `li` cha giống một chương chứa mục con; `dt` là từ, `dd` là lời giải nghĩa. **Chỗ analogy vỡ:** thụt đầu dòng trên màn hình có thể do CSS; nhìn thụt vào chưa đủ xác nhận quan hệ trong cây.

**Ví dụ nhỏ nhất — ngoài slide:** một mục “Các khoa” chứa hai khoa.

```text
ol
└── li: Các khoa
    └── ul
        ├── li: Hệ thống thông tin
        └── li: Khoa học máy tính

dl
├── dt: HTML
├── dd: Đánh dấu cấu trúc tài liệu
└── dd: Được browser phân tích thành cây phần tử
```

| Bước | Đang mở | Thao tác |
|---|---|---|
| 1 | `ol`, `li` cha | Viết “Các khoa” |
| 2 | Thêm `ul` con | Viết hai `li` con |
| 3 | Vẫn trong `li` cha | Đóng `ul`, rồi đóng `li` cha |

#### 💻 Code & thực tế

```html
<dl>
  <dt>HTML</dt>
  <dd>Đánh dấu cấu trúc tài liệu.</dd>
  <dd>Được browser phân tích thành cây phần tử.</dd>
</dl>
```

Demo có cả danh sách lồng và `dl`. **Trong production — ngoài slide:** navigation có thể dùng `ul` kết hợp CSS. Bản thân `ul` không tự biến thành thanh menu ngang; demo dùng CSS để bố trí, phù hợp lời thầy rằng phần bố trí học sau.

#### ✍️ Bài tập

**Bài 1 — Vận dụng; nguồn: HTML s69, Bài 2.** Trang mẫu có mục lớn đánh số La Mã: “Danh sách các khoa” và “Danh sách các bộ môn”; nhóm khoa đánh số, nhóm bộ môn dùng dấu chấm. Nêu cấu trúc lồng đúng, không cần chép toàn bộ tên trong ảnh.

> 🔑 **Kiến thức mở khoá:** `ol type="I"` cho hai mục lớn; mỗi `li` cha có danh sách con `ol` hoặc `ul` trước khi đóng mục cha.

<details><summary>Hướng giải</summary>

```text
ol type="I"
├── li: Danh sách các khoa
│   └── ol → li: từng khoa
└── li: Danh sách các bộ môn
    └── ul → li: từng bộ môn
```

Không đặt danh sách con sau `</li>` cha. Logo là `img`; khi thầy bổ sung click logo tới website UIT thì bọc `img` trong `a`. Nội dung slide là ví dụ học, không xác nhận cơ cấu khoa hiện hành của trường.

</details>

**Chốt mục:** `ol`/`ul` chứa mục `li`; danh sách con thuộc `li` cha; `dt` và `dd` cùng cấp trong `dl`.

### 7. Bảng dữ liệu và ô gộp (Table, Rowspan & Colspan)

#### 📚 Lý thuyết

**Gốc rễ — ngoài slide.**

- **Ngữ cảnh:** bảng mô tả dữ liệu theo quan hệ hàng–cột.
- **Vấn đề gốc:** một nhãn nhóm có thể áp dụng cho hai hàng hoặc nhiều cột.
- **Sự thật nền 1:** một ô có thể chiếm nhiều vị trí trong lưới.
- **Sự thật nền 2:** vị trí đã bị ô trước chiếm không được tạo lại bằng ô mới.
- **Suy luận:** cần `rowspan`/`colspan` và phải theo dõi các vị trí bị chiếm khi viết từng hàng.
- **Nếu thiếu:** hàng thứ hai vẫn thêm đủ ba ô sau một `rowspan="2"` sẽ làm lệch bảng ba cột dự định.

**Định nghĩa nguyên văn** `[HTML s38]`:

> “HTML coi một bảng gồm nhiều dòng, một dòng gồm nhiều ô, và chỉ có ô mới chứa dữ liệu của bảng.”

**Cú pháp nguồn:** `table` chứa các hàng `tr`; ô tiêu đề `th`, ô dữ liệu `td`; `colspan` là số cột ô chiếm, `rowspan` là số dòng ô chiếm. `[HTML s38–s40]`

Thầy còn demo nhóm `thead`, `tbody`, `tfoot` và yêu cầu tạo bảng có đủ các phần này. `[L02, phần mở đầu bảng biểu]` Chúng nhóm các hàng; không phải các ô dữ liệu.

| Thuộc tính trong slide | Ý nghĩa | Cách tương ứng trong code mới — ngoài slide |
|---|---|---|
| `cellspacing` | Khoảng giữa hai ô | CSS `border-spacing` với border model phù hợp |
| `cellpadding` | Khoảng từ mép ô tới nội dung | CSS `padding` trên `td`, `th` |
| `border`, `bgcolor`, `align`, `valign` | Viền, nền, căn chỉnh | CSS border/background/text-align/vertical-align |
| `colspan="2"` | Ô chiếm 2 cột | Vẫn là attribute HTML trên ô |
| `rowspan="2"` | Ô chiếm 2 hàng | Vẫn là attribute HTML trên ô |

**Ngoài slide:** ô trống có thể viết `<td></td>`; không bắt buộc thêm `&nbsp;` như lời khuyên trong s38. Một `table` có thể chứa bảng con trong một ô, nên câu “mỗi bảng một cặp table” không có nghĩa toàn tài liệu chỉ được một `table`.

#### 💡 Giải thích dễ hiểu

**Trực giác:** một ô đã trải qua chỗ nào thì đừng đặt thêm ô chồng vào chỗ đó.

**Analogy:** lát nền bằng viên gạch lớn: viên dài chiếm hai cột, viên cao chiếm hai hàng. `colspan` là bề ngang, `rowspan` là bề dọc. **Chỗ analogy vỡ:** browser có thuật toán dựng bảng và có thể mở rộng lưới khi markup sai; nó không báo va chạm như lát gạch vật lý.

**Trace bảng ba cột trong demo — ngoài slide:**

| Hàng | Cột 1 | Cột 2 | Cột 3 | Số ô mới viết |
|---|---|---|---|---:|
| Header 1 | `Nhóm`, rowspan 2 | `Sản phẩm`, colspan 2 | ← bị ô Sản phẩm chiếm | 2 |
| Header 2 | ↑ bị ô Nhóm chiếm | `Tên` | `Giá` | 2 |
| Dữ liệu 1 | `Laptop`, rowspan 2 | `A` | `18` | 3 |
| Dữ liệu 2 | ↑ bị ô Laptop chiếm | `B` | `22` | 2 |
| Footer | `Tổng`, colspan 2 | ← bị ô Tổng chiếm | `40` | 2 |

```text
| Nhóm   |       Sản phẩm       |
|   ↑    | Tên      | Giá       |
| Laptop | A        | 18        |
|   ↑    | B        | 22        |
|      Tổng         | 40        |
```

#### 💻 Code & thực tế

Trích phần `tbody` của bảng trong demo:

```html
<tbody>
  <tr><th scope="rowgroup" rowspan="2">Laptop</th><td>A</td><td>18</td></tr>
  <tr><td>B</td><td>22</td></tr>
</tbody>
```

**Trong production — ngoài slide:** dùng bảng cho dữ liệu dạng bảng; bố cục trang dùng CSS. `caption`, `scope` và nhóm header hỗ trợ việc đọc quan hệ dữ liệu; chúng không thay đổi nguyên tắc đếm vị trí của span.

#### ✍️ Bài tập

**Bài 1 — Vận dụng; tự đặt từ phần gộp ô trên lớp.** Bảng có 3 cột; ô đầu hàng 1 có `rowspan="2"`. Hàng 2 còn bao nhiêu ô thường cần viết nếu mỗi ô chiếm một cột? Tổng hai giá 18 và 22 là bao nhiêu?

> 🔑 **Kiến thức mở khoá:** rowspan đã chiếm cột đầu của hàng kế; chỉ sinh ô cho cột còn trống. Tổng giá là dữ liệu, không phải tác dụng của table.

<details><summary>Hướng giải</summary>

Hàng 2 viết 2 ô vì cột 1 đã bị chiếm. Tổng là 40, nhưng HTML không tự cộng: `40` trong demo là giá trị viết sẵn. Đối chiếu lần nữa bằng lưới ba cột: hàng 2 có 1 vị trí kế thừa + 2 ô mới = 3 vị trí.

</details>

**Bài 2 — Hiểu; nguồn: HTML s70, Bài 3.** Trang có ảnh laptop và bảng “Các thông số kỹ thuật”. Phần nào nên dùng `img`, phần nào nên dùng `table`? Nếu chưa học CSS layout thì có nên kết luận phải dùng table cho toàn trang không?

> 🔑 **Kiến thức mở khoá:** ảnh là tài nguyên `img`; thông số có quan hệ tên–giá trị là dữ liệu bảng; bảng dữ liệu khác bố cục toàn trang.

<details><summary>Hướng giải</summary>

Ảnh dùng `img`; bảng thông số có thể dùng `table` với hai cột. Không suy ra toàn trang phải dùng table. Đặt ảnh bên trái bảng là bài toán layout, học CSS xử lý sau; không phải định nghĩa của bảng dữ liệu.

</details>

**Chốt mục:** colspan = ngang; rowspan = dọc; đếm cả vị trí kế thừa, không chỉ số tag viết trên từng hàng.

### 8. Nhạc nền (Background sound)

*(Mục phụ — bản rút gọn: thầy chỉ giới thiệu ngắn trước khi dừng buổi.)*

**Mô tả nguyên văn** `[HTML s41]`: “Nhạc nền `<bgsound>`: định nhạc nền cho trang tài liệu.” Cú pháp slide: `<bgsound src=url loop=n>`, `n=-1` lặp đến khi đóng trang. S42 đưa vị trí head hoặc sau head/trước body.

**Trực giác:** trang có thể phát âm thanh, nhưng không phải mọi browser hỗ trợ cùng cú pháp cũ.

**Analogy:** nhạc mở trong cửa hàng; người vào cửa chưa chắc muốn nghe. **Chỗ analogy vỡ:** browser áp dụng chính sách autoplay, người dùng có thể chặn phát âm thanh.

**Ngoài slide:** `bgsound` là cú pháp cũ, không dùng làm ví dụ bảo đảm chạy trên browser hiện đại. Cách tiếp cận hiện nay là `audio` có control và file hợp lệ; demo của note không kèm âm thanh nên không tuyên bố đã kiểm thử phát nhạc. Thầy dừng trước phần chữ chạy và hẹn Form buổi sau; không mở rộng các trang còn lại thành nội dung L02 đã học.

**Bài 1 — Hiểu; tự đặt.** Chép đúng `bgsound` từ slide nhưng Chrome không phát thì có đủ bằng chứng file nhạc hỏng không?

> 🔑 **Kiến thức mở khoá:** cú pháp/tính năng browser hỗ trợ và chính sách phát âm thanh là điều kiện riêng với sự tồn tại của file.

<details><summary>Hướng giải</summary>

Chưa đủ. Phải kiểm tra URL/file, hỗ trợ phần tử và điều kiện phát. Không coi hành vi browser cũ trong slide là cam kết cho browser hiện nay.

</details>

**Chốt mục:** nhận biết cú pháp được học; khi triển khai hiện nay phải kiểm tra tính hỗ trợ, không bảo đảm autoplay.

## Bảng tổng hợp

| Cần làm | Chọn gì | Bẫy cần tránh |
|---|---|---|
| Xem tài liệu Web | Browser | Nhầm editor với browser |
| Phục vụ file / chạy backend | Web server / runtime tương ứng | Server tĩnh Python không chạy PHP |
| Đặt tên tab | `title` trong `head` | Không phải heading trong body |
| Đặt cấp nội dung | `h1`…`h6` | Dùng cấp heading chỉ vì kích thước chữ |
| Viết đoạn / ngắt dòng | `p` / `br` | Xuống dòng source chưa tạo dòng mới |
| Mũ / chỉ số dưới | `sup` / `sub` | Đặt cả công thức vào tag chỉ số |
| Nhúng ảnh / điều hướng | `img src` / `a href` | Nhầm ảnh là tự có link |
| Lồng danh sách | `ul`/`ol` con trong `li` | Đóng `li` cha quá sớm |
| Thuật ngữ và mô tả | `dl`, `dt`, `dd` | Lồng `dd` vào `dt` |
| Gộp ngang / dọc | `colspan` / `rowspan` | Thêm ô tại vị trí đã bị chiếm |
| Trình bày giao diện mới | CSS | Sao chép nguyên cú pháp font/align cũ |

## Gợi ý thi

**0 nội dung được xác nhận sẽ thi** trong transcript này. Các ý dưới là lời nhấn mạnh/lời dặn học, không phải phạm vi đề thi đã công bố; đã lưu cùng mức độ vào [IMPORTANT_NOTES.md](../IMPORTANT_NOTES.md).

> ⚠️ **GỢI Ý THI — lời dặn học, chưa xác nhận ra thi:** “các bạn nắm cho thành một số khái niệm” — bản nhận dạng ở cuối phần tổng quan, ngay trước khi sang HTML; thầy nhắc các giao thức và HTTP. `[L02, 2026-10-27]`

> ⚠️ **GỢI Ý THI — nhấn mạnh, chưa xác nhận ra thi:** “thiết kế cơ sĩ dữ liệu trái tim của phần mềm” — giữ nguyên cụm nhận dạng “cơ sĩ dữ liệu”; nội dung là thiết kế CSDL. `[L02, 2026-10-27, phần thiết kế]`

> ⚠️ **GỢI Ý THI — lời dặn thực hành, chưa xác nhận ra thi:** “các bạn nên mô đun hóa để mình làm việc với AI cho nó hợp lý” — không giao phó code mà không hiểu, chia phạm vi để sửa và nâng cấp. `[L02, 2026-10-27, phần cập nhật/bảo trì]`

Không suy diễn thời gian thầy dành cho HTML hay việc sửa bài nhiều lần thành tỷ trọng điểm.

## Thực hành và việc cần làm

| Việc | Nguồn | Điều đã rõ / chưa rõ |
|---|---|---|
| Dựng trang văn bản có nền, màu và định dạng | L02, đoạn “Anh cho bài tập này”; HTML s68 | Thực hành tại lớp; không thấy mã mục nộp/hạn/nơi nộp |
| Dựng danh sách khoa/bộ môn, bổ sung ảnh và link | L02, phần danh sách; HTML s69 | Bài luyện trong buổi; chưa xác nhận phải nộp |
| Giải đường dẫn từ trang sản phẩm tới ảnh | L02, phần `../` | Mỗi `../` ra một cấp; cây trong demo là ví dụ tự đặt |
| Tạo bảng có `thead`, `tbody`, `tfoot`, thử gộp ô | L02, phần bảng biểu | Thực hành tại lớp; chưa công bố hạn nộp |
| Kiểm tra và cập nhật thông tin tham gia/số lượt trao đổi theo hướng dẫn cuối buổi | L02, phần kết thúc | Có lời nhắc; URL, mẫu thông tin, liên hệ với điểm và hạn đều ❓; người dùng xác nhận không có link ngày 2026-10-29 |

Các bài s68–s71 được dùng làm bài luyện vì không có bằng chứng đang là mục nộp có hạn. Không tự tạo `a1/` hoặc tính các bài này là assignment đã được giao nộp.

## Deadline phát sinh

**Không có hạn nộp hoặc ngày thi mới đủ căn cứ để quy đổi thành ngày tuyệt đối.**

| Việc | Hạn | Theo dõi |
|---|---|---|
| Kiểm tra/cập nhật thông tin tham gia theo lời nhắc cuối buổi | ❓ | **T031**, khóa `IE104/participation-update` trong [bảng task học kỳ](../../../../admin/tasks-2026-2027-S1.md) |
| Học tiếp Form | “bữa sau” | Nội dung dự kiến của buổi sau, không phải deadline; chưa xác nhận buổi tiếp theo diễn ra ngày nào |

## Chỗ chưa rõ

> ❓ **CẦN XÁC MINH:** link và nội dung biểu mẫu cập nhật tham gia/số lượt trao đổi; người dùng chưa có link. Không suy ra số lần tham gia tương ứng bao nhiêu điểm.

> ❓ **CẦN XÁC MINH:** các bài thực hành có phải nộp chính thức không; nếu có, cần mã bài, hạn, nơi nộp và mẫu tên file. Transcript chưa công bố cơ cấu điểm hoặc lịch thi.

> ❓ **CẦN XÁC MINH:** transcript nói lẫn số tín chỉ và quy định làm tốt nghiệp; chỉ lưu hướng đề tài, không dùng lời nhận dạng đó sửa `program/curriculum.md` hay quy định của trường.

> ❓ **CẦN XÁC MINH:** chưa có transcript/note L01 trong môn; L02 có nhắc “hồi trước” nhưng không đủ nguồn để dựng lại buổi trước.

## Kiểm chứng ví dụ

Các file demo là **ví dụ tự đặt, ngoài slide**, không phải bài nộp hay source do thầy cung cấp. CSS tối thiểu và các phần tử ngữ nghĩa HTML hiện nay được thêm để ví dụ dễ đọc; không tính chúng là toàn bộ nội dung đã giảng.

| Kiểm tra ngày 2026-10-29 | Kết quả thật |
|---|---|
| Server local | Lệnh Python khởi động và tiến trình tiếp tục chạy; không có PHP runtime |
| Hai file HTML | Kiểm tra cặp tag, cấu trúc `li`, `dt`/`dd`, `tr`/ô; không phát hiện lỗi trong các quy tắc đã kiểm tra |
| Đường dẫn và điểm neo nội bộ | Tất cả `href`/`src` trỏ tới file tồn tại; các fragment có `id` tương ứng; đã resolve trường hợp `../../images/laptop.svg` |
| Bảng ô gộp | 5 hàng × 3 cột; số ô mới từng hàng là 2, 2, 3, 2, 2; không trùng vị trí; tổng số viết sẵn 18 + 22 = 40 |
| Chỉ số, title/heading và SVG | Source đặt `sup`/`sub` đúng vị trí; `title` và `h1` riêng biệt; XML của ảnh SVG hợp lệ |
| Browser | **Chưa xác minh hiển thị và tương tác.** Bước mở localhost không hoàn tất vì yêu cầu quyền truy cập chưa được quyết định; không coi kiểm tra source là bằng chứng render đúng |

Các bài tự đặt đã được đối chiếu cấu trúc, đường dẫn và phép tính. Quy tắc browser nêu trong note là kiến thức chuẩn được giải thích, **không phải quan sát trực tiếp từ lần chạy này**. Người dùng có thể mở demo bằng lệnh server ở mục 1 để xem.

## Tự kiểm tra

**1.** Website có hai trang HTML và một ảnh dùng chung. Vì sao số tài nguyên tải không bằng số web page? Browser và web server khác nhau ở đâu?

<details><summary>Đáp án</summary>

Một web page có thể tham chiếu nhiều tài nguyên. Browser yêu cầu và hiển thị; server phục vụ tài nguyên. Hai tài liệu HTML vẫn là hai trang, ảnh không tự trở thành trang HTML thứ ba.

</details>

**2.** Tiếng Việt lỗi dấu, tên tab đúng nhưng heading sai, và dấu cách bị gộp là ba vấn đề có cùng nguyên nhân không?

<details><summary>Đáp án</summary>

Không. Kiểm tra encoding/file UTF-8 cho lỗi dấu; phân biệt `title` trong head với heading trong body; whitespace gộp là cách hiển thị mặc định, dùng đúng phần tử hoặc CSS khi cần giữ khoảng trắng.

</details>

**3.** Từ `pages/products/detail.html`, viết đường dẫn tới ảnh `images/laptop.svg` ở gốc demo và link tới `index.html#products`.

<details><summary>Đáp án</summary>

`../../images/laptop.svg` và `../../index.html#products`. Bắt đầu tại `pages/products/`, lùi hai cấp về gốc demo rồi đi tới tài nguyên; fragment tìm phần tử trong trang đích.

</details>

**4.** `ul` con thuộc phần tử nào? Trong danh sách định nghĩa, có viết `<dt>HTML<dd>…</dd></dt>` không? Vì sao nhìn giống nhau chưa đủ kết luận đúng?

<details><summary>Đáp án</summary>

`ul` con nằm trong `li` cha. `dt` và `dd` là các phần tử cùng cấp trong `dl`, không lồng như ví dụ sai. Browser có thể sửa HTML lỗi; giao diện giống không chứng minh quan hệ source/DOM đúng.

</details>

**5.** Bảng ba cột có ô đầu hàng trước `rowspan="2"`, hàng sau cần thêm mấy ô một cột? `cellspacing` khác `cellpadding` ở đâu? Thầy đã xác nhận phần nào sẽ thi chưa?

<details><summary>Đáp án</summary>

Thêm 2 ô, vì vị trí đầu đã bị chiếm. Cellspacing là khoảng giữa ô, cellpadding là khoảng từ mép ô tới nội dung; code mới dùng CSS tương ứng. L02 chưa xác nhận nội dung cụ thể sẽ thi.

</details>

## Liên kết

- [Transcript gốc](_raw/L02.docx); [slide tổng quan](../materials/slides/Bai1_TongQuan.pdf); [slide HTML](../materials/slides/Bai2.1_HTML.pdf).
- [Flashcard Markdown](../exam-prep/flashcards.md) · [CSV cho Anki](../exam-prep/flashcards.csv) · [ghi chú quan trọng](../IMPORTANT_NOTES.md).
- [Client/Server dùng chung](../../../../knowledge-base/client-server.md).
- [Hướng đồ án: trực quan hóa và AI](../../../../program/thesis/ideas/ai-assisted-interface-visualization.md), xuất phát từ gợi ý thầy trong L02; chưa chọn đề tài.
- [WHATWG: cú pháp và void element](https://html.spec.whatwg.org/multipage/syntax.html#void-elements), [description list](https://html.spec.whatwg.org/multipage/grouping-content.html#the-dl-element), [bảng](https://html.spec.whatwg.org/multipage/tables.html) — tài liệu chuẩn bổ sung ngoài slide.

| Nhớ theo vai trò | Cấu trúc cần kiểm tra |
|---|---|
| Tài liệu | `html → head + body` |
| Danh sách | `ol/ul → li → danh sách con` |
| Thuật ngữ | `dl → dt + dd` cùng cấp |
| Bảng | `table → nhóm hàng → tr → th/td`, cộng vị trí span đã chiếm |
| Điều hướng | URL tài liệu + đường dẫn tương đối + fragment |
