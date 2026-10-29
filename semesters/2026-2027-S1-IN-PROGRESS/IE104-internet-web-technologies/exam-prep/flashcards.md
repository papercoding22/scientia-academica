# IE104 — Flashcard

Bản đọc trong repo. Bản import Anki: [flashcards.csv](flashcards.csv).

| | |
|---|---|
| Số thẻ | 15 |
| Cập nhật | 2026-10-29 |

> Nguồn: [note L02 ngày 2026-10-27](../lectures/L02-html-basics.md). TQ = Bai1_TongQuan.pdf; HTML = Bai2.1_HTML.pdf; sN = trang N. Bổ sung ngoài slide được ghi rõ trong thẻ.

## Tag

- L02: tổng quan Web và HTML cơ bản.

## Thẻ

### Thẻ 1
**Mặt trước:** Internet và WWW khác nhau thế nào?
**Mặt sau:** Internet kết nối các mạng; WWW là một dịch vụ trên Internet, dùng HTTP để trao đổi tài nguyên Web. [TQ s7, s15–s16]
**Tag:** L02 Web

### Thẻ 2
**Mặt trước:** Browser, web server và editor khác nhau ở đâu?
**Mặt sau:** Browser yêu cầu và hiển thị tài nguyên; web server phục vụ; editor dùng để soạn source. [TQ s12–s13, s18]
**Tag:** L02 Web

### Thẻ 3
**Mặt trước:** Có database có phải điều kiện bắt buộc để gọi là Web động không?
**Mặt sau:** Không. Slide mô tả tĩnh/động ở mức nhập môn; làm rõ ngoài slide: Web động có thể sinh hoặc xử lý nội dung theo yêu cầu mà không dùng database. File tĩnh có thể chứa JavaScript tương tác. [TQ s20 + bổ sung ngoài slide]
**Tag:** L02 Web

### Thẻ 4
**Mặt trước:** Sáu bước xây dựng một dự án Web trong slide là gì?
**Mặt sau:** Khảo sát hiện trạng → Phân tích → Thiết kế → Lập trình → Kiểm thử → Công bố, cập nhật và bảo trì. [TQ s22]
**Tag:** L02 Process

### Thẻ 5
**Mặt trước:** head, body, title và h1 có vai trò nào?
**Mặt sau:** head chứa metadata; body chứa nội dung trang. title đặt tên tab/tài liệu; h1 là heading trong nội dung, không phải title. [HTML s10–s12, s22]
**Tag:** L02 HTML

### Thẻ 6
**Mặt trước:** UTF-8 là font chữ hay character encoding?
**Mặt sau:** Là character encoding. Khai báo charset phải phù hợp cách file thực sự được lưu; chọn font là việc khác. [HTML s12; làm rõ ngoài slide]
**Tag:** L02 HTML

### Thẻ 7
**Mặt trước:** Có cần đóng img, br, hr và meta không?
**Mặt sau:** Không. Đây là void element; không viết thẻ đóng. Ví dụ thẻ đóng IMG ở HTML s28 mâu thuẫn s27, không sao chép lỗi đó. [HTML s7, s27 + chuẩn HTML ngoài slide]
**Tag:** L02 HTML

### Thẻ 8
**Mặt trước:** Vì sao nhiều dấu cách trong p vẫn chỉ hiện như một khoảng trắng?
**Mặt sau:** Whitespace bị gộp trong cách hiển thị mặc định; pre hoặc CSS white-space có thể giữ khoảng trắng. Dùng character reference lt (viết & + lt + dấu chấm phẩy) để hiển thị dấu nhỏ hơn thay vì mở markup. [HTML s14, s22; giới hạn quy tắc ngoài slide]
**Tag:** L02 Text

### Thẻ 9
**Mặt trước:** Số 2 trong x² và CO₂ dùng tag nào?
**Mặt sau:** Đặt 2 trong phần tử sup sau x để có x²; đặt 2 trong phần tử sub sau CO để có CO₂. Chỉ đặt ký số cần nâng/hạ trong tag. [HTML s17, s71]
**Tag:** L02 Text

### Thẻ 10
**Mặt trước:** Từ pages/products/detail.html tới images/laptop.svg ở gốc demo viết đường dẫn nào?
**Mặt sau:** ../../images/laptop.svg: bắt đầu tại pages/products/, lùi hai cấp về gốc rồi vào images. ../images/laptop.svg sẽ trỏ nhầm pages/images/. [L02 phần đường dẫn; ví dụ tự đặt]
**Tag:** L02 URL

### Thẻ 11
**Mặt trước:** img src, a href và fragment #specs khác nhau ở đâu?
**Mặt sau:** src chỉ tài nguyên ảnh được nhúng; href chỉ đích điều hướng. Bọc img trong a để ảnh có link. detail.html#specs chọn tài liệu rồi tới phần tử id="specs"; id là cách viết hiện nay, ngoài slide. [HTML s27, s33–s36]
**Tag:** L02 Hyperlink

### Thẻ 12
**Mặt trước:** ol/ul dùng khác nhau ra sao và danh sách con nằm ở đâu?
**Mặt sau:** ol biểu đạt thứ tự; ul là tập mục không có thứ tự bắt buộc. Cả hai chứa li; danh sách con nằm trong li cha, trước khi đóng li cha. [HTML s31, s69]
**Tag:** L02 List

### Thẻ 13
**Mặt trước:** Một dt có hai dd thì cấu trúc lồng như thế nào?
**Mặt sau:** dl chứa dt và hai dd cùng cấp, không lồng dd trong dt. Browser hiện giống nhau không chứng minh markup đúng. [HTML s32 + làm rõ cấu trúc chuẩn ngoài slide]
**Tag:** L02 List

### Thẻ 14
**Mặt trước:** colspan khác rowspan thế nào? Bảng ba cột có rowspan="2" ở cột đầu thì hàng kế cần mấy ô thường?
**Mặt sau:** colspan chiếm nhiều cột theo chiều ngang; rowspan chiếm nhiều hàng theo chiều dọc. Hàng kế thêm 2 ô một cột vì vị trí đầu đã bị chiếm. [HTML s38–s40; ví dụ tự đặt]
**Tag:** L02 Table

### Thẻ 15
**Mặt trước:** cellspacing và cellpadding khác nhau ở đâu?
**Mặt sau:** cellspacing là khoảng giữa hai ô; cellpadding là khoảng từ mép ô tới nội dung. Code mới dùng CSS border-spacing với border model phù hợp và padding trên ô. [HTML s39; CSS bổ sung ngoài slide]
**Tag:** L02 Table
