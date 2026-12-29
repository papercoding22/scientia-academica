<?php
include "connect.php";

$result = $connect->query("SELECT MaNhanVien, TenNhanVien FROM NHANVIEN ORDER BY MaNhanVien");
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>III - Bài 4: Danh sách nhân viên</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">III - Bài 4: Danh sách nhân viên</h1>
<p><a href="index.php">Về trang chủ</a></p>

<div id="thong-bao"></div>

<table class="bang-du-lieu">
    <thead>
        <tr><th>Mã nhân viên</th><th>Tên nhân viên</th><th>Chức năng</th></tr>
    </thead>
    <tbody id="danh-sach">
    <?php
    if ($result->num_rows > 0) {
        while ($row = $result->fetch_assoc()) {
            $ma = htmlspecialchars($row["MaNhanVien"]);
            $ten = htmlspecialchars($row["TenNhanVien"]);
            $lienKetXem = "iv-1-cap-nhat-nhan-vien.php?manhanvien=" . urlencode($row["MaNhanVien"]);
            echo "<tr>";
            echo "<td>" . $ma . "</td>";
            echo "<td>" . $ten . "</td>";
            echo "<td>";
            echo "<a href='" . $lienKetXem . "'>View</a> ";
            echo "<a href='#' class='Xoa' data-ma='" . $ma . "'>Xóa</a>";
            echo "</td>";
            echo "</tr>";
        }
    } else {
        echo "<tr><td colspan='3'>Không có dòng nào</td></tr>";
    }
    ?>
    </tbody>
</table>
</div>

<script src="lib/jquery-3.7.1.min.js"></script>
<script>
$(document).ready(function () {
    function hienThongBao(noiDung, loai) {
        var khung = $("<div></div>");
        khung.addClass("alert");
        khung.addClass("alert-" + loai);
        khung.text(noiDung);
        $("#thong-bao").empty();
        $("#thong-bao").append(khung);
    }

    $(".Xoa").on("click", function (event) {
        event.preventDefault();

        var maNhanVien = $(this).attr("data-ma");
        var dong = $(this).closest("tr");
        var dongY = confirm("Bạn có chắc muốn xóa nhân viên " + maNhanVien + "?");

        if (dongY === false) {
            return;
        }

        $.ajax({
            url: "xoanhanvien.php",
            method: "POST",
            data: { manhanvien: maNhanVien },
            dataType: "json",
            success: function (ketQua) {
                if (ketQua.thanhCong === true) {
                    dong.remove();
                    hienThongBao(ketQua.thongBao, "success");
                    if ($("#danh-sach tr").length === 0) {
                        $("#danh-sach").html("<tr><td colspan='3'>Không có dòng nào</td></tr>");
                    }
                } else {
                    hienThongBao(ketQua.thongBao, "danger");
                }
            },
            error: function () {
                hienThongBao("Không thể xóa nhân viên", "danger");
            }
        });
    });
});
</script>
</body>
</html>
