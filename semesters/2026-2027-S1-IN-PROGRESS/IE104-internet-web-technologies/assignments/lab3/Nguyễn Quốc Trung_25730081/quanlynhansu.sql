-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Máy chủ: localhost
-- Thời gian đã tạo: Th12 29, 2026 lúc 02:02 PM
-- Phiên bản máy phục vụ: 10.4.28-MariaDB
-- Phiên bản PHP: 8.1.17
SET
	SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";

START TRANSACTION;

SET
	time_zone = "+00:00";

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;

/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;

/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;

/*!40101 SET NAMES utf8mb4 */;

--
-- Cơ sở dữ liệu: `quanlynhansu`
--
-- --------------------------------------------------------
--
-- Cấu trúc bảng cho bảng `CHINHANH`
--
CREATE TABLE
	`CHINHANH` (
		`MaChiNhanh` varchar(40) NOT NULL,
		`TenChiNhanh` varchar(40) DEFAULT NULL,
		`DiaChi` varchar(40) DEFAULT NULL,
		`MaCongTy` varchar(40) NOT NULL
	) ENGINE = InnoDB DEFAULT CHARSET = utf8 COLLATE = utf8_unicode_ci;

--
-- Đang đổ dữ liệu cho bảng `CHINHANH`
--
INSERT INTO
	`CHINHANH` (`MaChiNhanh`, `TenChiNhanh`, `DiaChi`, `MaCongTy`)
VALUES
	(
		'CN01',
		'Thành Phố Hồ Chí Minh',
		'336 An Dương Vương',
		'CT01'
	),
	('CN02', 'Hà Nội', '336 An Dương Vương', 'CT01'),
	('CN03', 'Đà Nẵng', '36 Hùng Vương', 'CT01'),
	('CN05', 'Điện máy SG', 'Thủ Đức', 'CT01'),
	('CT10', 'Chi nhánh SG ', 'Quận 3', 'CT03');

-- --------------------------------------------------------
--
-- Cấu trúc bảng cho bảng `CONGTY`
--
CREATE TABLE
	`CONGTY` (
		`MaCongTy` varchar(40) NOT NULL,
		`TenCongTy` varchar(40) DEFAULT NULL,
		`DiaChi` varchar(40) DEFAULT NULL
	) ENGINE = InnoDB DEFAULT CHARSET = utf8 COLLATE = utf8_unicode_ci;

--
-- Đang đổ dữ liệu cho bảng `CONGTY`
--
INSERT INTO
	`CONGTY` (`MaCongTy`, `TenCongTy`, `DiaChi`)
VALUES
	('CT01', 'CNTT1', '123 Lê Lợi, Quận 1, TP.HCM'),
	('CT02', 'Điện máy Sài Gòn', 'Đỗ Xuân Hợp, Quận 9'),
	('CT03', 'Chứng khoáng', '36 Hùng Vương'),
	(
		'CT20',
		'Điện Máy Phan Thiết',
		'123 Lê Lợi, Quận 1, PT'
	);

-- --------------------------------------------------------
--
-- Cấu trúc bảng cho bảng `NHANVIEN`
--
CREATE TABLE
	`NHANVIEN` (
		`MaNhanVien` varchar(40) NOT NULL,
		`TenNhanVien` varchar(40) DEFAULT NULL,
		`LuongThang` float DEFAULT NULL,
		`GioiTinh` tinyint (4) DEFAULT NULL,
		`MaPhong` varchar(40) DEFAULT NULL
	) ENGINE = InnoDB DEFAULT CHARSET = utf8 COLLATE = utf8_unicode_ci;

--
-- Đang đổ dữ liệu cho bảng `NHANVIEN`
--
INSERT INTO
	`NHANVIEN` (
		`MaNhanVien`,
		`TenNhanVien`,
		`LuongThang`,
		`GioiTinh`,
		`MaPhong`
	)
VALUES
	(
		'NV01',
		'Nguyễn Xuân Tùng 22',
		10000000,
		1,
		'MP01'
	),
	('NV02', 'Nguyễn Xuân Tú', 12000000, 1, 'MP01'),
	('NV03', 'Nguyễn Xuân Tâm 1', 2000, 0, 'MP01');

-- --------------------------------------------------------
--
-- Cấu trúc bảng cho bảng `PHONGBAN`
--
CREATE TABLE
	`PHONGBAN` (
		`MaPhong` varchar(40) NOT NULL,
		`TenPhong` varchar(40) DEFAULT NULL,
		`MaChiNhanh` varchar(40) DEFAULT NULL
	) ENGINE = InnoDB DEFAULT CHARSET = utf8 COLLATE = utf8_unicode_ci;

--
-- Đang đổ dữ liệu cho bảng `PHONGBAN`
--
INSERT INTO
	`PHONGBAN` (`MaPhong`, `TenPhong`, `MaChiNhanh`)
VALUES
	('MP01', 'Kỹ thuật ', 'CN01');

--
-- Chỉ mục cho các bảng đã đổ
--
--
-- Chỉ mục cho bảng `CHINHANH`
--
ALTER TABLE `CHINHANH` ADD PRIMARY KEY (`MaChiNhanh`),
ADD KEY `tt` (`MaCongTy`);

--
-- Chỉ mục cho bảng `CONGTY`
--
ALTER TABLE `CONGTY` ADD PRIMARY KEY (`MaCongTy`);

--
-- Chỉ mục cho bảng `NHANVIEN`
--
ALTER TABLE `NHANVIEN` ADD PRIMARY KEY (`MaNhanVien`),
ADD KEY `nn` (`MaPhong`);

--
-- Chỉ mục cho bảng `PHONGBAN`
--
ALTER TABLE `PHONGBAN` ADD PRIMARY KEY (`MaPhong`),
ADD KEY `pb_cn` (`MaChiNhanh`);

--
-- Các ràng buộc cho các bảng đã đổ
--
--
-- Các ràng buộc cho bảng `CHINHANH`
--
ALTER TABLE `CHINHANH` ADD CONSTRAINT `tt` FOREIGN KEY (`MaCongTy`) REFERENCES `CONGTY` (`MaCongTy`);

--
-- Các ràng buộc cho bảng `NHANVIEN`
--
ALTER TABLE `NHANVIEN` ADD CONSTRAINT `nn` FOREIGN KEY (`MaPhong`) REFERENCES `PHONGBAN` (`MaPhong`);

--
-- Các ràng buộc cho bảng `PHONGBAN`
--
ALTER TABLE `PHONGBAN` ADD CONSTRAINT `pb_cn` FOREIGN KEY (`MaChiNhanh`) REFERENCES `CHINHANH` (`MaChiNhanh`);

COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;

/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;

/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;