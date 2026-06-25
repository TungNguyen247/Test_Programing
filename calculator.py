def cong(a, b):
    """Phép cộng: a + b"""
    return a + b


def tru(a, b):
    """Phép trừ: a - b"""
    return a - b


def nhan(a, b):
    """Phép nhân: a * b"""
    return a * b


def chia(a, b):
    """Phép chia: a / b"""
    if b == 0:
        raise ValueError("Lỗi: Không thể chia cho 0!")
    return a / b


def main():
    print("=" * 40)
    print("      CHƯƠNG TRÌNH MÁY TÍNH")
    print("=" * 40)
    print("Các phép tính hỗ trợ:")
    print("  1. Cộng  (+)")
    print("  2. Trừ   (-)")
    print("  3. Nhân  (*)")
    print("  4. Chia  (/)")
    print("  0. Thoát")
    print("=" * 40)

    while True:
        print("\nChọn phép tính (0 để thoát):", end=" ")
        lua_chon = input().strip()

        if lua_chon == "0":
            print("Tạm biệt!")
            break

        if lua_chon not in ("1", "2", "3", "4"):
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
            continue

        try:
            so_a = float(input("Nhập số thứ nhất: "))
            so_b = float(input("Nhập số thứ hai: "))
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ.")
            continue

        try:
            if lua_chon == "1":
                ket_qua = cong(so_a, so_b)
                phep_tinh = f"{so_a} + {so_b}"
            elif lua_chon == "2":
                ket_qua = tru(so_a, so_b)
                phep_tinh = f"{so_a} - {so_b}"
            elif lua_chon == "3":
                ket_qua = nhan(so_a, so_b)
                phep_tinh = f"{so_a} * {so_b}"
            elif lua_chon == "4":
                ket_qua = chia(so_a, so_b)
                phep_tinh = f"{so_a} / {so_b}"

            print(f"Kết quả: {phep_tinh} = {ket_qua}")
        except ValueError as e:
            print(e)


if __name__ == "__main__":
    main()
