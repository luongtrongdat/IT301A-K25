"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")

def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    raw = input(prompt).strip()
    if not raw.isdigit():
        raise ValueError(message)
    value = int(raw)
    if value < low or value > high:
        raise ValueError(message)
    return value

def _read_target():
    """Đọc số tiền mục tiêu là số nguyên dương."""
    raw = input("Số tiền mục tiêu (đồng): ").strip()
    if not raw.isdigit() or int(raw) <= 0:
        raise ValueError("Số tiền mục tiêu phải là số nguyên dương")
    return int(raw)

def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    saved_account = None
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            try:
                principal = parse_money(input("Tiền gửi (đồng): "))
                rate_bp = parse_rate(input("Lãi suất (%/năm): "))
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            saved_account = (principal, rate_bp)
            rate_percent = rate_bp / 100
            print(f"Đã lưu: gửi {money(principal)}, lãi {rate_percent:.2f}%/năm.")
            continue

        if saved_account is None:
            print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            continue

        principal, rate_bp = saved_account

        if choice == "2":
            try:
                months = read_count(
                    "Số tháng: ",1,600,
                    "Số tháng phải là số nguyên từ 1 đến 600",
                )
                result_balance = balance_after(principal, rate_bp, months)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            print(f"Sau {months} tháng: {money(result_balance)}")
        elif choice == "3":
            try:
                target = _read_target()
                needed_months = months_to_reach(principal, rate_bp, target)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            print(f"Cần {needed_months} tháng để đạt {money(target)}.")
        elif choice == "4":
            try:
                years = read_count(
                    "Số năm: ",1,50,
                    "Số năm phải là số nguyên từ 1 đến 50",
                )
                balances = yearly_table(principal, rate_bp, years)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue
            for year_index, year_balance in enumerate(balances, start=1):
                print(f"Năm {year_index}: {money(year_balance)}")

if __name__ == "__main__":
    main()