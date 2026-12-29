<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";

if (isset($_POST["Submit"])) {
    $maPhong = trim($_POST["ma"]);
    $tenPhong = trim($_POST["ten"]);
    $maChiNhanh = $_POST["machinhanh"];

    if ($maPhong === "" || $tenPhong === "") {
        $thongBao = "Vui lòng nhập đầy đủ mã và tên";
        $loaiThongBao = "danger";
    } elseif (mb_strlen($maPhong) > 40 || mb_strlen($tenPhong) > 40) {
        $thongBao = "Mỗi ô chỉ được nhập tối đa 40 ký tự";
        $loaiThongBao = "danger";
    } elseif ($maChiNhanh === "") {
        $thongBao = "Vui lòng chọn chi nhánh";
        $loaiThongBao = "danger";
    } else {
        try {
            $sql = "INSERT INTO PHONGBAN (MaPhong, TenPhong, MaChiNhanh) VALUES (?, ?, ?)";
            $stmt = $connect->prepare($sql);
            $stmt->bind_param("sss", $maPhong, $tenPhong, $maChiNhanh);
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

$danhSachChiNhanh = $connect->query("SELECT MaChiNhanh, TenChiNhanh FROM CHINHANH ORDER BY MaChiNhanh");
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IV - Bài 3: Thêm phòng ban</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">IV - Bài 3: Thêm phòng ban</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<form method="post">
    <table class="bang-form">
        <tr><th colspan="2">Thêm phòng ban</th></tr>
        <tr>
            <td>Mã phòng ban</td>
            <td><input type="text" name="ma" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Tên phòng ban</td>
            <td><input type="text" name="ten" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Tên chi nhánh</td>
            <td>
                <select name="machinhanh" required>
                    <option value="">-- Chọn chi nhánh --</option>
                    <?php
                    while ($row = $danhSachChiNhanh->fetch_assoc()) {
                        $ma = htmlspecialchars($row["MaChiNhanh"]);
                        $ten = htmlspecialchars($row["TenChiNhanh"]);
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
