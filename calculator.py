def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Không thể chia cho 0")
    return a / b


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Vui lòng nhập một số hợp lệ.")


def main():
    operations = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
    }

    print("=== Chương Trình Máy Tính ===")

    while True:
        print("\nChọn phép tính:")
        print("  1. Cộng (+)")
        print("  2. Trừ (-)")
        print("  3. Nhân (*)")
        print("  4. Chia (/)")
        print("  0. Thoát")

        choice = input("Lựa chọn của bạn: ").strip()

        if choice == "0":
            print("Tạm biệt!")
            break

        if choice not in operations:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")
            continue

        symbol, func = operations[choice]
        a = get_number("Nhập số thứ nhất: ")
        b = get_number("Nhập số thứ hai: ")

        try:
            result = func(a, b)
            # Format: remove trailing zeros for whole numbers
            if result == int(result):
                print(f"Kết quả: {a:g} {symbol} {b:g} = {int(result)}")
            else:
                print(f"Kết quả: {a:g} {symbol} {b:g} = {result:g}")
        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
