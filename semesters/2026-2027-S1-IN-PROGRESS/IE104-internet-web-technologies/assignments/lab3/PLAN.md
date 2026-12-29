# IE104 — Lab 3 · Kế hoạch triển khai

Chốt ngày 2026-12-29, dựa trên [`requirements-analysis.md`](requirements-analysis.md).
Code: [`Nguyễn Quốc Trung_25730081/`](Nguyễn%20Quốc%20Trung_25730081/).

## Quyết định

| Vấn đề | Đã chọn |
|---|---|
| Phạm vi | Đủ 12 bài: III, IV, V |
| Người viết | AI viết trọn; code đơn giản, không cú pháp viết tắt, không comment |
| Môi trường | XAMPP (PHP 8.1 hoặc 8.2); tắt MySQL 8.4 khi làm lab để nhường cổng 3306 |
| Mức bám code mẫu | Giữ `connect.php`, MySQLi, mỗi bài một trang; thêm prepared statement, `POST` cho thao tác ghi, `try/catch` |
| Dùng chung | Chỉ `connect.php`, CSS và thư viện; mỗi trang tự đủ |
| Giao diện | Khung Bootstrap; form và bảng theo màu, nhãn, thứ tự trong hình của đề |
| jQuery | III.4 xoá dòng không tải lại trang · IV.4 lọc phòng ban · V.2 nạp form |
| Kiểm tra dữ liệu | Mã và tên bắt buộc, tối đa 40 ký tự, lương không âm; kiểm tra ở cả HTML và PHP |
| Xoá | Hỏi xác nhận; IV.6 xoá bốn bảng trong một transaction, không sửa cấu trúc CSDL |
| V.1 | Hiện mọi chi nhánh, server kiểm tra chi nhánh có thuộc công ty không |

## Các bước

- [x] 1. Khung chung: `connect.php`, `index.php`, CSS, thư viện
- [x] 2. Viết 12 bài
- [x] 3. Thử trên PHP 8.1 và MySQL 8.4 tạm
- [ ] 4. Cài XAMPP
- [ ] 5. Import dữ liệu, chép code sang `htdocs/lab3/`, thử lại trên XAMPP, **nhất là IV.6**
- [ ] 6. Xác minh hạn nộp, phần bắt buộc, định dạng nén
- [ ] 7. Nộp bài

## Chạy trên XAMPP

```bash
brew services stop mysql@8.4
sudo /Applications/XAMPP/xamppfiles/xampp start
/Applications/XAMPP/xamppfiles/bin/mysql -u root -e "CREATE DATABASE quanlynhansu"
/Applications/XAMPP/xamppfiles/bin/mysql -u root --default-character-set=utf8mb4 quanlynhansu < "Nguyễn Quốc Trung_25730081/quanlynhansu.sql"
sudo cp -R "Nguyễn Quốc Trung_25730081" /Applications/XAMPP/xamppfiles/htdocs/lab3
```

Chạy từ thư mục `lab3`, rồi mở `http://localhost/lab3/`. Xong việc thì tắt XAMPP và chạy `brew services start mysql@8.4`.

## Kết quả thử ngày 2026-12-29

Các phép thử phía server và thao tác jQuery trên Chrome đều đạt, gồm cả mã trùng, ô trống, quá 40 ký tự,
tên có dấu `'`, lương âm và huỷ xoá.

- **IV.6 chưa được thử nguyên bản:** PHP tạm bị sập khi gọi `begin_transaction()`. Bản thử dùng `START TRANSACTION`,
  `COMMIT`, `ROLLBACK` thay thế; xoá đúng và khôi phục đủ dữ liệu khi gặp lỗi.
- **Lương:** cột `FLOAT` chỉ giữ chính xác số nguyên tới khoảng 16,7 triệu, số lớn hơn có thể lệch vài đồng.
  Đây là giới hạn của file SQL được cung cấp. IV.1 dùng `ROUND(LuongThang, 2)` để PHP không đọc ra số bị làm tròn 6 chữ số.
