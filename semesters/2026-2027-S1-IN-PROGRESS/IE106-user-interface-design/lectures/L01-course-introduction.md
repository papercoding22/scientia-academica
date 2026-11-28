# L01 — Giới thiệu môn học (Course introduction)

| | |
|---|---|
| Môn | `IE106` Thiết kế giao diện người dùng |
| Buổi | 01 |
| Ngày | 2026-10-30 (thứ Sáu) |
| Giảng viên | Nguyễn Thành Luân |
| Transcript | [`_raw/L01-2026-10-30-transcript.md`](_raw/L01-2026-10-30-transcript.md) · bản `.vtt` gốc: [`_raw/Buổi 1 - Thứ Sáu, 30_10_2026.vtt`](<_raw/Buổi 1 - Thứ Sáu, 30_10_2026.vtt>) |
| Slide | [`Chuong 0-Gioi Thieu-class.pdf`](<../materials/slides/Chuong 0-Gioi Thieu-class.pdf>) (10 trang) |

**Cách đọc nguồn:** `[c0 sN]` = slide Chương 0 trang N; `[mm:ss]` = mốc thời gian trong transcript.
Gần như toàn bộ lời giảng nằm trong một lượt nói dài bắt đầu ở `[18:45]`, nên phần lớn trích dẫn chỉ ghi được mốc đó.
Buổi này **chưa học lý thuyết** — thầy nói rõ *"hôm nay mình chưa học lý thuyết"*; buổi sau mới vào Chương 1.
Phần gốc rễ, analogy, ví dụ và bài tự đặt là **ngoài slide**.

---

## Mục lục

