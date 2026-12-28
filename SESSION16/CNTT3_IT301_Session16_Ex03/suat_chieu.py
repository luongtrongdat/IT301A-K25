"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    clean_time = text.strip()
    err_msg = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"

    if len(clean_time) != 5 or clean_time[2] != ":":
        raise ValueError(err_msg)

    hour_str, minute_str = clean_time[:2], clean_time[3:]
    if not (hour_str.isdigit() and minute_str.isdigit()):
        raise ValueError(err_msg)

    hour = int(hour_str)
    minute = int(minute_str)
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(err_msg)

    return clean_time


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = code.strip().upper()
    for show in shows:
        if show[0].upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    clean_code = code.strip().upper()
    # Kiểm tra mã trống hoặc đã tồn tại
    if not clean_code or any(s[0].upper() == clean_code for s in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")

    clean_film = film.strip()
    if not clean_film:
        raise ValueError("Tên phim không được để trống")

    clean_time = check_time(time_text)

    seats_str = str(seats_text).strip()
    if not seats_str.isdigit():
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    seats = int(seats_str)
    if not (0 <= seats <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([clean_code, clean_film, clean_time, seats])
    return clean_code


def comes_before(show_a, show_b, mode):
    """Trả về True nếu suất a đứng trước suất b theo tiêu chí mode."""
    if mode == "gio":
        if show_a[2] != show_b[2]:
            return show_a[2] < show_b[2]
        return show_a[0].upper() < show_b[0].upper()
    elif mode == "ghe":
        if show_a[3] != show_b[3]:
            return show_a[3] > show_b[3]
        return show_a[0].upper() < show_b[0].upper()
    else:
        raise ValueError("Chế độ xếp không hợp lệ")


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if not shows:
        return [], 0

    # Tạo bản chép nông của list để không sửa đổi thứ tự lịch gốc
    result = shows[:]
    n = len(result)
    passes = 0

    for i in range(n):
        swapped = False
        passes += 1
        # Đẩy phần tử sai thứ tự về cuối đoạn chưa xếp
        for j in range(0, n - 1 - i):
            if not comes_before(result[j], result[j + 1], mode):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        # Cờ dừng sớm: nếu không có cặp nào đổi chỗ nghĩa là list đã có thứ tự
        if not swapped:
            break

    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)

    qty_str = str(qty_text).strip()
    if not qty_str.isdigit():
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_str)
    if not (1 <= qty <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]