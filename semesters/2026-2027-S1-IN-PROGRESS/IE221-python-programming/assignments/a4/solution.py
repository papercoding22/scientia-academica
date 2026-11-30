# IE221.G11.CN1.CNTT — BT04: mô phỏng vé số Vietlot 6/45
# Họ tên và MSSV được điền trong bản nộp riêng.

import random


GIA_VE = 10_000
TIEN_THUONG = {3: 30_000, 4: 300_000, 5: 10_000_000, 6: 10_000_000_000}


def nhap_so_ve():
    while True:
        try:
            so_ve = int(input("Số vé muốn mua: "))
            if so_ve < 1:
                raise ValueError("Số vé phải từ 1 trở lên.")
            return so_ve
        except ValueError as loi:
            print(f"Số vé không hợp lệ: {loi} Vui lòng nhập lại.")


def kiem_tra_ve(chuoi):
    """Chuyển chuỗi thành 6 số nguyên hợp lệ, hoặc báo lỗi."""
    try:
        cac_so = [int(so) for so in chuoi.split()]
    except ValueError:
        raise ValueError("Mỗi số phải là số nguyên.") from None

    if len(cac_so) != 6:
        raise ValueError("Một vé phải có đúng 6 số.")
    if any(so < 1 or so > 45 for so in cac_so):
        raise ValueError("Mỗi số phải nằm trong khoảng 1–45.")
    if len(set(cac_so)) != 6:
        raise ValueError("Các số trong một vé không được trùng nhau.")
    return sorted(cac_so)


def nhap_ve(thu_tu):
    while True:
        chuoi = input(f"Vé {thu_tu} — nhập 6 số cách nhau bằng dấu cách: ")
        try:
            return kiem_tra_ve(chuoi)
        except ValueError as loi:
            print(f"Vé không hợp lệ: {loi} Vui lòng nhập lại.")


def do_ve(ve, day_trung):
    """Trả về số trùng và tiền thưởng của một vé."""
    so_trung = len(set(ve) & set(day_trung))
    return so_trung, TIEN_THUONG.get(so_trung, 0)


def dinh_dang_day(cac_so):
    return "-".join(str(so) for so in cac_so)


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".") + " đồng"


def main():
    print("MÔ PHỎNG VÉ SỐ VIETLOT 6/45")
    so_ve = nhap_so_ve()
    cac_ve = [nhap_ve(thu_tu) for thu_tu in range(1, so_ve + 1)]
    day_trung = sorted(random.sample(range(1, 46), 6))

    print("\nDãy số trúng thưởng:", dinh_dang_day(day_trung))
    tong_thuong = 0
    for thu_tu, ve in enumerate(cac_ve, start=1):
        so_trung, tien_thuong = do_ve(ve, day_trung)
        tong_thuong += tien_thuong
        print(
            f"Vé {thu_tu}: {dinh_dang_day(ve)} | "
            f"Trùng {so_trung} số | Thưởng {dinh_dang_tien(tien_thuong)}"
        )

    print("Tổng tiền mua vé:", dinh_dang_tien(so_ve * GIA_VE))
    print("Tổng tiền thưởng:", dinh_dang_tien(tong_thuong))


if __name__ == "__main__":
    main()
