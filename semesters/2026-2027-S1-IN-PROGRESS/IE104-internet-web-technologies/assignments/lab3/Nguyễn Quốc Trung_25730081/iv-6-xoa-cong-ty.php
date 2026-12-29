<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";

if (isset($_POST["Submit"])) {
    $maCongTy = $_POST["macongty"];

    if ($maCongTy === "") {
        $thongBao = "Vui lòng chọn công ty";
        $loaiThongBao = "danger";
    } else {
        try {
            $connect->begin_transaction();

            $stmt = $connect->prepare("DELETE FROM NHANVIEN WHERE MaPhong IN (SELECT MaPhong FROM PHONGBAN WHERE MaChiNhanh IN (SELECT MaChiNhanh FROM CHINHANH WHERE MaCongTy = ?))");
            $stmt->bind_param("s", $maCongTy);
            $stmt->execute();
            $soNhanVien = $stmt->affected_rows;

            $stmt = $connect->prepare("DELETE FROM PHONGBAN WHERE MaChiNhanh IN (SELECT MaChiNhanh FROM CHINHANH WHERE MaCongTy = ?)");
            $stmt->bind_param("s", $maCongTy);
            $stmt->execute();
            $soPhongBan = $stmt->affected_rows;

            $stmt = $connect->prepare("DELETE FROM CHINHANH WHERE MaCongTy = ?");
            $stmt->bind_param("s", $maCongTy);
            $stmt->execute();
            $soChiNhanh = $stmt->affected_rows;

            $stmt = $connect->prepare("DELETE FROM CONGTY WHERE MaCongTy = ?");
            $stmt->bind_param("s", $maCongTy);
            $stmt->execute();
            $soCongTy = $stmt->affected_rows;

            $connect->commit();

            if ($soCongTy > 0) {
                $thongBao = "Xóa thành công công ty cùng " . $soChiNhanh . " chi nhánh, " . $soPhongBan . " phòng ban, " . $soNhanVien . " nhân viên";
                $loaiThongBao = "success";
            } else {
                $thongBao = "Công ty không tồn tại";
                $loaiThongBao = "warning";
            }
        } catch (mysqli_sql_exception $loi) {
            $connect->rollback();
            $thongBao = "Xóa không thành công: " . $loi->getMessage();
            $loaiThongBao = "danger";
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
    <title>IV - Bài 6: Xóa công ty</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">IV - Bài 6: Xóa công ty</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<form method="post" id="form-xoa">
    <p>
        <label for="macongty">Tên công ty:</label>
        <select name="macongty" id="macongty" required>
            <option value="">-- Chọn công ty --</option>
            <?php
            while ($row = $danhSachCongTy->fetch_assoc()) {
                $ma = htmlspecialchars($row["MaCongTy"]);
                $ten = htmlspecialchars($row["TenCongTy"]);
                echo "<option value='" . $ma . "'>" . $ten . "</option>";
            }
            ?>
        </select>
    </p>
    <p><input type="submit" name="Submit" value="Xóa"></p>
</form>
</div>

<script src="lib/jquery-3.7.1.min.js"></script>
<script>
$(document).ready(function () {
    $("#form-xoa").on("submit", function (event) {
        var tenCongTy = $("#macongty option:selected").text();
        var dongY = confirm("Xóa công ty " + tenCongTy + " cùng toàn bộ chi nhánh, phòng ban và nhân viên?");

        if (dongY === false) {
            event.preventDefault();
        }
    });
});
</script>
</body>
</html>
