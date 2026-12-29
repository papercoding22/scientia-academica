<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";
$maNhanVien = "";

if (isset($_GET["manhanvien"])) {
    $maNhanVien = $_GET["manhanvien"];
}

if (isset($_POST["Submit"])) {
    $maNhanVien = $_POST["ma"];
    $tenNhanVien = trim($_POST["ten"]);
    $luongThang = trim($_POST["luong"]);
    $maPhong = $_POST["maphong"];

    if (isset($_POST["gioitinh"])) {
        $gioiTinh = 1;
    } else {
        $gioiTinh = 0;
    }

    if ($tenNhanVien === "" || $maPhong === "") {
        $thongBao = "Vui lòng nhập tên và chọn phòng ban";
        $loaiThongBao = "danger";
    } elseif (mb_strlen($tenNhanVien) > 40) {
        $thongBao = "Tên chỉ được nhập tối đa 40 ký tự";
        $loaiThongBao = "danger";
    } elseif (is_numeric($luongThang) === false || $luongThang < 0) {
        $thongBao = "Lương phải là số không âm";
        $loaiThongBao = "danger";
    } else {
        try {
            $sql = "UPDATE NHANVIEN SET TenNhanVien = ?, LuongThang = ?, GioiTinh = ?, MaPhong = ? WHERE MaNhanVien = ?";
            $stmt = $connect->prepare($sql);
            $stmt->bind_param("sdiss", $tenNhanVien, $luongThang, $gioiTinh, $maPhong, $maNhanVien);
            $stmt->execute();
            $thongBao = "Cập nhật thành công";
            $loaiThongBao = "success";
        } catch (mysqli_sql_exception $loi) {
            $thongBao = "Cập nhật không thành công: " . $loi->getMessage();
            $loaiThongBao = "danger";
        }
    }
}

$stmt = $connect->prepare("SELECT MaNhanVien, TenNhanVien, ROUND(LuongThang, 2) AS LuongThang, GioiTinh, MaPhong FROM NHANVIEN WHERE MaNhanVien = ?");
$stmt->bind_param("s", $maNhanVien);
$stmt->execute();
$result = $stmt->get_result();
$nhanVien = $result->fetch_assoc();

if ($nhanVien === null) {
    $thongBao = "Không tìm thấy nhân viên";
    $loaiThongBao = "warning";
}

$danhSachPhongBan = $connect->query("SELECT MaPhong FROM PHONGBAN ORDER BY MaPhong");
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IV - Bài 1: Cập nhật nhân viên</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">IV - Bài 1: Cập nhật nhân viên</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<p><a href="iii-4-danh-sach-nhan-vien.php">Về danh sách nhân viên</a></p>

<?php
if ($nhanVien !== null) {
?>
<form method="post">
    <table class="bang-form">
        <tr>
            <td>Mã nhân viên</td>
            <td><input type="text" name="ma" value="<?php echo htmlspecialchars($nhanVien["MaNhanVien"]); ?>" readonly></td>
        </tr>
        <tr>
            <td>Tên nhân viên</td>
            <td><input type="text" name="ten" maxlength="40" value="<?php echo htmlspecialchars((string) $nhanVien["TenNhanVien"]); ?>" required></td>
        </tr>
        <tr>
            <td>Lương tháng</td>
            <td><input type="number" name="luong" min="0" step="any" value="<?php echo $nhanVien["LuongThang"]; ?>" required></td>
        </tr>
        <tr>
            <td>Giới tính (chọn là nam)</td>
            <td>
                <?php
                if ($nhanVien["GioiTinh"] === 1) {
                    echo "<input type='checkbox' name='gioitinh' value='1' checked>";
                } else {
                    echo "<input type='checkbox' name='gioitinh' value='1'>";
                }
                ?>
            </td>
        </tr>
        <tr>
            <td>Mã phòng ban</td>
            <td>
                <select name="maphong" required>
                    <option value="">-- Chọn phòng ban --</option>
                <?php
                while ($row = $danhSachPhongBan->fetch_assoc()) {
                    $ma = htmlspecialchars($row["MaPhong"]);
                    if ($row["MaPhong"] === $nhanVien["MaPhong"]) {
                        echo "<option value='" . $ma . "' selected>" . $ma . "</option>";
                    } else {
                        echo "<option value='" . $ma . "'>" . $ma . "</option>";
                    }
                }
                ?>
                </select>
            </td>
        </tr>
        <tr>
            <td colspan="2" class="text-center"><input type="submit" name="Submit" value="Cập nhật"></td>
        </tr>
    </table>
</form>
<?php
}
?>
</div>
</body>
</html>
