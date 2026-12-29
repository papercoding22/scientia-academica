# IE104 — Lab 3 · Kế hoạch triển khai

Chốt ngày 2026-12-29, dựa trên [`requirements-analysis.md`](requirements-analysis.md).
Code: [`Nguyễn Quốc Trung_25730081/`](Nguyễn%20Quốc%20Trung_25730081/).

## Quyết định

| Vấn đề | Đã chọn |
|---|---|
| Phạm vi | Đủ 12 bài: III, IV, V |
| Người viết | AI viết trọn; code đơn giản, không cú pháp viết tắt, không comment |
| Môi trường | ~~XAMPP~~ → PHP Homebrew và MySQL 8.4 có sẵn (đổi 2026-12-29); code vẫn theo cấu hình mặc định của XAMPP |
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
- [x] 4. Cài PHP bằng Homebrew, thử lại nguyên bản với MySQL 8.4 trên máy
- [ ] 5. Thử trên XAMPP (tuỳ chọn, nếu cài được)
- [ ] 6. Xác minh hạn nộp, phần bắt buộc, định dạng nén
- [ ] 7. Nộp bài

## Chạy bằng PHP Homebrew (đang dùng)

Database `quanlynhansu` đã import sẵn trong MySQL 8.4. Từ thư mục `lab3`:

```bash
php -S localhost:8000 -t "Nguyễn Quốc Trung_25730081"
```

Mở `http://localhost:8000`. Muốn trả dữ liệu về ban đầu thì xoá database, tạo lại rồi import `quanlynhansu.sql`.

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

- **Lần 1:** PHP 8.1 và MySQL 8.4 tạm. IV.6 phải thử bằng lệnh SQL tương đương vì PHP tạm sập ở `begin_transaction()`.
- **Lần 2:** PHP 8.6.1 (Homebrew) và MySQL 8.4 trên máy, code nguyên bản. Cả 12 bài đạt, gồm IV.6: xoá đúng,
  và khôi phục đủ dữ liệu khi gặp lỗi giữa chừng.
- **Chưa thử trên XAMPP** (Apache, MariaDB).
- **Lương:** cột `FLOAT` chỉ giữ chính xác số nguyên tới khoảng 16,7 triệu, số lớn hơn có thể lệch vài đồng.
  Đây là giới hạn của file SQL được cung cấp. IV.1 dùng `ROUND(LuongThang, 2)` để PHP không đọc ra số bị làm tròn 6 chữ số.
