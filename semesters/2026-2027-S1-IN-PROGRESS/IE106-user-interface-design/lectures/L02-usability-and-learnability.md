# L02 — Nguyên lý thiết kế giao diện: Usability và Learnability

| | |
|---|---|
| Môn | `IE106` Thiết kế giao diện người dùng |
| Buổi | 02 — file Teams đặt tên *"LAB 01"* |
| Ngày | 2026-11-06 (Thứ Sáu) |
| Giảng viên | Nguyễn Thành Luân |
| Transcript | [`_raw/L02-2026-11-06-transcript.md`](_raw/L02-2026-11-06-transcript.md) · bản `.vtt` gốc: [`_raw/Buổi 2 - Thứ Sáu, 06_11_2026 - LAB 01.vtt`](<_raw/Buổi 2 - Thứ Sáu, 06_11_2026 - LAB 01.vtt>) |
| Slide | [`Chuong 1-Cac nguyen ly TKGD_Usability - Learnability - 1 - Class.pdf`](<../materials/slides/Chuong 1-Cac nguyen ly TKGD_Usability - Learnability - 1 - Class.pdf>) (45 trang) |

**Cách đọc nguồn:** `[c1a sN]` = slide `Chuong 1-…Usability - Learnability - 1` trang N; `[hh:mm:ss]` / `[mm:ss]` = mốc trong file `.vtt`.
File `_raw` gộp cả buổi vào một lượt nói `[09:39]`; mốc chi tiết lấy từ `.vtt`.

Buổi chia hai phiên: **lý thuyết** `[09:39]`–`[~59:00]` đi hết slide `[c1a s1–41]`, rồi **làm việc nhóm** thiết kế logo cho đồ án `[01:00:05]`–`[02:35:47]`.
Phần gốc rễ, analogy, ví dụ nhỏ nhất, code và bài tự đặt là **ngoài slide** trừ khi ghi nguồn.

---

## Mục lục

