"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def format_show(show):
    """Định dạng một dòng hiển thị suất chiếu."""
    seats_text = "Hết vé" if show[3] == 0 else f"{show[3]} ghế trống"
    return f"{show[0]} | {show[2]} | {show[1]} | {seats_text}"


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            sub_choice = input("Xếp theo (1-2): ").strip()
            if sub_choice == "1":
                rows, passes = sort_shows(shows, "gio")
                for row in rows:
                    print(format_show(row))
                print(f"(xếp xong sau {passes} lượt)")
            elif sub_choice == "2":
                rows, passes = sort_shows(shows, "ghe")
                for row in rows:
                    print(format_show(row))
                print(f"(xếp xong sau {passes} lượt)")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")

        elif choice == "2":
            code = input("Mã suất: ")
            film = input("Tên phim: ")
            time_text = input("Giờ chiếu (HH:MM): ")
            seats_text = input("Số ghế trống: ")
            try:
                new_code = add_show(shows, code, film, time_text, seats_text)
                print(f"Đã thêm suất {new_code}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            code = input("Mã suất: ")
            qty_text = input("Số vé: ")
            try:
                remain = book(shows, code, qty_text)
                print(f"Đặt vé thành công. Còn {remain} ghế")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()