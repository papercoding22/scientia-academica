<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";
$tenCanTim = "";
$danhSachNhanVien = [];

if (isset($_GET["Submit"])) {
    $tenCanTim = trim($_GET["ten"]);

    if ($tenCanTim === "") {
        $thongBao = "Vui lòng nhập tên cần tìm";
        $loaiThongBao = "danger";
    } else {
        $mauTim = "%" . addcslashes($tenCanTim, "%_\\") . "%";
        $sql = "SELECT MaNhanVien, TenNhanVien FROM NHANVIEN WHERE TenNhanVien LIKE ? ORDER BY MaNhanVien";
        $stmt = $connect->prepare($sql);
        $stmt->bind_param("s", $mauTim);
        $stmt->execute();
        $result = $stmt->get_result();
        $danhSachNhanVien = $result->fetch_all(MYSQLI_ASSOC);

        if (count($danhSachNhanVien) === 0) {
            $thongBao = "Tìm không thấy";
            $loaiThongBao = "warning";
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
    <title>III - Bài 3: Tìm nhân viên theo tên</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">III - Bài 3: Tìm nhân viên theo tên</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<form method="get">
    <table class="bang-form">
        <tr>
            <td>Tên cần tìm</td>
            <td><input type="text" name="ten" value="<?php echo htmlspecialchars($tenCanTim); ?>" required></td>
        </tr>
        <tr>
            <td colspan="2" class="text-center"><input type="submit" name="Submit" value="Tìm"></td>
        </tr>
    </table>
</form>

<?php
foreach ($danhSachNhanVien as $nhanVien) {
    echo "<div class='mt-3'>";
    echo "<h3 class='h5'>Mã nhân viên tìm thấy: " . htmlspecialchars($nhanVien["MaNhanVien"]) . "</h3>";
    echo "<h3 class='h5'>Tên nhân viên tìm thấy: " . htmlspecialchars($nhanVien["TenNhanVien"]) . "</h3>";
    echo "</div>";
}
?>
</div>
</body>
</html>