- [Tóm tắt một đoạn](#tóm-tắt-một-đoạn)
- [Gốc rễ của cả buổi](#gốc-rễ-của-cả-buổi)
- [Nội dung chính](#nội-dung-chính)
  - [1. Giao diện người dùng (User Interface)](#1-giao-diện-người-dùng-user-interface)
  - [2. Nhân tố con người trong thiết kế giao diện (Human factors)](#2-nhân-tố-con-người-trong-thiết-kế-giao-diện-human-factors)
  - [3. Các nguyên lý thiết kế (Design principles)](#3-các-nguyên-lý-thiết-kế-design-principles)
  - [4. Tính khả dụng (Usability) = Learnability + Efficiency + Safety](#4-tính-khả-dụng-usability--learnability--efficiency--safety)
  - [5. UI trong quy trình phát triển phần mềm (UI in the software process)](#5-ui-trong-quy-trình-phát-triển-phần-mềm-ui-in-the-software-process)
  - [6. Khả năng dễ học (Learnability) và phép ẩn dụ (Metaphor)](#6-khả-năng-dễ-học-learnability-và-phép-ẩn-dụ-metaphor)
  - [7. Cách người dùng học một giao diện (Doing, Watching, Help)](#7-cách-người-dùng-học-một-giao-diện-doing-watching-help)
  - [8. Hình ảnh dễ nhớ hơn chữ (Picture superiority)](#8-hình-ảnh-dễ-nhớ-hơn-chữ-picture-superiority)
  - [9. Làm việc nhóm: logo đồ án (Group work: project logo)](#9-làm-việc-nhóm-logo-đồ-án-group-work-project-logo)
- [Bảng tổng hợp](#bảng-tổng-hợp)
- [Sơ đồ](#sơ-đồ)
- [Gợi ý thi](#gợi-ý-thi)
- [Deadline phát sinh](#deadline-phát-sinh)
- [Chỗ chưa rõ](#chỗ-chưa-rõ)
- [Tự kiểm tra](#tự-kiểm-tra)
- [Liên kết](#liên-kết)

---

## Tóm tắt một đoạn

Chương 1 trả lời câu hỏi *"giao diện thế nào là tốt?"*. Người dùng đánh giá hệ thống **qua giao diện hơn là qua chức năng** `[c1a s5]`,
nên giao diện phải khớp với **giới hạn của con người**: chỉ nhớ ngắn hạn ~7 thông tin, mắc lỗi là chuyện thường, mỗi người một năng lực `[c1a s6]`.
Từ đó ra 6 nguyên lý: thân thiện · nhất quán · ít bất ngờ · khôi phục được · hướng dẫn · đa dạng người dùng `[c1a s7–8]`.
"Tốt" luôn đi kèm "tốt **cho ai**" `[c1a s11]`, và được đo bằng công thức **Usability = Learnability + Efficiency + Safety** `[c1a s20]`.
Usability phải nằm **trong** quy trình phát triển, không vá sau bằng Help/User Guide `[c1a s12]`; thầy chốt bước tốn thời gian nhất là **bảo trì**,
vì giao diện phải cập nhật liên tục theo người dùng và thiết bị. Learnability: người dùng học giao diện bằng **làm thử và quan sát**, không đọc manual `[c1a s30–37]`;
**ẩn dụ** giúp dễ học nhưng *không nên lạm dụng* `[c1a s29]`; **hình ảnh dễ nhớ hơn chữ** `[c1a s38–41]`. Nguyên tắc chốt: *User luôn luôn đúng* `[c1a s19]`.

---

## Gốc rễ của cả buổi

*Chuỗi suy luận ngoài slide, bám theo thứ tự slide.*

```mermaid
flowchart TD
  A["Người dùng chỉ chạm được hệ thống qua giao diện<br/>[c1a s4–5]"] --> B["Giao diện phải khớp năng lực con người<br/>nhớ ~7 thứ · hay sai · mỗi người một kiểu [s6]"]
  B --> C["6 nguyên lý thiết kế [s7–8]"]
  C --> D{"Tốt hơn cho ai? [s11]"}
  D --> E["Usability = Learnability + Efficiency + Safety [s20]"]
  E --> F["Learnability: học bằng làm/quan sát [s30–37]<br/>→ ẩn dụ [s27–29] · hình ảnh [s38–41]"]
  E --> G["Efficiency, Safety<br/>→ buổi sau (slide Ch.1 phần 2, 3)"]
  D --> H["Usability nằm trong quy trình,<br/>không vá sau [s12]"]
```

---

## Nội dung chính

### 1. Giao diện người dùng (User Interface)

*(mục phụ — bản rút gọn)*

**Định nghĩa** — theo lời thầy `[11:20]`–`[16:02]` (slide `[c1a s4]` chỉ có hình): giao diện là *"những cái thứ mà người ta nhìn vào … cảm nhận được bằng mắt"*;
**giao diện người dùng** là bề mặt giúp **tương tác giữa hệ thống và người dùng** — người dùng thông qua nó *"ánh xạ tới những chức năng trong hệ thống"*.

Slide `[c1a s5]`, nguyên văn:

> ▪ Thiết kế sao cho đáp ứng được kỹ năng, kinh nghiệm và mong đợi của người dùng.
> ▪ Người dùng hệ thống thường đánh giá một hệ thống dựa vào giao diện hơn là chức năng của nó.
> ▪ Một thiết kế giao diện nghèo nàn: • Có thể gây nên những lỗi trầm trọng. • Là lý do tại sao nhiều hệ thống phần mềm không bao giờ được sử dụng.

Ví dụ của thầy: nhiều app quản lý chi tiêu có chức năng gần như nhau, người dùng sẽ chọn app **giao diện đẹp và hợp hơn** vì đó là thứ họ dùng hằng ngày.

**Trực giác:** với người dùng, giao diện *chính là* sản phẩm — họ không thấy backend.

**Bài 1** *(Nhớ)* — Hai hậu quả của một thiết kế giao diện nghèo nàn theo slide? · *nguồn: `[c1a s5]`*

<details><summary>Hướng giải</summary>

Gây lỗi trầm trọng · là lý do nhiều hệ thống phần mềm không bao giờ được sử dụng.

</details>

---

### 2. Nhân tố con người trong thiết kế giao diện (Human factors)

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Ngữ cảnh:** giao diện là cầu nối giữa hệ thống (chính xác, nhớ vô hạn) và con người (không như vậy).
- **Vấn đề gốc:** thiết kế theo năng lực của máy hoặc của chính designer thì người dùng bình thường không theo kịp.
- **Những sự thật nền:** (1) bộ nhớ làm việc của người có dung lượng nhỏ; (2) người luôn có xác suất thao tác sai khác 0; (3) người dùng là **một nhóm** khác nhau về năng lực và sở thích.
- **Suy luận:** (1) ⇒ không bắt người dùng giữ nhiều thứ trong đầu cùng lúc. (2) ⇒ phải thiết kế sẵn đường lui khi sai. (3) ⇒ không thiết kế theo một người, kể cả bản thân designer.
- **Nếu không có nó thì sao?** Form 15 trường trên một màn hình, báo lỗi chung chung ở cuối — người dùng sửa xong lỗi này lại quên trường kia.

**Định nghĩa hình thức** `[c1a s6]` — nguyên văn:

> Nhân tố con người trong thiết kế giao diện:
> ▪ **Hạn chế việc ghi nhớ ngắn hạn:** Con người có thể nhớ cùng lúc 7 thông tin. Nếu nhiều hơn, họ sẽ dễ nhầm lẫn và gây ra lỗi.
> ▪ **Tạo ra lỗi là chuyện thường tình:** Khi người dùng nhầm lẫn và hệ thống thực hiện sai, các cảnh báo đưa ra không hợp lý và thông báo không đúng mức => làm tăng căng thẳng và sẽ gây ra nhiều lỗi hơn.
> ▪ **Mỗi người có năng lực cao thấp khác nhau:** Người thiết kế không nên chỉ thiết kế dựa vào khả năng của chính mình.
> ▪ **Mỗi người muốn một kiểu tương tác khác nhau:** Người thích hình ảnh, người khác lại thích kiểu văn bản.

Thầy giảng thêm `[16:02]`–`[18:04]`:
- Đưa quá nhiều thông tin cần tập trung trên một màn hình → *"tập trung cái này nhưng mà quên cái kia"*.
- Lỗi thường là **vô tình** → thiết kế hành động đưa người dùng **về trạng thái trước**, **ngăn chặn**, hoặc **xác nhận** hành động đó.
- Thiết kế *"một cách tổng quát nhất, không có quá ưu tiên bất kỳ một đối tượng nào"*, đáp ứng nhu cầu tối thiểu của mọi nhóm.

> Con số 7 có gốc từ bài *"The Magical Number Seven, Plus or Minus Two"* của George Miller (1956) — `ngoài slide`.

#### 💡 Giải thích dễ hiểu

**Trực giác:** thiết kế cho một bộ não hay quên, hay lỡ tay, và mỗi người một kiểu.

**Analogy đời thường:** gọi món ở quán. Người phục vụ đọc liền 12 món của ngày để khách chọn → khách quên một nửa (giới hạn nhớ). Menu in có hình thì khách chỉ việc chỉ tay.
Khách gọi nhầm → quán tốt cho đổi món trước khi bếp nấu (khôi phục). Có khách đọc chữ, có khách nhìn hình (đa dạng).
*Chỗ analogy vỡ:* người phục vụ thấy mặt khách bối rối và nói chậm lại được; giao diện thì không — nó phải được thiết kế đúng **từ trước**.

**Ví dụ nhỏ nhất:** đăng ký tài khoản với 3 cách thiết kế.

| Thiết kế | Người dùng phải nhớ cùng lúc | Khi gõ sai |
|---|---|---|
| A: 12 trường một trang, báo lỗi khi bấm Gửi | 12 trường + danh sách lỗi | đọc lỗi chung, dò lại từng ô |
| B: 3 bước × 4 trường | 4 trường | báo ngay dưới ô sai |
| C: B + nút *Quay lại* giữ dữ liệu | 4 trường | quay lại bước trước không mất gì |

B và C nằm dưới ngưỡng ~7; C thêm đường lui cho lỗi vô tình.

#### 💻 Code & thực tế

không áp dụng — đây là nguyên lý nhận thức.

> **Trong production** (`ngoài slide`): *inline validation*, *multi-step form*, *undo toast* (Gmail "Undo send") đều là hệ quả trực tiếp của ba nhân tố này.

#### ✍️ Bài tập

**Bài 1** *(Hiểu)* — Vì sao slide nói cảnh báo không hợp lý *"sẽ gây ra nhiều lỗi hơn"*? · *nguồn: `[c1a s6]`*

> 🔑 **Kiến thức mở khoá:** nhân tố "tạo ra lỗi là chuyện thường tình" — chuỗi nhầm lẫn → cảnh báo không đúng mức → căng thẳng → lỗi.

<details><summary>Hướng giải</summary>

Người dùng vốn đã nhầm; cảnh báo quá gắt hoặc khó hiểu làm họ căng thẳng, mà người căng thẳng thì thao tác vội và sai thêm. Cảnh báo phải đúng mức và chỉ ra cách sửa.

</details>

**Bài 2** *(Phân tích)* — App ngân hàng đặt 10 chức năng bằng chữ trên màn hình đầu. Chỉ ra nhân tố con người bị vi phạm và một cách sửa. · *nguồn: tự đặt*

> 🔑 **Kiến thức mở khoá:** giới hạn nhớ ngắn hạn ~7; người thích hình ảnh (nhân tố 4) — nối sang mục 8.

<details><summary>Hướng giải</summary>

10 > 7 → khó quét và dễ chọn nhầm. Sửa: gom còn ~4–6 chức năng chính có **icon + nhãn**, các chức năng còn lại vào mục "Thêm".

</details>

**Chốt mục:** 4 nhân tố — nhớ ngắn hạn ~7 · lỗi là thường tình · năng lực khác nhau · kiểu tương tác khác nhau. Bẫy: nghĩ "tôi dùng thấy dễ" là đủ.

---

### 3. Các nguyên lý thiết kế (Design principles)

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Ngữ cảnh:** mục 2 nêu giới hạn của người; mục này là **cách đối phó** với từng giới hạn.
- **Suy luận:** giới hạn nhớ ⇒ *thân thiện* (dùng khái niệm người dùng quen) và *nhất quán* (học một lần dùng mọi nơi) và *ít bất ngờ* (đoán được).
  Lỗi thường tình ⇒ *khôi phục được*. Năng lực khác nhau ⇒ *hướng dẫn* + *đa dạng người dùng*.
- **Nếu không có nó thì sao?** Mỗi màn hình đặt nút Lưu một chỗ khác → người dùng phải học lại ở từng màn.

**Định nghĩa hình thức** `[c1a s7–8]` — nguyên văn:

> ▪ **Thân thiện với người dùng:** Giao diện nên dựa vào các thuật ngữ và khái niệm hướng người dùng hơn là các khái niệm máy tính.
> ▪ **Nhất quán:** Hệ thống nên hiển thị một cách nhất quán. Các lệnh và menu nên có cùng định dạng, các dấu chấm lệnh nên tương tự nhau ...
> ▪ **Ít bất ngờ:** Nếu một lệnh được thực hiện theo cách thông thường, người dùng có thể dự đoán được thao tác của các lệnh tương tự.
> ▪ **Có thể khôi phục được:** Hệ thống nên cung cấp một số cơ chế phục hồi lại tình trạng hoạt động bình thường sau khi gặp lỗi. Cơ chế này có thể bao gồm chức năng undo, xác nhận một hành động hủy, ...
> ▪ **Hướng dẫn người dùng:** Một số hướng dẫn người dùng như hệ thống giúp đỡ, tài liệu trực tuyến ... nên được cung cấp.
> ▪ **Đa dạng người dùng:** Nên cung cấp các tiện ích tương tác cho các loại người dùng khác nhau. Ví dụ, một số người dùng có khả năng nhìn hạn chế thì nên để cỡ chữ to hơn.

Thầy giảng thêm `[18:04]`–`[21:30]`:
- **Nhất quán có hai khía cạnh:**
  - *Bên trong* — xuyên suốt mọi màn hình của mình: màu, hình dạng icon, cỡ chữ, phông chữ đồng bộ.
  - *Bên ngoài* — **ánh xạ từ các ứng dụng thực tế** người dùng đã quen, không tự nghĩ ra. Vd ô tìm kiếm thường là thanh dài + icon kính lúp.
- **Ít bất ngờ:** thao tác vô tình không gây hậu quả khiến người dùng hoảng; người dùng **ngầm dự đoán** được bước tiếp theo.
- **Hướng dẫn:** vd màn hình *welcome* khi mới cài app, dẫn từng bước tạo tài khoản.

Slide `[c1a s9]` nêu hai vấn đề cần quan tâm: *người dùng cung cấp thông tin cho hệ thống bằng cách nào?* và *hệ thống biểu diễn thông tin đến người dùng như thế nào?* —
kèm câu của Einstein: *"Everything should be made as simple as possible, but no simpler."*

#### 💡 Giải thích dễ hiểu

**Trực giác:** làm cho người dùng **không phải nghĩ** — dùng chữ của họ, giữ mọi thứ giống nhau, có đường lui.

**Analogy đời thường:** biển báo giao thông. Hình dạng và màu thống nhất cả nước (nhất quán bên trong), giống quy ước quốc tế (nhất quán bên ngoài), tài xế đoán được biển tam giác là cảnh báo (ít bất ngờ),
đi nhầm đường có lối quay đầu (khôi phục), sách luật cho người mới học (hướng dẫn), biển to cho người mắt kém (đa dạng).
*Chỗ analogy vỡ:* biển báo không có "undo" thật — đi lố là phải đi vòng; giao diện phần mềm làm được undo gần như miễn phí.

**Ví dụ nhỏ nhất** — một nút *Xoá* trong 3 màn hình:

| Màn hình | Vị trí | Màu | Xác nhận | Vi phạm |
|---|---|---|---|---|
| Danh sách | góc phải | đỏ | có | — |
| Chi tiết | góc trái | xanh | không | nhất quán (vị trí, màu) · khôi phục |
| Cài đặt | menu "…" | đỏ | có | — |

Sửa màn hình *Chi tiết* về góc phải, đỏ, có xác nhận (hoặc undo).

#### 💻 Code & thực tế

không áp dụng — nguyên lý thiết kế.

> **Trong production** (`ngoài slide`): **design system** (Material, Apple HIG, Ant Design) chính là cách công nghiệp ép *nhất quán bên trong*; tuân HIG/Material là *nhất quán bên ngoài*.

#### ✍️ Bài tập

**Bài 1** *(Nhớ)* — Kể 6 nguyên lý thiết kế theo slide. · *nguồn: `[c1a s7–8]`*

<details><summary>Hướng giải</summary>

Thân thiện với người dùng · Nhất quán · Ít bất ngờ · Có thể khôi phục được · Hướng dẫn người dùng · Đa dạng người dùng.

</details>

**Bài 2** *(Phân tích)* — Một app đặt ô tìm kiếm thành nút tròn ở góc dưới trái, bấm vào mới hiện ô nhập, trong khi mọi app cùng loại dùng thanh dài trên cùng. Vi phạm nguyên lý nào? · *nguồn: tự đặt, dựa trên ví dụ của thầy `[18:04]`*

> 🔑 **Kiến thức mở khoá:** nhất quán **bên ngoài** — ánh xạ từ ứng dụng thực tế người dùng đã quen.

<details><summary>Hướng giải</summary>

Nhất quán bên ngoài (và kéo theo *ít bất ngờ*): người dùng tìm thanh tìm kiếm ở chỗ quen thuộc và không thấy. Sửa: thanh dài ở đầu màn hình kèm icon kính lúp.

</details>

**Chốt mục:** 6 nguyên lý; nhất quán có **bên trong** (giữa các màn hình của mình) và **bên ngoài** (với app khác). Bẫy: chỉ nhớ nhất quán bên trong.

---

### 4. Tính khả dụng (Usability) = Learnability + Efficiency + Safety

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Ngữ cảnh:** sau 6 nguyên lý, cần một **thước đo** để nói giao diện A tốt hơn B.
- **Vấn đề gốc:** "đẹp", "dễ dùng" là cảm tính; mà "tốt" lại phụ thuộc người dùng — người mới và người dùng lâu cần thứ khác nhau.
- **Những sự thật nền:** (1) người dùng phải *hiểu cách dùng* trước khi dùng được; (2) dùng được rồi thì quan tâm *dùng nhanh*; (3) dùng nhiều thì sẽ *sai*, và cái sai có giá.
- **Suy luận:** (1)(2)(3) là ba trục độc lập ⇒ Usability tách thành **Learnability + Efficiency + Safety**. Trọng số mỗi trục đổi theo **người dùng** và **nhiệm vụ** ⇒ phải hỏi *"tốt hơn cho ai?"* trước.
- **Nếu không có nó thì sao?** Team cãi nhau "giao diện này dễ dùng không" mà không ai chỉ ra được dễ **học**, **nhanh**, hay **ít lỗi**.

**Định nghĩa hình thức** — nguyên văn slide:

> *"Trước khi trả lời câu hỏi 'Làm thế nào để có thể có một UI tốt hơn?', chúng ta phải trả lời câu hỏi: 'Tốt hơn cho ai?'"* —
> mô hình người dùng: mục đích · kỹ năng, kinh nghiệm, độ tuổi · người dùng cần điều gì `[c1a s11]`

> *"=> Tính khả dụng là tạo ra các giao diện người dùng hiệu quả."* `[c1a s15]`

> **Usability = Learnability + Efficiency + Safety** `[c1a s20]`
> ▪ **Learnability:** Có dễ hiểu cách sử dụng hay không?
> ▪ **Efficiency:** Dùng có nhanh hay không?
> ▪ **Safety:** Có dễ mắc lỗi hay không? Có dễ phục hồi lỗi hay không? `[c1a s21]`

> **Phụ thuộc vào người dùng:** Người dùng mới cần học hỏi (L). Chuyên gia cần hiệu quả (E). Nhưng không có người dùng nào mãi mãi là người mới hoặc chuyên gia. `[c1a s22]`
> **Phụ thuộc vào nhiệm vụ:** Bệ phóng tên lửa cần ?. Cửa quay tàu điện ngầm cần ?. `[c1a s23]`

> **Nguyên tắc:** 1. User luôn luôn đúng. 2. Nếu User sai, quay lại điều 1. `[c1a s19]`

Thầy giảng thêm:
- Dịch 4 keyword `[23:53]`: *Usability* = tính khả dụng (dễ sử dụng); *Learnability* = khả năng **tự học qua thao tác, không cần đọc sách hướng dẫn**; *Efficiency* = hiệu quả, nhanh, hiệu suất cao; *Safety* = thao tác có an toàn, có ảnh hưởng hệ thống không.
- *User luôn đúng* `[42:29]`: người dùng gặp lỗi thì **designer chịu trách nhiệm**, không đổ cho người dùng; thiết kế phải đáp ứng *"hầu hết đa số số đông"*.

> ❓ **CẦN XÁC MINH:** đáp án `[c1a s23]` (bệ phóng tên lửa / cửa quay tàu điện ngầm cần trục nào) — thầy không giảng trong buổi này.
> Suy luận `ngoài slide`: bệ phóng tên lửa → **Safety** (sai một lần là thảm hoạ, người vận hành được đào tạo kỹ nên Learnability ít quan trọng);
> cửa quay tàu điện ngầm → **Learnability + Efficiency** (khách vãng lai không được đào tạo, hàng nghìn người qua mỗi giờ).

**Hai ví dụ chữa tại lớp** (câu hỏi điểm cộng):

| Slide | Giao diện | Lỗi lớn nhất (thầy chốt) | Cách sửa |
|---|---|---|---|
| `[c1a s13–14]` | Hộp *Select an award style* — duyệt mẫu chứng chỉ bằng **thanh cuộn ngang** | Không tự nhiên với thao tác lăn chuột; không biết có bao nhiêu mẫu, khó tới đúng mẫu `[34:00]` | Tạm: đổi sang cuộn dọc. **Tốt nhất: hiển thị dạng lưới** để xem nhiều mẫu cùng lúc `[34:59]` |
| `[c1a s16]` | Đồng hồ chọn giờ: *Left Mouse Button: Change Minute · Right Mouse Button: Change Hour* | Đè chuột để kim chạy, **lỡ quá** thì phải chạy thêm cả vòng; cách thao tác không trực quan `[39:21]` | Cho **nhập trực tiếp**; tối thiểu cho **kéo thẳng kim** |

> Câu chữa ở `[c1a s13–14]`: thầy *"ghi nhận ý kiến đầu tiên của Quốc Trung với lại Thanh Thủy"* `[34:59]` — người dùng được điểm cộng phát biểu.

#### 💡 Giải thích dễ hiểu

**Trực giác:** giao diện tốt = **dễ học** lần đầu, **nhanh** khi đã quen, và **khó làm hỏng**.

**Analogy đời thường:** chiếc xe máy. Xe số tự động *dễ học* (Learnability); tay đua thích xe côn tay vì *nhanh và kiểm soát* hơn (Efficiency); phanh ABS giúp *khó ngã, ngã cũng nhẹ* (Safety).
Người mới học chọn xe ga; người chạy lâu năm đòi thứ khác → "tốt hơn cho ai?".
*Chỗ analogy vỡ:* xe máy mua rồi là cố định; giao diện phần mềm có thể **cùng lúc** phục vụ cả người mới lẫn chuyên gia (menu cho người mới, phím tắt cho chuyên gia — đúng ý `[c1a s17–18]`).

**Ví dụ nhỏ nhất** — chấm ba trục cho đồng hồ `[c1a s16]` và ô nhập giờ (đã chạy, xem phần Code):

| Thao tác | Đồng hồ quay một chiều | Ô gõ `15` |
|---|---|---|
| Learnability | phải đọc dòng chú thích chuột trái/phải | nhìn là biết |
| Efficiency: phút 17 → 15 | **58** bước | **2** phím |
| Safety: 10 → 15 nhưng lỡ tay tới 20 | 10 + **55** bước để quay lại | xoá 1 ký tự |

#### 💻 Code & thực tế

Mô phỏng chi phí chỉnh phút của đồng hồ chỉ quay một chiều:

```python
# clock.py — chạy: python3 clock.py
def one_way_ticks(current: int, target: int) -> int:
    """Số bước kim phút phải chạy, chỉ quay theo chiều kim đồng hồ."""
    return (target - current) % 60

def overshoot_cost(target: int, overshoot: int) -> int:
    """Lỡ tay chạy quá `overshoot` phút: phải quay thêm gần một vòng để quay lại."""
    return one_way_ticks(target + overshoot, target)

print("17 -> 15, quay một chiều:", one_way_ticks(17, 15), "bước")
print("10 -> 15, lỡ quá tới 20:", one_way_ticks(10, 20), "+", overshoot_cost(15, 5), "bước")
print("Gõ trực tiếp '15':", len("15"), "phím")
```

Kết quả thật:

```
17 -> 15, quay một chiều: 58 bước
10 -> 15, lỡ quá tới 20: 10 + 55 bước
Gõ trực tiếp '15': 2 phím
```

Phép `% 60` là toàn bộ vấn đề: thao tác **không có chiều ngược** thì mọi lỗi lố đều tốn gần một vòng.

> **Trong production** (`ngoài slide`): HTML có sẵn `<input type="time">`; iOS/Android time picker cho cả gõ lẫn cuộn hai chiều. Nielsen định nghĩa usability gồm 5 thành phần
> (learnability, efficiency, memorability, errors, satisfaction) — slide gộp lại còn 3.

#### ✍️ Bài tập

**Bài 1** *(Nhớ)* — Viết công thức Usability và câu hỏi tương ứng với mỗi thành phần. · *nguồn: `[c1a s20–21]`*

<details><summary>Hướng giải</summary>

Usability = Learnability + Efficiency + Safety. L: có dễ hiểu cách sử dụng không? E: dùng có nhanh không? S: có dễ mắc lỗi không, có dễ phục hồi lỗi không?

</details>

**Bài 2** *(Vận dụng)* — Nhận xét giao diện `[c1a s17–18]`: menu GIMP cho gán phím tắt bằng cách rê chuột vào mục menu rồi ấn tổ hợp phím (vd rê vào *Save*, ấn Ctrl+Q). Ưu và nhược theo ba trục? · *nguồn: slide `[c1a s18]` — thầy không chữa câu này*

> 🔑 **Kiến thức mở khoá:** Efficiency cho chuyên gia vs Safety; nguyên lý *ít bất ngờ*.

<details><summary>Hướng giải</summary>

Ưu (E): chuyên gia tự gán phím tắt rất nhanh, không qua hộp thoại. Nhược (S): rê chuột qua menu rồi lỡ ấn phím là **vô tình gán đè** phím tắt — vd Ctrl+Q vốn là *Quit*; không có xác nhận → khó phát hiện, khó khôi phục.
Nhược (L): tính năng ẩn, người mới không biết có. Gợi ý (`ngoài slide`): giữ tính năng nhưng báo khi trùng phím đã có và cho undo.

</details>

**Bài 3** *(Phân tích)* — Vì sao *"không có người dùng nào mãi mãi là người mới hoặc chuyên gia"* lại quan trọng khi thiết kế? · *nguồn: `[c1a s22]`*

> 🔑 **Kiến thức mở khoá:** người mới cần L, chuyên gia cần E; người dùng chuyển dần từ nhóm này sang nhóm kia.

<details><summary>Hướng giải</summary>

Nếu chỉ tối ưu L, người dùng lâu năm sẽ thấy chậm; chỉ tối ưu E, người mới không vào được. Giao diện phải có **đường chuyển**: menu có nhãn (L) hiển thị kèm phím tắt (E) — người mới thấy phím tắt và dần dùng nó.

</details>

**Chốt mục:** U = L + E + S; trọng số tuỳ **người dùng** và **nhiệm vụ**; *User luôn luôn đúng*. Bẫy: coi Usability là "đẹp".

---

### 5. UI trong quy trình phát triển phần mềm (UI in the software process)

*(mục phụ — bản rút gọn)*

**Định nghĩa** `[c1a s12]` — nguyên văn:

> Các lỗi về giao diện không nên được "phát hiện" và chỉnh sửa chắp vá sau khi phần mềm gần hoàn thành bằng Help Message, User Guide,… mà phải là 1 phần **(quan trọng nhất?)** trong Quy trình phát triển phần mềm!

Hình kèm: **Phân tích → Thiết kế → Hiện thực → Kiểm thử → Bảo trì**, mỗi bước có mũi tên quay về các bước trước.

**Câu hỏi điểm cộng** `[~28:00]`–`[30:06]`: *trong 5 bước, bước nào tốn nhiều thời gian nhất, vì sao?* — thầy chốt **Bảo trì**:
thiết kế không giữ nguyên tới cuối vòng đời sản phẩm mà phải **cập nhật liên tục** theo thay đổi nhu cầu người dùng và thiết bị.
Ví dụ của thầy: iPhone mới ra, các app ngân hàng đồng loạt cập nhật giao diện cho thiết bị mới.

**Trực giác:** giao diện không "xong" lúc release — nó sống cùng người dùng.

**Bài 1** *(Hiểu)* — Vì sao vá lỗi giao diện bằng Help Message ở cuối dự án là sai? · *nguồn: `[c1a s12]`*

<details><summary>Hướng giải</summary>

Help chỉ giải thích một thiết kế khó dùng chứ không làm nó dễ dùng hơn; và người dùng không đọc help trước (mục 7). Usability phải được tính từ bước phân tích, kiểm lại ở mọi bước — kể cả bảo trì, bước tốn thời gian nhất.

</details>

---

### 6. Khả năng dễ học (Learnability) và phép ẩn dụ (Metaphor)

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Ngữ cảnh:** trục L của công thức Usability.
- **Vấn đề gốc:** người dùng gặp giao diện mới lần đầu, không có ai dạy.
- **Những sự thật nền:** (1) người hiểu cái mới bằng cách **nối với cái đã biết**; (2) cái biết của mỗi người khác nhau và **thay đổi theo thời đại**.
- **Suy luận:** (1) ⇒ mượn hình ảnh đồ vật quen thuộc (nút play của máy cassette, thùng rác) ⇒ **ẩn dụ**. (2) ⇒ ẩn dụ chỉ hiệu quả khi người dùng *thật sự* biết đồ vật gốc; ẩn dụ lạ hoặc lỗi thời thì còn khó hơn chữ ⇒ *không nên lạm dụng*.
- **Nếu không có nó thì sao?** Không ẩn dụ: mọi nút là chữ, màn hình đầy text (vi phạm mục 8). Lạm dụng ẩn dụ: RealCD dưới đây.

**Định nghĩa hình thức** — nguyên văn slide:

> **Learnability:** Có dễ hiểu cách sử dụng hay không? `[c1a s21]`
> Phép "Ẩn dụ" thường được dùng để tạo "Learnability" cho UI: **1. Không nên quá lạm dụng · 2. Thường là cách khó · 3. Còn nhiều cách khác** `[c1a s29]`

**Ví dụ IBM RealCD** `[c1a s27–28]` — thầy cho lớp đoán từng nút `[43:24]`–`[51:22]`:

| Nút | Đoán được? | Nghĩa (thầy giải thích) |
|---|---|---|
| Đèn xanh trên cùng | khó | nguồn — *"màu xanh … nguồn đây được bật"* |
| Ô vuông 1 ô / 2 ô | không | đổi chế độ hiển thị: 1 ô = chỉ ảnh bìa; 2 ô = bung **tracklist** — slide: *"Ấn vào nút ở góc trên để mở ra Tracklist"* `[c1a s28]` |
| Tam giác có gạch | ít người | *eject* — nhả đĩa (máy tính có ổ CD) — thầy nói *"có khả năng"* |
| Stop / Play / Next / Prev | dễ | quen từ máy nghe nhạc |
| Ô vàng số **1** dưới cùng | không | thầy *"bỏ ngỏ"* — slide tr.28 cho thấy đó là track đang phát + thời gian |

Kết luận của thầy `[51:22]`: ẩn dụ quá trừu tượng → người dùng không đoán được, phải bấm thử → trải nghiệm kém. *"Cái lưu ý lớn nhất là không nên quá lạm dụng."*

#### 💡 Giải thích dễ hiểu

**Trực giác:** ẩn dụ là "cái này giống cái kia mà bạn đã biết" — chỉ hiệu quả khi người dùng *thật sự* đã biết cái kia.

**Analogy đời thường:** chỉ đường bằng mốc. *"Qua cây xăng rẽ phải"* — ai cũng hiểu. *"Qua chỗ ngày xưa là rạp Kim Châu rẽ phải"* — chỉ người già ở đó hiểu.
Ẩn dụ giao diện cũng vậy: icon đĩa mềm 💾 để *Save* rất rõ với người từng dùng đĩa mềm, nhưng người trẻ hiểu nó chỉ vì đã gặp quá nhiều lần.
*Chỗ analogy vỡ:* mốc chỉ đường biến mất là hết dùng được; ẩn dụ giao diện thì có thể sống tiếp **như một quy ước** dù đồ vật gốc đã biến mất (💾 vẫn là Save).

**Ví dụ nhỏ nhất** — 3 icon cho cùng chức năng *Xoá*:

| Icon | Ẩn dụ | Người dùng đoán đúng? |
|---|---|---|
| 🗑 thùng rác | vứt đi | hầu hết |
| ✖ dấu nhân | gạch bỏ | đa số, nhưng nhầm với *Đóng* |
| 🔥 ngọn lửa | đốt đi | ít — ẩn dụ "sáng tạo" nhưng lạ |

Ẩn dụ tốt = đồ vật **phổ biến** + hành động **duy nhất** gắn với nó.

#### 💻 Code & thực tế

không áp dụng — lựa chọn thiết kế.

> **Trong production** (`ngoài slide`): xu hướng *skeuomorphism* (iOS ≤ 6, giống hệt đồ thật) chuyển sang *flat design* (iOS 7) là một ví dụ cắt bớt ẩn dụ khi người dùng đã quen màn hình cảm ứng.
> Icon nên kèm **nhãn chữ** khi chức năng không phổ biến — "còn nhiều cách khác" `[c1a s29]`.

#### ✍️ Bài tập

**Bài 1** *(Nhớ)* — Ba lưu ý khi dùng phép ẩn dụ để tạo Learnability? · *nguồn: `[c1a s29]`*

<details><summary>Hướng giải</summary>

Không nên quá lạm dụng · thường là cách khó · còn nhiều cách khác.

</details>

**Bài 2** *(Phân tích)* — Vì sao giao diện RealCD có Learnability kém dù nút nào cũng là ẩn dụ đồ vật thật? · *nguồn: `[c1a s27–28]`, lời thầy `[51:22]`*

> 🔑 **Kiến thức mở khoá:** sự thật nền 2 — ẩn dụ chỉ hiệu quả khi người dùng biết đồ vật gốc; lưu ý "không nên quá lạm dụng".

<details><summary>Hướng giải</summary>

Mỗi nút dùng một ẩn dụ riêng, nhiều cái trừu tượng (ô vuông 1/2 ô, đèn xanh, ô số 1) và không có nhãn → người dùng không nối được với cái đã biết → phải bấm thử từng nút. Sửa: giữ ẩn dụ phổ biến (play/stop), các nút còn lại thêm nhãn hoặc tooltip.

</details>

**Chốt mục:** ẩn dụ tạo Learnability nhưng **không lạm dụng**; ẩn dụ chỉ tốt khi đồ vật gốc phổ biến. Bẫy: nghĩ ẩn dụ càng sáng tạo càng hay.

---

### 7. Cách người dùng học một giao diện (Doing, Watching, Help)

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Vấn đề gốc:** muốn giao diện dễ học thì phải biết người dùng **thực sự** học thế nào, không phải designer mong họ học thế nào.
- **Sự thật nền:** người dùng có mục tiêu trước mắt; đọc tài liệu là chi phí không trực tiếp đưa họ tới mục tiêu.
- **Suy luận:** người dùng chọn cách rẻ nhất: **thử** (doing) và **nhìn người khác làm** (watching); chỉ mở Help khi đã **kẹt** ⇒ lúc mở Help họ đang sốt ruột ⇒ Help phải ngắn, tìm được, giải quyết đúng mục tiêu.

**Định nghĩa hình thức** — nguyên văn slide:

> Cách "Học" một "Giao diện": *Not by reading a manual · Not by taking a class · Not by reading the help first* `[c1a s30]` → **Doing** `[c1a s32]` · **Watching** `[c1a s37]`
> ▪ Khi nào thì cần "Help"? ▪ Thái độ của User lúc đó? `[c1a s33]`
> ▪ Các hệ thống "Help" hiện đại: Không giải thích dông dài => Tập trung giúp User đạt Mục tiêu nhanh nhất! `[c1a s34–35]`

> **Bài học cho Designer** `[c1a s36]`
> ▪ Hiểu mục tiêu của User trước khi Design.
> ▪ User Interface tự nó phải hướng dẫn được cho User cách sử dụng, để đạt được Mục tiêu.
> ▪ Chức năng Help phải tìm kiếm được và giải quyết Mục tiêu nhanh nhất.

Thầy giảng thêm `[51:22]`–`[54:22]`:
- Gặp app mới, người dùng ấn **F1** để mở trợ giúp (ví dụ Windows XP có cửa sổ Help như một cuốn sách).
- *"Có ai mà mua cái điện thoại mới xong mà mở cuốn sách hướng dẫn sử dụng ra đọc từ đầu tới cuối không?"* — thiết kế bắt người dùng đọc manual là làm mất thời gian của họ; phải dùng được **ngay lần đầu**.
- **Thông báo lỗi** không nên chung chung: phải nói lỗi gì, nguyên nhân, cách xử lý.
- Bài học chung: thiết kế dựa trên **nhu cầu người dùng**, không dựa trên sở thích cá nhân của designer.

#### 💡 Giải thích dễ hiểu

**Trực giác:** người dùng học bằng tay và bằng mắt, chỉ đọc khi bí.

**Analogy đời thường:** lần đầu ra bến xe Miền Đông (ảnh `[c1a s37]`): không ai đọc nội quy bến xe — họ **nhìn** người khác xếp hàng ở đâu, **thử** hỏi quầy gần nhất. Chỉ khi lạc mới tìm bảng chỉ dẫn, và lúc đó họ cần bảng ghi *"Quầy vé Đà Lạt → cổng 3"*, không cần lịch sử bến xe.
*Chỗ analogy vỡ:* ở bến xe còn hỏi được người thật; trong app thường chỉ có giao diện — nên **chính giao diện** phải làm việc của "người hướng dẫn" `[c1a s36]`.

**Ví dụ nhỏ nhất** — cùng một lỗi đăng nhập:

| Thông báo | Lỗi gì? | Vì sao? | Làm gì tiếp? |
|---|---|---|---|
| *"Đã xảy ra lỗi."* | ✗ | ✗ | ✗ |
| *"Sai mật khẩu."* | ✓ | ✗ | ✗ |
| *"Mật khẩu không đúng. Caps Lock đang bật. [Quên mật khẩu?]"* | ✓ | ✓ | ✓ |

#### 💻 Code & thực tế

không áp dụng — nguyên lý thiết kế.

> **Trong production** (`ngoài slide`): *onboarding* nhiều bước, *empty state* có hướng dẫn, *tooltip* ngữ cảnh, ô tìm kiếm trong Help (Command palette của VS Code là Help "tìm kiếm được, giải quyết mục tiêu nhanh nhất").

#### ✍️ Bài tập

**Bài 1** *(Nhớ)* — Ba điều slide nói người dùng **không** học giao diện bằng cách đó, và hai cách họ thật sự học? · *nguồn: `[c1a s30, s32, s37]`*

<details><summary>Hướng giải</summary>

Không đọc manual · không đi học lớp · không đọc help trước. Học bằng **Doing** (làm thử) và **Watching** (quan sát).

</details>

**Bài 2** *(Vận dụng)* — Viết lại thông báo *"Error 500"* khi người dùng nộp form đăng ký môn học. · *nguồn: tự đặt, dựa trên lời thầy `[54:01]`*

> 🔑 **Kiến thức mở khoá:** Help hiện đại *"tập trung giúp User đạt Mục tiêu nhanh nhất"* `[c1a s34]`; thông báo lỗi phải nói lỗi gì, nguyên nhân, cách xử lý.

<details><summary>Hướng giải</summary>

Ví dụ: *"Chưa đăng ký được do hệ thống đang quá tải. Lựa chọn của bạn vẫn được giữ — thử lại sau 1 phút. [Thử lại]"*. Có lỗi gì, vì sao, làm gì tiếp, và đảm bảo không mất dữ liệu (Safety).

</details>

**Chốt mục:** người dùng học bằng **làm và nhìn**; Help ngắn, tìm được, đúng mục tiêu; giao diện tự hướng dẫn. Bẫy: viết user guide dài để bù cho giao diện khó dùng.

---

### 8. Hình ảnh dễ nhớ hơn chữ (Picture superiority)

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Ngữ cảnh:** nối mục 2 (nhớ ngắn hạn có hạn) với mục 6 (ẩn dụ bằng hình).
- **Sự thật nền:** não xử lý và lưu hình ảnh nhanh và bền hơn chữ trừu tượng; hình gắn thêm **màu, vị trí, hình dạng** — nhiều "móc" để nhớ.
- **Suy luận:** ⇒ chức năng hay dùng nên có **biểu tượng hình** ở **vị trí cố định** ⇒ người dùng nhận ra (recognition) thay vì phải đọc và nhớ lại (recall).

**Định nghĩa hình thức** — slide chỉ có thí nghiệm, không có định nghĩa:
- `[c1a s38–39]` *Nhớ các cụm từ này:* Cây nến · Con vịt · Trái tim · Con thuyền · Bà bầu · Con voi · Cái boomerang · Người tuyết · Quả bóng bay · Quả trứng.
- `[c1a s40–41]` *Nhớ các hình này:* cùng 10 thứ nhưng là **hình vẽ có màu, gắn với số 1–9, 0** (cây nến = 1, con vịt giống số 2, …, quả bóng bay = 9, quả trứng = 0).
- `[c1a s42]` mind map *"Tài nguyên thiên nhiên gồm những gì?"*; `[c1a s43]` đường cong quên: sau 20 phút còn 58%, 1 giờ còn 44%, 1 ngày còn 33%, 6 ngày còn 25% — hai trang này thầy **không giảng** trong buổi.

Diễn biến tại lớp `[54:42]`–`[59:00]`: với danh sách chữ, lớp không nhớ nổi từ ở vị trí cụ thể, kể cả câu dễ *"từ có 3 chữ cái"*; với bản hình, lớp trả lời được màu sắc từng hình (số 2 màu vàng, bóng bay màu cam, bà bầu váy hồng, con voi màu xám…).
Kết luận của thầy: *"nhìn hình ảnh mình nhìn qua một phát … mình vẫn nhớ được"*; giao diện *"chỉ toàn là chữ thôi thì sao mà nhớ được"* → thiết kế bằng **hình ảnh trực quan**, ẩn dụ chức năng thành thứ dễ nhớ
(*"vị trí cái bóng bay là liên quan đến chức năng đó thì … mình sẽ tìm cái bóng bay"*), để người dùng không phải suy luận nhiều, không tốn thời gian.

> Tên *picture superiority effect* (Paivio, dual-coding theory) là `ngoài slide`.

#### 💡 Giải thích dễ hiểu

**Trực giác:** mắt nhận hình nhanh hơn đọc chữ.

**Analogy đời thường:** tìm xe trong bãi giữ xe lớn. Nhớ "khu B, hàng 7" rất dễ quên; nhớ "cạnh cột sơn hình con voi xanh" thì đi thẳng tới. Bãi xe sân bay vẽ hình con vật ở mỗi khu chính vì vậy.
*Chỗ analogy vỡ:* bãi xe chỉ cần nhớ **một** vị trí; giao diện có hàng chục chức năng — quá nhiều hình lạ lại thành gánh nặng nhớ (quay về lưu ý *không lạm dụng ẩn dụ*).

**Ví dụ nhỏ nhất** — tìm chức năng *Cài đặt* trong thanh 5 mục:

| Kiểu | Người dùng làm gì |
|---|---|
| Chỉ chữ: `Trang chủ · Tin nhắn · Thông báo · Hồ sơ · Cài đặt` | đọc lần lượt tới mục 5 |
| Icon + chữ, ⚙ luôn ở góc phải | liếc thấy bánh răng, bấm |

Lần thứ hai trở đi, người dùng bấm theo **vị trí** mà không cần đọc.

#### 💻 Code & thực tế

không áp dụng — nguyên lý nhận thức.

> **Trong production** (`ngoài slide`): tab bar mobile dùng **icon + nhãn ngắn** và giữ vị trí cố định; ứng dụng có giao diện chỉ icon không nhãn thường bị phàn nàn ở các chức năng ít phổ biến.

#### ✍️ Bài tập

**Bài 1** *(Hiểu)* — Thí nghiệm 10 cụm từ `[c1a s38–41]` muốn chứng minh điều gì cho thiết kế giao diện? · *nguồn: lời thầy `[56:23]`–`[59:00]`*

> 🔑 **Kiến thức mở khoá:** hình có màu, hình dạng, vị trí → nhớ nhanh và bền hơn chữ.

<details><summary>Hướng giải</summary>

Người dùng nhớ hình ảnh tốt hơn chữ, kể cả chỉ liếc qua. Nên giao diện dùng biểu tượng trực quan ở vị trí cố định cho chức năng chính, thay vì màn hình toàn chữ.

</details>

**Chốt mục:** hình dễ nhớ hơn chữ → icon + vị trí cố định; nhưng icon lạ thì kèm nhãn. Bẫy: bỏ hết nhãn chữ cho "gọn".

---

### 9. Làm việc nhóm: logo đồ án (Group work: project logo)

*(mục phụ — bản rút gọn: đây là bài làm tại lớp, không phải khái niệm)*

**Yêu cầu** `[01:00:05]`–`[01:04:34]` — làm theo nhóm, dùng cho **đồ án cuối kỳ**, tính **điểm quá trình**:
1. **Thiết kế logo** — một logo (icon dùng cho trang chủ); có thể phác tay rồi dùng công cụ AI để hoàn thiện — phần logo là phần được dùng AI.
2. **Chọn màu chủ đề** cho website/app — màu chủ đạo ánh xạ lên logo.
3. **Một dòng mô tả ngắn** ý nghĩa logo.

- Tại lớp: chụp kết quả gửi vào **comment trong Teams trước 21:00**; **một người đại diện nhóm** nộp.
- Trên hệ thống: hạn **1 tuần** → **2026-11-13**. *"Nộp file PDF nha … luôn luôn nộp file PDF nha, không nộp file doc"* — tránh lỗi phông `[01:04:34]`.
- Tuần sau học thực hành: hướng dẫn đồ án và xem đồ án mẫu `[01:05:09]`.

**Nhận xét của thầy với các nhóm** `[02:30:00]`–`[02:33:00]`:

| Nhóm | Nhận xét |
|---|---|
| 3 | Ổn, hơi đơn giản; làm web thì coi chừng logo **lạc trong background** |
| 5 | *"Nhìn hơi AI quá"* — dùng AI nhưng sản phẩm không nên trông giống AI, sẽ **không đồng nhất** với thiết kế |
| 1 | Ổn, nhưng AI tạo **sai chữ** trong logo |
| **8** *(nhóm của người dùng)* | Ổn, nhưng **nét quá sắc** — đứng riêng thì được, đặt vào giao diện có thể không hợp background; chỉnh cho bớt sắc |
| 6 | Ổn, coi chừng **chìm trong background** |
| 10 | Không mở được file → gửi ảnh chụp màn hình; màu chọn ổn |
| 4 | Ổn |

Nhắc chung: nhóm nào prompt AI chưa kỹ thì prompt lại để logo không bị cứng, không *"màu sắc sặc sỡ quá giống AI"*.

**Liên hệ lý thuyết** (`ngoài slide`): "lạc/chìm trong background" và "không đồng nhất" chính là **nhất quán bên trong** (mục 3) — logo phải hợp với màu và phong cách của cả giao diện.

**Bài 1** *(Hiểu)* — Ba thứ nhóm phải nộp trong bài logo, và định dạng file nộp? · *nguồn: lời thầy*

<details><summary>Hướng giải</summary>

Logo · màu chủ đề · một dòng mô tả ý nghĩa logo. Nộp **PDF**, không nộp file doc.

</details>

---

## Bảng tổng hợp

| Khái niệm | Câu hỏi nó trả lời | Ví dụ chữa tại lớp | Slide |
|---|---|---|---|
| Nhân tố con người | Người dùng bị giới hạn ở đâu? | quá nhiều thông tin → quên | s6 |
| 6 nguyên lý | Đối phó với giới hạn đó thế nào? | ô tìm kiếm (nhất quán bên ngoài) | s7–8 |
| Usability | Giao diện có hiệu quả không — cho ai? | thanh cuộn ngang, đồng hồ | s11–23 |
| UI trong quy trình | Khi nào lo usability? | bảo trì tốn nhất | s12 |
| Learnability · ẩn dụ | Có tự học được không? | RealCD | s27–29 |
| Doing/Watching/Help | Người dùng học thế nào? | F1, manual điện thoại | s30–37 |
| Hình ảnh > chữ | Làm sao để nhớ được? | 10 cụm từ vs 10 hình | s38–41 |

| Trục | Câu hỏi `[c1a s21]` | Ai cần nhất `[c1a s22]` | Vi phạm điển hình trong buổi |
|---|---|---|---|
| Learnability | Dễ hiểu cách dùng? | người mới | RealCD |
| Efficiency | Dùng nhanh? | chuyên gia | thanh cuộn ngang, đồng hồ quay một chiều |
| Safety | Dễ mắc lỗi? Dễ phục hồi? | nhiệm vụ rủi ro cao | đồng hồ lố kim, gán đè phím tắt |

---

## Sơ đồ

```
                 Người dùng (giới hạn: nhớ ~7, hay sai, mỗi người một kiểu)
                                   │
                    6 nguyên lý thiết kế [s7–8]
                                   │
                    "Tốt hơn cho ai?" [s11]
                                   │
        ┌──────────── USABILITY = L + E + S [s20] ────────────┐
        │                          │                          │
  LEARNABILITY                EFFICIENCY                   SAFETY
  dễ học?                     nhanh?                       ít lỗi, phục hồi được?
  · ẩn dụ (đừng lạm dụng)     · (buổi sau)                 · (buổi sau)
  · học bằng Doing/Watching
  · Help ngắn, tìm được
  · hình > chữ
        │
  Người mới ───(theo thời gian)───► Chuyên gia   [s22]
```

---

## Gợi ý thi

Không có câu kiểu *"sẽ thi"* trong buổi này (môn không thi viết — cuối kỳ là đồ án).
Quy định ảnh hưởng điểm đã ghi vào `IMPORTANT_NOTES.md` mục 4: **nộp PDF**, bài logo hạn 1 tuần tính điểm quá trình, câu hỏi điểm cộng trả lời trong comment.

---

## Deadline phát sinh

| Việc | Hạn nộp | Đã ghi vào `admin/tasks-2026-2027-S1.md` |
|---|---|---|
| Logo + màu chủ đề + mô tả (nhóm) — ảnh chụp gửi comment Teams | 2026-11-06 21:00 (tại lớp) | gộp vào dòng dưới |
| Bài logo trên hệ thống (nhóm, PDF) | **2026-11-13** = 2026-11-06 + 1 tuần — giờ ❓ | ✅ |

---

## Chỗ chưa rõ

> ❓ **CẦN XÁC MINH:** đáp án `[c1a s23]` — bệ phóng tên lửa và cửa quay tàu điện ngầm cần trục nào; thầy không giảng. Note ghi suy luận `ngoài slide`.

> ❓ **CẦN XÁC MINH:** giờ chốt của bài logo trên hệ thống (thầy chỉ nói *"deadline … một tuần"*) và nhóm 8 đã nộp chưa.

> ❓ **CẦN XÁC MINH:** transcript ghi *"tuần sau mình sẽ học thực hành"* — thực tế buổi thực hành 1 diễn ra 2026-11-15 (học bù, L03). Chưa rõ buổi 2026-11-13 có học không.

---

## Tự kiểm tra

**1.** Công thức Usability, và mỗi thành phần ứng với ai cần nhất?

<details><summary>Đáp án</summary>

Usability = Learnability + Efficiency + Safety. Người mới cần L, chuyên gia cần E; Safety tuỳ nhiệm vụ (rủi ro cao như bệ phóng tên lửa). Không ai mãi là người mới hay chuyên gia `[c1a s22]`.

</details>

**2.** Đồng hồ chọn giờ ở `[c1a s16]` vi phạm những trục nào, sửa thế nào?

<details><summary>Đáp án</summary>

L: phải đọc chú thích chuột trái/phải. E: chỉnh phút tốn nhiều bước. S: lỡ quá kim là phải quay thêm gần một vòng. Sửa: cho nhập trực tiếp; tối thiểu cho kéo thẳng kim.

</details>

**3.** Nhất quán bên trong và bên ngoài khác nhau thế nào? Cho mỗi loại một ví dụ.

<details><summary>Đáp án</summary>

Bên trong: đồng bộ giữa các màn hình của chính app (màu, icon, font, vị trí nút). Bên ngoài: theo quy ước của các app người dùng đã quen (ô tìm kiếm là thanh dài + kính lúp).

</details>

**4.** Vì sao slide nói phép ẩn dụ "không nên quá lạm dụng"? Dẫn ví dụ trong buổi.

<details><summary>Đáp án</summary>

Ẩn dụ chỉ giúp khi người dùng biết đồ vật gốc. RealCD dùng nhiều ẩn dụ trừu tượng (ô vuông 1/2 ô, đèn xanh, ô số 1) nên người dùng không đoán được, phải bấm thử → Learnability kém.

</details>

**5.** Theo thầy, bước nào trong quy trình Phân tích → Thiết kế → Hiện thực → Kiểm thử → Bảo trì tốn nhiều thời gian nhất, vì sao? Điều đó liên quan thế nào đến câu "User luôn luôn đúng"?

<details><summary>Đáp án</summary>

Bảo trì — giao diện phải cập nhật liên tục theo nhu cầu người dùng và thiết bị mới (vd app ngân hàng cập nhật khi iPhone mới ra). Vì người dùng gặp khó luôn là trách nhiệm của designer, phản hồi của họ sau release là nguồn sửa giao diện liên tục, không đổ lỗi cho người dùng.

</details>

---

## Liên kết

- Buổi trước: [L01 — Giới thiệu môn học](L01-course-introduction.md) · Buổi sau: [L03 — Khảo sát người dùng và wireframe](L03-user-survey-and-wireframe.md)
- Ghi chú quan trọng của môn: [`../IMPORTANT_NOTES.md`](../IMPORTANT_NOTES.md)
- Slide: [`Chuong 1-Cac nguyen ly TKGD_Usability - Learnability - 1 - Class.pdf`](<../materials/slides/Chuong 1-Cac nguyen ly TKGD_Usability - Learnability - 1 - Class.pdf>)
- Phần tiếp theo của Chương 1: `Chuong 1-…Learnability(tt)_Efficiency - 2`, `Chuong 1-…Safety - 3`
- Seminar nhóm 8 (DOET ch.5 *To Err Is Human*) liên quan trực tiếp tới trục **Safety**: [seminar2](../assignments/seminar2/README.md)
