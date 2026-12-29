<?php
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

try {
    $connect = new mysqli("localhost", "root", "", "quanlynhansu");
    $connect->set_charset("utf8");
} catch (mysqli_sql_exception $loi) {
    die("Không thể kết nối cơ sở dữ liệu: " . $loi->getMessage());
}
?>