- [Tóm tắt một đoạn](#tóm-tắt-một-đoạn)
- [Gốc rễ của cả buổi](#gốc-rễ-của-cả-buổi)
- [Nội dung chính](#nội-dung-chính)
  - [1. Mục tiêu và lộ trình môn học (Course outcomes & roadmap)](#1-mục-tiêu-và-lộ-trình-môn-học-course-outcomes--roadmap)
  - [2. Cách đánh giá (Assessment)](#2-cách-đánh-giá-assessment)
  - [3. Seminar nhóm (Group seminar)](#3-seminar-nhóm-group-seminar)
  - [4. Đồ án cuối kỳ và công cụ prototype (Final project & prototyping tools)](#4-đồ-án-cuối-kỳ-và-công-cụ-prototype-final-project--prototyping-tools)
- [Bảng tổng hợp](#bảng-tổng-hợp)
- [Sơ đồ](#sơ-đồ)
- [Gợi ý thi](#gợi-ý-thi)
- [Deadline phát sinh](#deadline-phát-sinh)
- [Chỗ chưa rõ](#chỗ-chưa-rõ)
- [Tự kiểm tra](#tự-kiểm-tra)
- [Liên kết](#liên-kết)

---

## Tóm tắt một đoạn

Buổi đầu là buổi tổ chức môn. Môn có 4 chương lý thuyết — **nguyên lý → quy trình → kỹ thuật → đánh giá** — cộng
chương 5 Ứng dụng. Điểm gồm **Quá trình 20% · Thực hành 30% · Cuối kỳ 50% · Giữa kỳ 0%**; cuối kỳ là **đồ án nhóm**
(report + thuyết trình + nhận xét cá nhân), **không có bài thi viết**. Lớp chia **10 nhóm, mỗi nhóm 8–10 người**; nhóm làm
seminar ở buổi 4 (báo cáo công cụ thiết kế) hoặc buổi 5 (tóm tắt một chương *The Design of Everyday Things*), 3 bài thực
hành nhóm (dự kiến buổi 3/6/9) và đồ án thiết kế giao diện web/app/mobile trên công cụ có prototype như Figma — không code,
không deploy, không dùng Canva. **Điểm danh chiếm tới ~22% điểm môn**, chỉ mở 15 phút cuối buổi; xin nghỉ phải email trước buổi.

---

## Gốc rễ của cả buổi

*Sơ đồ suy luận ngoài slide — vì sao môn được chia đúng 4 chương theo thứ tự đó, và vì sao cách chấm lại nặng về làm nhóm.*

```mermaid
flowchart TD
  A["Vấn đề gốc: người thiết kế ≠ người dùng<br/>→ giao diện 'mình thấy dễ' chưa chắc người khác dùng được"] --> B["Ch.1 Nguyên lý<br/>tiêu chí thế nào là dễ dùng"]
  B -->|"biết tiêu chí nhưng không biết bắt đầu từ đâu"| C["Ch.2 Quy trình<br/>làm theo thứ tự nào"]
  C -->|"có quy trình nhưng cần dựng từng thành phần"| D["Ch.3 Kỹ thuật<br/>thiết kế các thành phần"]
  D -->|"làm xong nhưng chưa biết đạt chưa"| E["Ch.4 Đánh giá<br/>đo lại theo tiêu chí ở Ch.1"]
  E -->|"sai thì quay lại"| C
  E --> F["Ch.5 Ứng dụng"]
  D -.->|"thiết kế phải thử trước khi code"| G["Đồ án trên công cụ prototype (Figma…)"]
```

---

## Nội dung chính

### 1. Mục tiêu và lộ trình môn học (Course outcomes & roadmap)

#### 📚 Lý thuyết

**Gốc rễ (first principles)** — `ngoài slide`

- **Ngữ cảnh:** mọi phần mềm đều có một lớp con người chạm vào; lớp đó quyết định người dùng có làm được việc của họ hay không.
- **Vấn đề gốc:** người làm ra sản phẩm biết quá rõ hệ thống của mình nên **không thấy** chỗ người mới bị kẹt.
- **Những sự thật nền:**
  1. Người dùng không đọc được suy nghĩ của người thiết kế — họ chỉ thấy những gì hiện trên màn hình.
  2. Sửa thiết kế khi đã code xong đắt hơn nhiều so với sửa trên bản vẽ.
- **Suy luận:** (1) ⇒ cần **tiêu chí khách quan** để đo "dễ dùng" thay cho cảm tính → *nguyên lý*. (2) ⇒ phải đi theo **quy trình**
  có thứ tự và **đánh giá sớm**, trước khi code → *quy trình*, *kỹ thuật*, *đánh giá* xếp thành vòng lặp.
- **Nếu không có nó thì sao?** Thiết kế theo cảm tính của dev → form đăng ký "rõ ràng với mình" nhưng người dùng bỏ ngang, và chỉ phát hiện sau khi đã ship.

**Định nghĩa hình thức** `[c0 s3–s4]` — nguyên văn chuẩn đầu ra:

> §Liệt kê, trình bày được quy trình và kỹ thuật thiết kế giao diện. (LO5)
> §Phân tích và đánh giá giao diện sản phẩm. (LO 5)
> §Thiết kế được giao diện người dùng cho sản phẩm phần mềm theo yêu cầu. (LO 10)
> §Áp dụng được khả năng đọc hiểu tài liệu tiếng Anh, hoạt động nhóm và phát triển kỹ năng giao tiếp, thuyết trình. (LO 7, LO 8)

Thời lượng **45 tiết lý thuyết + 30 tiết thực hành** `[c0 s4]`:

| Chương | Tên (slide) | Câu hỏi chương trả lời — theo lời thầy `[18:45]` | File slide đã có |
|---|---|---|---|
| 1 | Các nguyên lý thiết kế giao diện | Thiết kế cần lưu tâm điều gì | `Chuong 1-…Usability - Learnability - 1`, `…Learnability(tt)_Efficiency - 2`, `…Safety - 3` |
| 2 | Quy trình thiết kế giao diện | Bắt đầu từ đâu, tránh "hoang mang không biết làm từ đâu" | `Chuong 2-Quy trinh TKGD - 3`, `- 4` |
| 3 | Kỹ thuật thiết kế các thành phần trên giao diện | Làm sao cho giao diện dùng được, đáp ứng nhu cầu người dùng | `Chuong 3-Ky thuat TKGD - 5`, `- 6`, `- 7` |
| 4 | Đánh giá giao diện người dùng | Thiết kế xong, chất lượng ra sao, có đạt mục đích ban đầu không | `Chuong 4-Danh gia GDND - 8` |
| 5 | Ứng dụng | — | *(chưa có slide)* |

Tên file slide Chương 1 cho thấy ba tiêu chí sẽ học: **Usability – Learnability, Efficiency, Safety**.

Tài liệu tham khảo `[c0 s8]`: Nguyễn Thịnh (2015) *Đồ họa ứng dụng*; Rob Miller (MIT, 2011) *User Interface Design and Implementation*;
Steve Krug (2006) *Don't Make Me Think*; Rogers, Sharp, Preece (2007) *Interaction Design*; Shneiderman, Plaisant (2010) *Designing the User Interface*;
Steele, Illinsky (2010) *Beautiful Visualization*. Sách dùng cho seminar: Don Norman — [*The Design of Everyday Things*](<../materials/books/The Design of Everyday Things - Don Norman.pdf>).

#### 💡 Giải thích dễ hiểu

**Trực giác:** học cách làm ra màn hình mà người lạ mở lên là biết dùng, rồi chứng minh được điều đó.

**Analogy đời thường:** xây nhà. *Nguyên lý* = quy chuẩn xây dựng (cầu thang cao bao nhiêu thì không vấp); *quy trình* = khảo sát → bản vẽ →
xây; *kỹ thuật* = cách làm từng hạng mục (cửa, cầu thang, công tắc); *đánh giá* = nghiệm thu với chính người ở.
*Chỗ analogy vỡ:* nhà xây xong khó đập đi làm lại, còn giao diện thì được kỳ vọng **lặp** nhiều vòng thiết kế → đánh giá → sửa; với lại
"người ở" của phần mềm là hàng nghìn người khác nhau, không phải một gia chủ.

**Ví dụ nhỏ nhất:** nút "Lưu" của một form 3 ô.

| Chương | Câu hỏi áp vào nút "Lưu" |
|---|---|
| 1 Nguyên lý | Người mới có nhận ra đây là nút bấm không (learnability)? Bấm nhầm có mất dữ liệu không (safety)? |
| 2 Quy trình | Người dùng là ai, họ lưu trong tình huống nào — phải hỏi trước khi vẽ |
| 3 Kỹ thuật | Đặt ở đâu, nhãn gì, trạng thái disabled/loading thế nào |
| 4 Đánh giá | Cho 3 người thử, đếm bao nhiêu người tìm ra nút trong 5 giây |

#### 💻 Code & thực tế

không áp dụng — buổi tổ chức, chưa có kỹ thuật cụ thể.

> **Trong production** (`ngoài slide`): vòng nguyên lý → quy trình → kỹ thuật → đánh giá chính là vòng *discovery → design → usability test → iterate*
> của team product; dev hay gặp nó ở khâu review design trên Figma trước sprint.

#### ✍️ Bài tập

**Bài 1** *(Hiểu)* — Mỗi tình huống sau thuộc chương nào: (a) đo số lỗi người dùng mắc khi đặt vé; (b) quyết định phỏng vấn người dùng trước khi vẽ;
(c) giải thích vì sao nút xoá cần bước xác nhận. · *nguồn: tự đặt*

> 🔑 **Kiến thức mở khoá:** câu hỏi mỗi chương trả lời ở bảng lộ trình — *đánh giá* đo kết quả, *quy trình* là thứ tự bắt đầu, *nguyên lý* là tiêu chí (Safety).

<details><summary>Hướng giải</summary>

(a) Ch.4 Đánh giá — đo chất lượng sau khi thiết kế. (b) Ch.2 Quy trình — bước khởi đầu. (c) Ch.1 Nguyên lý — tiêu chí Safety (file slide `…Safety - 3`).

</details>

**Chốt mục:** nhớ thứ tự 4 chương và câu hỏi mỗi chương trả lời; bẫy — tưởng "đánh giá" là bước cuối, thực ra nó đẩy ngược về quy trình.

---

### 2. Cách đánh giá (Assessment)

*(mục phụ — bản rút gọn, nhưng ảnh hưởng trực tiếp tới điểm)*

**Định nghĩa hình thức** `[c0 s5]`:

| Thành phần đánh giá | Tỷ lệ |
|---|---|
| A1. Quá trình (Seminar, phát biểu, chuyên cần) — A1.1 Chuyên cần (50) · A1.2 Seminar (50) · A1.3 Phát biểu (++) | **20%** |
| A2. Giữa kỳ | **0%** |
| A3. Thực hành (Điểm danh (40%) + Assignments (60%)) | **30%** |
| A4. Cuối kỳ — A4.1 Report · A4.2 Thuyết trình · A4.3 Nhận xét (điểm cá nhân) | **50%** |

Lời thầy bổ sung `[18:45]`:
- Cuối kỳ 50% = **làm đồ án theo nhóm** — *"lưu ý chữ n là làm theo nhóm nha"*.
- Thực hành 30% = **3 bài**, *"trên tinh thần là buổi 3, buổi 6, buổi 9 nhưng có thể là buổi 4 hoặc là 5"*; cuối buổi trước sẽ báo. Làm nhóm, **một người nộp đại diện**; điểm danh tính từng cá nhân.
- Chuyên cần: khoảng **10 buổi**, đi đủ 10 buổi = full. Buổi có thực hành, điểm danh tính **cho cả hai** cột (chuyên cần quá trình + điểm danh thực hành) — vắng buổi đó thì *"mất cả … và mất luôn cả phần điểm danh của thực hành"*.
- Phát biểu: câu hỏi thầy báo có điểm cộng, trả lời đúng được cộng vào điểm quá trình.
- Slide: *"Không vắng quá 2 buổi học"* `[c0 s7]`.

**Trực giác:** hơn một phần năm điểm môn đến từ việc **có mặt và điểm danh đúng lúc**.

**Ví dụ nhỏ nhất** — tỷ trọng thật của điểm danh trong điểm môn (tính tay, `ngoài slide`):

| Cột | Phép tính | % điểm môn |
|---|---|---:|
| Chuyên cần (A1.1) | 50% × 20% | 10% |
| Điểm danh thực hành (A3) | 40% × 30% | 12% |
| **Tổng phụ thuộc điểm danh** | | **22%** |

Vắng 1 buổi thường ≈ mất 10% / 10 buổi = **1% điểm môn**. Vắng 1 buổi có thực hành mất thêm phần điểm danh thực hành
(nếu cột này chỉ tính trên 3 buổi thực hành thì thêm 12% / 3 = 4% → tổng ≈ 5%) — ❓ cách chia cột điểm danh thực hành chưa xác nhận.

**Bài 1** *(Vận dụng)* — Assignments thực hành chiếm bao nhiêu % điểm môn? Một nhóm được 8/10 bài thực hành, đi đủ mọi buổi, thì cột A3 đóng góp bao nhiêu điểm vào thang 10? · *nguồn: tự đặt*

> 🔑 **Kiến thức mở khoá:** A3 = 30%, trong đó Assignments 60% và Điểm danh 40% `[c0 s5]`.

<details><summary>Hướng giải</summary>

Assignments = 60% × 30% = **18%** điểm môn. Cột A3 = 0,4 × 10 + 0,6 × 8 = 8,8 → đóng góp 8,8 × 0,3 = **2,64 điểm**.

</details>

**Chốt mục:** 20 · 0 · 30 · 50; không có thi giữa kỳ hay thi viết cuối kỳ. Bẫy: nghĩ "nghỉ một buổi không sao" — buổi thực hành bị trừ hai cột.

---

### 3. Seminar nhóm (Group seminar)

*(mục phụ — bản rút gọn)*

**Nội dung** `[18:45]`: mục đích chính là **cho nhóm làm quen làm việc với nhau trước đồ án** và trao đổi kiến thức giữa các nhóm.
Mỗi nhóm báo cáo **khoảng 10 phút**, chỉ nói nội dung chính.

| Buổi | Đề tài | Nhóm (bốc thăm tại lớp) |
|---|---|---|
| 4 | Báo cáo **công cụ thiết kế**: là gì, chức năng, cách dùng, và **bắt buộc so sánh với 2 công cụ khác** | Figma — nhóm 9 · Framer — nhóm 5 · Marvel — nhóm 4 · Miro ❓ — nhóm 3 · Proto.io ❓ — nhóm 1 |
| 5 | **"Dịch sách"** *The Design of Everyday Things*: đọc chương được giao, **tóm ý chính** (không dịch từng chữ), báo cáo cho lớp | nhóm 2, 6, 7, 8, 10 — **nhóm 8 (nhóm của bạn): chương 4 + 5** (người dùng xác nhận 2026-11-28); các nhóm khác ❓ |

Mục lục sách (bản PDF trong `materials/books/`, trang 2): ONE *The Psychopathology of Everyday Things* · TWO *The Psychology of Everyday Actions* ·
THREE *Knowledge in the Head and in the World* · FOUR *Knowing What to Do* · FIVE *To Err Is Human* · SIX *The Design Challenge* · SEVEN *User-Centered Design*.
Thầy: mỗi chương *"cũng tầm 40 50 trang"*; nhóm không dịch sách vẫn nên đọc vì *"khá là hay"*.

> ⚠️ Slide `[c0 s6]` ghi *"Thực hiện seminar 'Chương 5: Ứng dụng' theo nhóm"* — khác với lời thầy trên lớp (công cụ + dịch sách). Theo lời trên lớp vì mới hơn.

**Trực giác:** seminar là bài tập "chạy thử nhóm" trước khi nhóm phải gánh đồ án 50%.

**Bài 1** *(Hiểu)* — Nhóm báo cáo Framer cần tối thiểu những phần nào để không thiếu yêu cầu? · *nguồn: tự đặt, dựa trên lời thầy*

> 🔑 **Kiến thức mở khoá:** yêu cầu báo cáo công cụ — là gì · chức năng · cách sử dụng · **so sánh với 2 công cụ còn lại**.

<details><summary>Hướng giải</summary>

Giới thiệu Framer → chức năng chính → demo cách dùng → bảng so sánh với 2 công cụ khác (vd Figma, Marvel), nêu giống/khác. Thiếu phần so sánh là thiếu yêu cầu bắt buộc. Chi tiết khác xem *sheet seminar* thầy gửi.

</details>

---

### 4. Đồ án cuối kỳ và công cụ prototype (Final project & prototyping tools)

*(mục phụ — bản rút gọn)*

**Nội dung** `[18:45]`, `[02:41:58]`:
- Thiết kế giao diện **web, app hoặc mobile** cho một đề tài nhóm tự chọn, đáp ứng nhu cầu một nhóm người dùng nhất định.
- Làm **trên công cụ thiết kế** — *"không có deploy lên web"*; trả lời sinh viên: chỉ dùng công cụ vẽ như Figma, **không code** — *"đúng rồi"*.
- *"Không được thiết kế trên canva"* — phải là công cụ **hỗ trợ thiết kế giao diện và hỗ trợ prototype**; đa số dùng Figma.
- Số lượng màn hình: *"không được quá ít"*, cụ thể sẽ biết ở buổi thực hành. **Bài mẫu** cho xem ở buổi thực hành đầu tiên (buổi 3 hoặc 4).
- Chấm: Report + Thuyết trình + Nhận xét (điểm cá nhân) `[c0 s5]`.

**Gốc rễ** (`ngoài slide`): vì sao cấm Canva? Canva vẽ được **ảnh tĩnh**, còn mục tiêu của môn là **đánh giá được tương tác** (Ch.4) trước khi code.
Prototype bấm được thì người thử mới có hành vi thật để quan sát; ảnh tĩnh chỉ cho ý kiến "đẹp/xấu".

**Trực giác:** đồ án là bản dựng "giả mà bấm được" của một app, đủ để người khác dùng thử.

**Bài 1** *(Phân tích)* — Vì sao một bộ ảnh Canva đẹp vẫn không đạt yêu cầu đồ án dù đủ số màn hình? · *nguồn: tự đặt*

> 🔑 **Kiến thức mở khoá:** yêu cầu "hỗ trợ prototype" + chương 4 Đánh giá cần quan sát người dùng thao tác.

<details><summary>Hướng giải</summary>

Ảnh tĩnh không có luồng chuyển màn hình → không cho người thử thao tác → không đánh giá được learnability/efficiency/safety theo Ch.1 và Ch.4. Thầy cũng cấm Canva trực tiếp.

</details>

> **Trong production** (`ngoài slide`): Figma prototype là thứ PM/designer đưa cho dev ở bước handoff; Framer và Proto.io thiên về prototype tương tác cao, Miro là bảng trắng cho brainstorm/user flow hơn là công cụ dựng UI.

---

## Bảng tổng hợp

| Việc | Cá nhân / nhóm | Khi nào | Ảnh hưởng điểm |
|---|---|---|---|
| Điểm danh | Cá nhân | Cuối mỗi buổi (~21:00–21:30), link mở 15 phút | 10% (chuyên cần) + 12% (điểm danh TH) |
| Phát biểu | Cá nhân | Câu hỏi có điểm cộng trong buổi | Cộng vào A1 |
| Bài tập quá trình | Cá nhân hoặc nhóm, thầy báo từng bài | Hạn trong buổi hoặc **1 tuần** | A1 ❓ (thầy nói "tính vào điểm quá trình") |
| Seminar | Nhóm | Buổi 4 hoặc 5 | 10% (50% × 20%) |
| Bài thực hành (3 bài) | Nhóm, 1 người nộp | Dự kiến buổi 3/6/9, hạn **2 tuần** | 18% |
| Đồ án | Nhóm + điểm cá nhân | Cuối kỳ | 50% |

---

## Sơ đồ

Lịch một buổi học (theo lời thầy `[18:45]`):

```
18:15 ─ giờ chính thức
18:30 ─ mở meeting
18:45 ─ bắt đầu (đợi người đi làm vào đủ)
~20:15–20:30 ─ hết lý thuyết → làm việc nhóm (VẪN Ở TRONG MEETING)
~21:00–21:30 ─ điểm danh (link sống 15 phút) → thầy rời meeting ~21:30
22:00 ─ giờ kết thúc chính thức
```

---

## Gợi ý thi

Không có gợi ý thi trong buổi này. Môn **không có thi viết**: giữa kỳ 0%, cuối kỳ là đồ án `[c0 s5]`.
Lời nhắc liên quan điểm: *"3 cột điểm đó và mình tránh cái việc là bỏ sót một cái cột điểm nào"* `[18:45]` — đã ghi vào `IMPORTANT_NOTES.md` mục 3.

---

## Deadline phát sinh

| Việc | Hạn nộp | Đã ghi vào `admin/tasks-2026-2027-S1.md` |
|---|---|---|
| Điền tên + MSSV vào sheet danh sách nhóm (8–10 người) | trước buổi seminar đầu tiên (buổi 4) — ngày ❓ | ✅ dòng mới |
| Seminar nhóm (buổi 4 công cụ / buổi 5 dịch sách) | buổi 4 hoặc 5 — ngày và nhóm của bạn ❓ | ✅ dòng mới |
| Đồ án cuối kỳ | ❓ | ✅ dòng mới; dòng thi giữa kỳ/cuối kỳ gạch bỏ |
| Trong buổi: nhóm điền tên nhóm + đề tài, chụp màn hình gửi chat | 2026-10-30 ~21:00 (trong buổi) | — đã qua, không ghi |

---

## Chỗ chưa rõ

> ✅ **Đã xác minh (người dùng, 2026-11-28):** bạn ở **nhóm 8**, seminar buổi 5 — tóm tắt **chương 4 *Knowing What to Do*** (PDF trang 97–120, sách tr.81–104) **và chương 5 *To Err Is Human*** (PDF trang 121–156, sách tr.105–140), tổng khoảng 60 trang.

> ❓ **CẦN XÁC MINH:** thứ tự chương sách giao cho nhóm 2, 6, 7, 8, 10 — transcript nhận dạng hỏng (*"nhóm 2 báo cáo chương một nhóm sau bố ca. Chương 2, nhóm 7 … chương 3, 8, 4, 5, 167"*). Nhóm 8 → ch.4 + 5 đã được người dùng xác nhận, khớp đoạn *"8, 4, 5"*. Suy ra (chưa chắc): nhóm 2 → ch.1, 6 → ch.2, 7 → ch.3, 10 → ch.6 + 7 (đoạn *"167"*); xem sheet seminar.

> ❓ **CẦN XÁC MINH:** hai công cụ nhóm 3 và nhóm 1 — transcript ghi *"Mideo"*, *"progo. io"* / *"Mio"*; đoán là **Miro** và **Proto.io**.

> ❓ **CẦN XÁC MINH:** cú pháp tiêu đề email xin nghỉ — transcript chỉ nghe được *"PA em 1 tệ 6.0"*. Thầy đã dán cú pháp vào chat Teams.

> ❓ **CẦN XÁC MINH:** README môn ghi bắt đầu theo lịch 2026-10-23, nhưng buổi 1 thực tế là **2026-10-30**. Nếu lớp học liên tục mỗi thứ Sáu thì buổi 4 = 2026-11-20, buổi 5 = 2026-11-27 — chưa xác nhận lớp có nghỉ tuần nào.

> ❓ **CẦN XÁC MINH:** cột "Điểm danh 40%" của thực hành tính trên mọi buổi hay chỉ 3 buổi thực hành.

---

## Tự kiểm tra

**1.** Bốn chương lý thuyết chính của IE106 theo thứ tự, và mỗi chương trả lời câu hỏi gì?

<details><summary>Đáp án</summary>

Nguyên lý (cần lưu tâm điều gì) → Quy trình (bắt đầu từ đâu) → Kỹ thuật (thiết kế các thành phần sao cho dùng được) → Đánh giá (thiết kế xong có đạt không). Chương 5 là Ứng dụng.

</details>

**2.** Cơ cấu điểm IE106? Có thi giữa kỳ không?

<details><summary>Đáp án</summary>

Quá trình 20% (chuyên cần 50 + seminar 50 + phát biểu cộng) · Giữa kỳ 0% · Thực hành 30% (điểm danh 40% + assignments 60%) · Cuối kỳ 50% (report, thuyết trình, nhận xét cá nhân). Không thi giữa kỳ.

</details>

**3.** Vắng một buổi có thực hành thiệt hại gì hơn vắng buổi thường?

<details><summary>Đáp án</summary>

Mất cả điểm chuyên cần của cột quá trình **và** điểm danh của cột thực hành — thầy gọi là "nhân hệ số 2". Điểm danh tổng cộng chiếm khoảng 22% điểm môn.

</details>

**4.** Muốn nghỉ có phép thì làm gì, và khi nào trạng thái vắng được sửa?

<details><summary>Đáp án</summary>

Gửi email **trước buổi học** tới email thầy (luannt@uit.edu.vn) đúng cú pháp tiêu đề; không nhắn Zalo/Teams; thầy không phản hồi. Đến **buổi 10**, chụp email và comment làm minh chứng, thầy cập nhật một lần — trước đó danh sách vẫn ghi vắng.

</details>

**5.** Đồ án cuối kỳ có cần code không? Vì sao không dùng Canva?

<details><summary>Đáp án</summary>

Không code, không deploy — chỉ thiết kế trên công cụ. Canva bị cấm vì không hỗ trợ prototype tương tác; phải dùng công cụ hỗ trợ thiết kế giao diện và prototype như Figma.

</details>

---

## Liên kết

- Ghi chú quan trọng của môn: [`../IMPORTANT_NOTES.md`](../IMPORTANT_NOTES.md)
- Sách seminar: [`The Design of Everyday Things`](<../materials/books/The Design of Everyday Things - Don Norman.pdf>)
- Buổi sau: Chương 1 — Usability, Learnability (theo lời thầy *"buổi sau mình sẽ học phần lý thuyết đầu tiên"*)
- Khái niệm dùng chung: [`knowledge-base/`](../../../../knowledge-base/)
