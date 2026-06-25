def calculator(a, b, operation):
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        if b == 0:
            raise ValueError("Không thể chia cho 0.")
        return a / b
    raise ValueError("Phép toán không hợp lệ. Hãy chọn +, -, * hoặc /.")


def main():
    print("=== Chương trình máy tính đơn giản ===")
    a = float(input("Nhập số thứ nhất: "))
    operation = input("Nhập phép toán (+, -, *, /): ").strip()
    b = float(input("Nhập số thứ hai: "))

    try:
        result = calculator(a, b, operation)
        print(f"Kết quả: {result}")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
