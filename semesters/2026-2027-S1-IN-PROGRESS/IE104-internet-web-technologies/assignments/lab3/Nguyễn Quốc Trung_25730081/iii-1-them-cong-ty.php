<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";

if (isset($_POST["Submit"])) {
    $maCongTy = trim($_POST["ma"]);
    $tenCongTy = trim($_POST["ten"]);
    $diaChi = trim($_POST["diachi"]);

    if ($maCongTy === "" || $tenCongTy === "") {
        $thongBao = "Vui lòng nhập đầy đủ mã và tên";
        $loaiThongBao = "danger";
    } elseif (mb_strlen($maCongTy) > 40 || mb_strlen($tenCongTy) > 40 || mb_strlen($diaChi) > 40) {
        $thongBao = "Mỗi ô chỉ được nhập tối đa 40 ký tự";
        $loaiThongBao = "danger";
    } else {
        try {
            $sql = "INSERT INTO CONGTY (MaCongTy, TenCongTy, DiaChi) VALUES (?, ?, ?)";
            $stmt = $connect->prepare($sql);
            $stmt->bind_param("sss", $maCongTy, $tenCongTy, $diaChi);
            $stmt->execute();
            $thongBao = "Thêm thành công";
            $loaiThongBao = "success";
        } catch (mysqli_sql_exception $loi) {
            $loaiThongBao = "danger";
            if ($loi->getCode() === 1062) {
                $thongBao = "Thêm không thành công: mã đã tồn tại";
            } else {
                $thongBao = "Thêm không thành công: " . $loi->getMessage();
            }
        }
    }
}

$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>III - Bài 1: Thêm công ty</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">III - Bài 1: Thêm công ty</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<form method="post">
    <table class="bang-form">
        <tr><th colspan="2">Thêm công ty</th></tr>
        <tr>
            <td>Mã công ty</td>
            <td><input type="text" name="ma" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Tên công ty</td>
            <td><input type="text" name="ten" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Địa chỉ</td>
            <td><input type="text" name="diachi" maxlength="40"></td>
        </tr>
        <tr>
            <td></td>
            <td>
                <input type="submit" name="Submit" value="Thêm">
                <input type="reset" value="Reset">
            </td>
        </tr>
    </table>
</form>
</div>
</body>
</html>
