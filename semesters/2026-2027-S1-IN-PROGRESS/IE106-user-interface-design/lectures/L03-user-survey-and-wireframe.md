# L03 — Khảo sát người dùng và phác thảo wireframe (User survey & wireframe) — Thực hành 1

| | |
|---|---|
| Môn | `IE106` Thiết kế giao diện người dùng |
| Buổi | 03 — **buổi học bù**, thực hành 1 |
| Ngày | 2026-11-15 (Chủ Nhật) |
| Giảng viên | Nguyễn Thành Luân |
| Transcript | [`_raw/L03-2026-11-15-transcript.md`](_raw/L03-2026-11-15-transcript.md) · bản `.vtt` gốc: [`_raw/Buổi 3 - Chủ Nhật, 15_11_2026 -  Thực hành Buổi 1.vtt`](<_raw/Buổi 3 - Chủ Nhật, 15_11_2026 -  Thực hành Buổi 1.vtt>) |
| Slide liên quan | [`Chuong 2-Quy trinh TKGD - 3 - Class.pdf`](<../materials/slides/Chuong 2-Quy trinh TKGD - 3 - Class.pdf>) — buổi này **không chiếu slide**, chỉ giao và chữa bài |

**Cách đọc nguồn:** `[c2a sN]` = slide `Chuong 2-Quy trinh TKGD - 3` trang N; `[mm:ss]` = mốc transcript.
Transcript chỉ có 3 lượt nói, phần lớn nằm trong lượt `[13:10]` và `[01:10:57]`.
Buổi này là buổi làm bài: thầy giao **Bài thực hành 1**, cho nhóm làm form khảo sát tại lớp rồi chữa từng nhóm.
Phần lý thuyết dưới đây nối yêu cầu của thầy với Chương 2; phần gốc rễ, analogy, ví dụ và bài tự đặt là **ngoài slide**.

> ⚠️ Bài thực hành 1 **đang có hạn nộp**. Note này chỉ ghi yêu cầu và lý thuyết nền, không chứa lời giải.
> Phần bài tập bên dưới dùng đề tài khác với đề tài của nhóm.

---

## Mục lục

