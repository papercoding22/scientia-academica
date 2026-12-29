<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";

if (isset($_POST["Submit"])) {
    $maChiNhanh = trim($_POST["ma"]);
    $tenChiNhanh = trim($_POST["ten"]);
    $diaChi = trim($_POST["diachi"]);
    $maCongTy = $_POST["macongty"];

    if ($maChiNhanh === "" || $tenChiNhanh === "") {
        $thongBao = "Vui lòng nhập đầy đủ mã và tên";
        $loaiThongBao = "danger";
    } elseif (mb_strlen($maChiNhanh) > 40 || mb_strlen($tenChiNhanh) > 40 || mb_strlen($diaChi) > 40) {
        $thongBao = "Mỗi ô chỉ được nhập tối đa 40 ký tự";
        $loaiThongBao = "danger";
    } elseif ($maCongTy === "") {
        $thongBao = "Vui lòng chọn công ty";
        $loaiThongBao = "danger";
    } else {
        try {
            $sql = "INSERT INTO CHINHANH (MaChiNhanh, TenChiNhanh, DiaChi, MaCongTy) VALUES (?, ?, ?, ?)";
            $stmt = $connect->prepare($sql);
            $stmt->bind_param("ssss", $maChiNhanh, $tenChiNhanh, $diaChi, $maCongTy);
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

$danhSachCongTy = $connect->query("SELECT MaCongTy, TenCongTy FROM CONGTY ORDER BY MaCongTy");
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IV - Bài 2: Thêm chi nhánh</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">IV - Bài 2: Thêm chi nhánh</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<form method="post">
    <table class="bang-form">
        <tr><th colspan="2">Thêm chi nhánh</th></tr>
        <tr>
            <td>Mã chi nhánh</td>
            <td><input type="text" name="ma" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Tên chi nhánh</td>
            <td><input type="text" name="ten" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Địa chỉ</td>
            <td><input type="text" name="diachi" maxlength="40"></td>
        </tr>
        <tr>
            <td>Tên công ty</td>
            <td>
                <select name="macongty" required>
                    <option value="">-- Chọn công ty --</option>
                    <?php
                    while ($row = $danhSachCongTy->fetch_assoc()) {
                        $ma = htmlspecialchars($row["MaCongTy"]);
                        $ten = htmlspecialchars($row["TenCongTy"]);
                        echo "<option value='" . $ma . "'>" . $ten . "</option>";
                    }
                    ?>
                </select>
            </td>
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