- [Tóm tắt một đoạn](#tóm-tắt-một-đoạn)
- [Gốc rễ của cả buổi](#gốc-rễ-của-cả-buổi)
- [Nội dung chính](#nội-dung-chính)
  - [1. Bài thực hành 1 — yêu cầu (Lab 1 requirements)](#1-bài-thực-hành-1--yêu-cầu-lab-1-requirements)
  - [2. Khảo sát nhu cầu người dùng (User survey)](#2-khảo-sát-nhu-cầu-người-dùng-user-survey)
  - [3. Phác thảo màn hình Home (Sketch / Wireframe)](#3-phác-thảo-màn-hình-home-sketch--wireframe)
  - [4. Thiết kế logo có hỗ trợ AI (AI-assisted logo)](#4-thiết-kế-logo-có-hỗ-trợ-ai-ai-assisted-logo)
- [Bảng tổng hợp](#bảng-tổng-hợp)
- [Sơ đồ](#sơ-đồ)
- [Gợi ý thi](#gợi-ý-thi)
- [Deadline phát sinh](#deadline-phát-sinh)
- [Chỗ chưa rõ](#chỗ-chưa-rõ)
- [Tự kiểm tra](#tự-kiểm-tra)
- [Liên kết](#liên-kết)

---

## Tóm tắt một đoạn

Buổi học bù (không điểm danh) để làm **Bài thực hành 1**. Bài làm theo nhóm, **một người nộp**, hạn **2 tuần**, gồm 4 phần:
mô tả tổng quan đề tài · link form khảo sát · logo (phần **duy nhất** được dùng AI) · wireframe màn hình Home.
Trọng tâm buổi là form khảo sát: **đúng 3 section** (thông tin người điền không định danh → nhu cầu sử dụng → chọn phương án giao diện có
**hình minh hoạ**), 25–30 câu, câu hỏi bắt buộc, tiêu đề có mã lớp, cần **từ 50 người điền trở lên**. Mục đích: quyết định thiết kế theo
**ý kiến số đông** thay vì ý riêng của nhóm — đúng tinh thần thiết kế lấy người dùng làm trung tâm ở Chương 2. Wireframe chỉ cần khung
các thành phần (navbar, menu, footer…), không màu, không chi tiết.

---

## Gốc rễ của cả buổi

*Sơ đồ suy luận ngoài slide, bám theo quy trình ở `[c2a s7]`.*

```mermaid
flowchart TD
  A["Vấn đề gốc: nhóm thiết kế không phải người dùng<br/>→ chọn theo ý mình dễ sai"] --> B["Mô tả đề tài<br/>làm cho ai, để làm gì"]
  B --> C["Khảo sát<br/>người dùng là ai · cần gì · thích phương án nào"]
  C -->|"có dữ liệu số đông"| D["Wireframe Home<br/>chỉ khung thành phần, rẻ để sửa"]
  B --> E["Logo<br/>nhận diện — được dùng AI"]
  D -->|"Ch.2: đánh giá cùng người dùng rồi lặp"| F["Prototype trên Figma (đồ án)"]
```

---

## Nội dung chính

### 1. Bài thực hành 1 — yêu cầu (Lab 1 requirements)

*(mục phụ — bản rút gọn: đây là yêu cầu bài, không phải khái niệm)*

**Yêu cầu theo lời thầy** `[13:10]`, `[01:10:57]`:

| # | Phần | Làm gì | Ghi chú của thầy |
|---|---|---|---|
| 1 | Mô tả tổng quan đề tài | Đề tài làm gì, sẽ như thế nào — vd *"thiết kế một cái website cho một cái công ty bán hàng nội thất"* | Nhiều nhóm đã làm ở buổi trước |
| 2 | Link khảo sát | Google Form theo mục 2 bên dưới | Làm tại lớp ~30 phút rồi gửi thầy chữa |
| 3 | Logo | Logo hợp với giao diện app/mobile/web của nhóm | *"phần duy nhất là mình cho phép cái AI"* |
| 4 | Phác thảo màn hình Home | Wireframe các thành phần trên màn hình Home | *"không có cần lên màu, không có cần chi tiết"* |

- Làm theo **nhóm đã đăng ký**; *"mình chỉ nhận một bài thôi là đại diện một người"* — không để mỗi thành viên nộp một bản giống nhau.
- **Hạn 2 tuần** `[13:10]`. Cách nộp và nội dung cần nộp xem *submission* thầy tạo trên **website môn học** `[01:10:57]`.
- Buổi này **không điểm danh** vì là buổi học bù `[01:10:57]`.

**Trực giác:** bài 1 là bước "hiểu người dùng và phác khung" — nền cho cả đồ án 50% phía sau.

---

### 2. Khảo sát nhu cầu người dùng (User survey)

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Ngữ cảnh:** bước đầu tiên của quy trình thiết kế là *"Phân tích và tìm hiểu hoạt động của người dùng"* `[c2a s7]`.
- **Vấn đề gốc:** nhóm thiết kế quyết định màu, menu, bố cục theo gu của mình, trong khi người dùng thật có thể khác hẳn.
- **Những sự thật nền:**
  1. Người thiết kế không phải người dùng — họ biết quá nhiều về sản phẩm.
  2. Một người được hỏi chỉ là một ý kiến; cần **nhiều người** thì mới thấy xu hướng.
  3. Người được hỏi không phải designer: chữ mô tả như "dock bar", "menu kiểu hamburger" họ không hình dung ra.
- **Suy luận:** (1) ⇒ phải hỏi người dùng. (2) ⇒ hỏi bằng form gửi được cho nhiều người, có ngưỡng tối thiểu (≥ 50). (3) ⇒ câu hỏi về giao diện phải
  **kèm hình** để người điền chọn bằng mắt. Ngoài ra form dài làm người điền bỏ ngang ⇒ giới hạn số section.
- **Nếu không có nó thì sao?** Nhóm chọn tông tối "cho ngầu" cho app bán nội thất, trong khi đa số người điền muốn tông sáng — chỉ phát hiện khi đồ án đã vẽ xong hết màn hình.

**Định nghĩa hình thức** `[c2a s19]` — nguyên văn:

> User Centered Design:
> ▪ Thiết kế lặp đi lặp lại.
> ▪ Tập trung vào người dùng và nhiệm vụ.
> ▪ Đánh giá liên tục.

Slide đặt hai câu hỏi mà khảo sát trả lời trực tiếp: *"Xác định 'chân dung' của User ???"* `[c2a s20]` và *"Tìm hiểu nhu cầu của User: các kỹ thuật ?????"* `[c2a s21]`.
Hai trang này chỉ có câu hỏi, đáp án do thầy giảng miệng — ❓ chưa có transcript buổi lý thuyết tương ứng.

**Cấu trúc form theo yêu cầu của thầy** `[13:10]`, `[01:10:57]`:

| Section | Mục đích | Hỏi gì | Không được |
|---|---|---|---|
| 1. Thông tin người điền | Biết người dùng là ai — *"chân dung"* | Giới tính, tuổi, khu vực sinh sống… | **Không hỏi tên, email**, thông tin định danh |
| 2. Nhu cầu sử dụng | Chức năng nào cần, dùng có thường xuyên không, tần suất, mong muốn | Vd app nghe nhạc: dùng tính năng nào, bao lâu một lần | — |
| 3. Giao diện | Nhờ người dùng **chốt phương án** nhóm còn phân vân | Màu chủ đề, kiểu menu, vị trí nút… | Không chỉ để chữ — **mỗi option kèm ảnh mẫu** |

Ràng buộc chung:
- **Đúng 3 section** — *"chia nhiều quá là mọi người điền mệt"* (lời chữa nhóm 6).
- **25–30 câu**, tuỳ nhu cầu hỏi.
- Đặt **câu hỏi bắt buộc** (lời chữa nhóm 3).
- **Tiêu đề có mã lớp** môn và có **description** đầy đủ, để người điền thấy đáng tin.
- Cần **≥ 50 người điền**: gửi group lớp, nhờ các nhóm khác, group lớp/trường khác.

#### 💡 Giải thích dễ hiểu

**Trực giác:** trước khi vẽ, đi hỏi khách xem họ là ai, cần gì, thích kiểu nào — bằng hình chứ không bằng thuật ngữ.

**Analogy đời thường:** quán cà phê sắp mở hỏi khách quen. Phần 1 = *bạn là ai* (sinh viên hay dân văn phòng, ở quận nào); phần 2 = *bạn hay uống gì, mấy lần một tuần*;
phần 3 = *đưa 3 tấm ảnh thiết kế quán, bạn thích tấm nào*. Không ai hỏi số CMND của khách.
*Chỗ analogy vỡ:* khách quen quán đã là khách thật; người điền form của nhóm thường là sinh viên cùng lớp, **chưa chắc** đúng nhóm người dùng mục tiêu —
nên section 1 càng quan trọng để lọc lại.

**Ví dụ nhỏ nhất** — 3 câu cho đề tài *app nghe nhạc* (tự đặt, khác đề tài nhóm):

| Section | Câu | Kiểu trả lời |
|---|---|---|
| 1 | Bạn bao nhiêu tuổi? | Chọn khoảng: <18 · 18–24 · 25–34 · ≥35 |
| 2 | Bạn nghe nhạc trên điện thoại bao lâu một lần? | Hằng ngày · vài lần/tuần · hiếm khi |
| 3 | Bạn thích thanh điều hướng nào? | 3 option, **mỗi option là ảnh chụp** một kiểu: tab bar dưới đáy · menu cạnh trái · nút nổi |

Nếu 50 người điền và 34 người chọn tab bar dưới đáy → 68% → wireframe Home dùng tab bar.

#### 💻 Code & thực tế

không áp dụng — công cụ là Google Forms, không cần code.

> **Trong production** (`ngoài slide`): team product làm survey định lượng giống vậy, nhưng thường đi kèm **phỏng vấn** vài người để hiểu *vì sao* họ chọn;
> câu hỏi kiểu "bạn thích phương án nào" chỉ cho sở thích, không chứng minh phương án đó dễ dùng hơn — cái đó cần usability test (Chương 4).

#### ✍️ Bài tập

**Bài 1** *(Hiểu)* — Form khảo sát app đặt đồ ăn có câu *"Họ tên của bạn?"* và *"Email liên hệ?"* ở section 1. Sửa thế nào? · *nguồn: tự đặt, dựa trên lời chữa bài*

> 🔑 **Kiến thức mở khoá:** section 1 để dựng *chân dung* người dùng `[c2a s20]`, không cần định danh; thầy dặn không hỏi tên, email.

<details><summary>Hướng giải</summary>

Bỏ hai câu đó. Thay bằng câu cho biết người dùng thuộc nhóm nào: tuổi, giới tính, khu vực sinh sống, có thể thêm nghề nghiệp. Lợi ích kèm theo: người điền yên tâm hơn nên dễ đạt đủ 50 phản hồi.

</details>

**Bài 2** *(Phân tích)* — Một form có 6 section, section giao diện có câu *"Bạn thích dock bar hay sidebar?"* chỉ có chữ. Nêu hai lỗi theo lời thầy và hậu quả của mỗi lỗi. · *nguồn: tự đặt*

> 🔑 **Kiến thức mở khoá:** sự thật nền 3 (người điền không hình dung được thuật ngữ) và ràng buộc *đúng 3 section*.

<details><summary>Hướng giải</summary>

(1) Quá nhiều section → người điền mệt, bỏ ngang → khó đủ 50 phản hồi. Gộp về 3 section. (2) Option chỉ có chữ → người điền chọn bừa vì không biết dock bar là gì → dữ liệu giao diện vô nghĩa. Mỗi option kèm ảnh mẫu.

</details>

**Chốt mục:** 3 section — *ai · cần gì · thích phương án nào*; không hỏi thông tin định danh; option giao diện phải có hình; ≥ 50 người điền. Bẫy: hỏi kiểu "bạn có thích app đẹp không" — câu không giúp chốt quyết định thiết kế nào.

---

### 3. Phác thảo màn hình Home (Sketch / Wireframe)

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Ngữ cảnh:** quy trình ở `[c2a s7]` đi từ *phân tích người dùng* → *xây dựng mẫu thử trên giấy* → *đánh giá thiết kế cùng với người dùng* → lặp.
- **Vấn đề gốc:** vẽ ngay bản đẹp đủ màu thì tốn công, và người xem góp ý về màu/font thay vì về bố cục.
- **Những sự thật nền:** (1) bản phác càng rẻ thì càng dám sửa, dám vứt; (2) người xem sẽ bình luận vào thứ nổi bật nhất trên bản vẽ.
- **Suy luận:** (1) + (2) ⇒ bước đầu chỉ vẽ **khung thành phần**, bỏ màu và chi tiết ⇒ góp ý dồn vào *có những thành phần nào, đặt ở đâu* ⇒ **wireframe/sketch**.
- **Nếu không có nó thì sao?** Nhóm tô màu xong 10 màn hình rồi khảo sát mới cho thấy người dùng muốn menu khác → làm lại cả 10.

**Định nghĩa hình thức** `[c2a s7–s14]`: slide gọi các mức mẫu thử là **Sketch** `[c2a s8]` → **Paper Prototypes** `[c2a s10–11]` → **Computer Mockups** `[c2a s12–13]`.
Ví dụ sketch ở `[c2a s8]` là trang quản lý lớp học vẽ tay: logo góc trái, menu dọc (Home, Calendar, Classes), bảng điểm và danh sách bài tập trong tuần —
chỉ nét bút, không màu.

Yêu cầu của thầy cho bài 1 `[13:10]`, `[01:10:57]`: phác **màn hình Home** dạng *wireframe* — website thì có *navbar*, các thành phần, *menu*, *footer*; app thì màn hình đầu tiên người dùng vào;
*"chỉ cần cho biết được là … có những cái thành phần nào là ok"*.

#### 💡 Giải thích dễ hiểu

**Trực giác:** vẽ cái khung xem đồ đạc đặt ở đâu, chưa sơn tường.

**Analogy đời thường:** bản vẽ mặt bằng căn hộ — biết phòng khách ở đâu, bếp ở đâu, cửa ra vào hướng nào; chưa chọn màu sơn, chưa mua sofa.
*Chỗ analogy vỡ:* mặt bằng nhà gần như cố định sau khi xây, còn wireframe được sinh ra để **bị sửa nhiều vòng** sau mỗi lần đánh giá với người dùng.

**Ví dụ nhỏ nhất** — wireframe Home của một website bán nội thất (ví dụ thầy nêu, `ngoài slide` về bố cục cụ thể):

```
┌──────────────────────────────────────────────┐
│ [LOGO]   Sản phẩm  Phòng  Khuyến mãi   🔍 🛒 │  ← navbar
├──────────────────────────────────────────────┤
│           [ ẢNH BANNER + nút Mua ]           │  ← hero
├──────────────────────────────────────────────┤
│ [Phòng khách] [Phòng ngủ] [Bếp] [Văn phòng]  │  ← danh mục
├──────────────────────────────────────────────┤
│ [SP] [SP] [SP] [SP]   ← bán chạy             │
├──────────────────────────────────────────────┤
│ Liên hệ · Chính sách · Mạng xã hội           │  ← footer
└──────────────────────────────────────────────┘
```

Chỉ ô và nhãn, không màu, không ảnh thật — đủ để cả nhóm và người xem bàn *thứ tự các khối* có hợp lý không.

#### 💻 Code & thực tế

không áp dụng — vẽ trên giấy hoặc Figma.

> **Trong production** (`ngoài slide`): dev thường nhận *high-fidelity mockup*, nhưng ở giai đoạn discovery team design vẫn đi qua low-fi wireframe; thấy wireframe đổi nhiều là dấu hiệu tốt, không phải dấu hiệu chậm.

#### ✍️ Bài tập

**Bài 1** *(Vận dụng)* — Khảo sát app nghe nhạc (mục 2, ví dụ nhỏ nhất) cho 68% chọn tab bar dưới đáy. Phác wireframe màn hình Home bằng ASCII với tab bar 4 tab. · *nguồn: tự đặt*

> 🔑 **Kiến thức mở khoá:** wireframe chỉ cần khung thành phần; kết quả section 3 của khảo sát quyết định thành phần điều hướng.

<details><summary>Hướng giải</summary>

```
┌───────────────────┐
│ Xin chào   🔍  👤 │
│ [Playlist gợi ý]  │
│ [Nghe gần đây]    │
│ [Album mới]       │
│ ▶ thanh đang phát │
├───────────────────┤
│ 🏠  🔍  📚  👤    │ ← tab bar (theo khảo sát)
└───────────────────┘
```

Không thêm màu, không ảnh thật. Thanh đang phát đặt sát trên tab bar để ngón cái với tới (suy luận `ngoài slide`).

</details>

**Chốt mục:** wireframe = khung + nhãn, không màu; mỗi khối nên truy được về một nhu cầu hoặc một kết quả khảo sát. Bẫy: tô màu và chọn font ngay ở bài 1.

---

### 4. Thiết kế logo có hỗ trợ AI (AI-assisted logo)

*(mục phụ — bản rút gọn)*

**Nội dung** `[13:10]`: thiết kế logo phù hợp với giao diện app/mobile/website của nhóm. *"Cái phần này là cái phần mà mình cho phép người sử dụng AI … phần duy nhất là mình cho phép cái AI"* — để tiết kiệm thời gian.
Nhóm đã phác logo từ buổi trước thì cập nhật lại vào bài thực hành `[01:10:57]`.

**Trực giác:** logo không phải trọng tâm kỹ năng của môn, nên thầy cho dùng AI; các phần còn lại phải tự làm.

**Bài 1** *(Nhớ)* — Trong 4 phần của bài thực hành 1, phần nào được dùng AI? · *nguồn: lời thầy*

<details><summary>Hướng giải</summary>

Chỉ phần logo. Mô tả đề tài, form khảo sát và wireframe không thuộc phần được phép.

</details>

---

## Bảng tổng hợp

| Phần bài 1 | Câu hỏi nó trả lời | Liên hệ Chương 2 | Lỗi thầy chữa nhiều nhất |
|---|---|---|---|
| Mô tả đề tài | Làm gì, cho ai | Phân tích hoạt động người dùng `[c2a s7]` | — |
| Khảo sát | Người dùng là ai, cần gì, thích phương án nào | Chân dung user, tìm hiểu nhu cầu `[c2a s20–21]` | Section 3 không có hình; quá nhiều section; câu không bắt buộc; thiếu thông tin người điền |
| Logo | Nhận diện | — | — (được dùng AI) |
| Wireframe Home | Thành phần nào, ở đâu | Sketch / mẫu thử trên giấy `[c2a s8]` | — |

---

## Sơ đồ

Lời chữa từng nhóm tại lớp `[13:10]`–`[01:10:57]` — gom theo lỗi:

```
Nhóm 9  ── section 3 thiếu hình cho option; đặt lại tiêu đề có mã lớp + description
Nhóm 7  ── như nhóm 9
Nhóm 6  ── chia quá nhiều section → gộp về 3
Nhóm 3  ── câu hỏi chưa bắt buộc; đặt lại tiêu đề
Nhóm 1  ── thiếu thông tin người điền (tuổi, nơi sống…)
Nhóm 8  ── section 3 sửa lại (thêm hình)          ← nhóm của bạn
Nhóm 5  ── section 3 thêm hình
Nhóm 4  ── section 3 thêm hình
Nhóm 10 ── section 3 tốt, dùng làm mẫu tham khảo; cần thêm câu hỏi cho đa dạng
```

---

## Gợi ý thi

Không có câu kiểu "sẽ thi" trong buổi này. Lưu ý về chấm bài đã ghi vào `IMPORTANT_NOTES.md` mục 4:
chỉ logo được dùng AI; form 3 section, ≥ 50 người điền; một người nộp đại diện nhóm.

---

## Deadline phát sinh

| Việc | Hạn nộp | Đã ghi vào `admin/tasks-2026-2027-S1.md` |
|---|---|---|
| Bài thực hành 1 (nhóm, 4 phần) | **2026-11-29** = 2026-11-15 + 2 tuần — giờ ❓, đối chiếu submission trên website môn | ✅ |
| Form khảo sát đạt ≥ 50 người điền | trước khi nộp bài 1 (thầy không nêu hạn riêng) | gộp vào dòng bài 1 |

---

## Chỗ chưa rõ

> ❓ **CẦN XÁC MINH:** giờ chốt và ngày hạn chính xác của Bài thực hành 1 trên website môn học — thầy chỉ nói *"deadline 2 tuần"*.

> ❓ **CẦN XÁC MINH:** 50 người điền là điều kiện để nộp bài 1, hay là mục tiêu cho đồ án? Thầy nói *"farm thì yêu cầu là từ 50 … người điền farm trở lên"* nhưng không nói gắn với hạn nào.

> ~~❓ **CẦN XÁC MINH:** chưa có transcript **buổi 2** — thầy nhắc buổi trước đã làm phác thảo logo và mô tả đề tài, nên buổi 2 có diễn ra. Nếu có file ghi hình buổi 2, thả vào `_raw/` để xử lý.~~
> ✅ Đã có: buổi 2 ngày 2026-11-06 → [L02](L02-usability-and-learnability.md) (lý thuyết Chương 1 + làm logo nhóm).

> ❓ **CẦN XÁC MINH:** đáp án của các câu hỏi mở trên slide `[c2a s20–22]` (chân dung user, kỹ thuật tìm hiểu nhu cầu, lỗi phổ biến) — slide chỉ có câu hỏi.

---

## Tự kiểm tra

**1.** Bốn phần của Bài thực hành 1 là gì, phần nào được dùng AI?

<details><summary>Đáp án</summary>

Mô tả tổng quan đề tài · link khảo sát · logo · wireframe màn hình Home. Chỉ logo được dùng AI.

</details>

**2.** Form khảo sát chia mấy section, mỗi section để làm gì?

<details><summary>Đáp án</summary>

Đúng 3: (1) thông tin người điền không định danh — giới tính, tuổi, khu vực; (2) nhu cầu và tần suất sử dụng; (3) chọn phương án giao diện, mỗi option kèm ảnh mẫu.

</details>

**3.** Ba đặc điểm của User Centered Design theo slide? Khảo sát ứng với đặc điểm nào?

<details><summary>Đáp án</summary>

Thiết kế lặp đi lặp lại · tập trung vào người dùng và nhiệm vụ · đánh giá liên tục `[c2a s19]`. Khảo sát chủ yếu phục vụ "tập trung vào người dùng và nhiệm vụ".

</details>

**4.** Vì sao wireframe bài 1 không cần màu?

<details><summary>Đáp án</summary>

Wireframe chỉ cần cho thấy có những thành phần nào và đặt ở đâu. Bản rẻ thì dễ sửa sau khi đánh giá với người dùng, và người xem góp ý vào bố cục thay vì màu sắc. Đây là mức Sketch / mẫu thử trên giấy của quy trình `[c2a s7–8]`.

</details>

**5.** Nhóm muốn hỏi người dùng thích menu kiểu nào. Viết câu hỏi thế nào cho đúng ý thầy?

<details><summary>Đáp án</summary>

Đặt trong section 3, là câu bắt buộc, mỗi option là một ảnh mẫu kiểu menu (vd tab bar, sidebar, hamburger) kèm nhãn ngắn. Không chỉ ghi tên thuật ngữ.

</details>

---

## Liên kết

- Buổi trước: [L02 — Usability và Learnability](L02-usability-and-learnability.md) · [L01 — Giới thiệu môn học](L01-course-introduction.md)
- Ghi chú quan trọng của môn: [`../IMPORTANT_NOTES.md`](../IMPORTANT_NOTES.md)
- Slide: [`Chuong 2-Quy trinh TKGD - 3 - Class.pdf`](<../materials/slides/Chuong 2-Quy trinh TKGD - 3 - Class.pdf>)
