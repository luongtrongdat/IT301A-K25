"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    err_msg = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    if not isinstance(text, str):
        raise ValueError(err_msg)

    clean = text.strip().upper()
    if len(clean) < 2:
        raise ValueError(err_msg)

    letter = clean[-1]
    row_str = clean[:-1]
    if letter not in ("A", "B", "C", "D", "E", "F") or not row_str.isdigit():
        raise ValueError(err_msg)

    row = int(row_str)
    if not (1 <= row <= 40):
        raise ValueError(err_msg)

    return (row, letter)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    err_msg = "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    if not isinstance(name, str):
        raise ValueError(err_msg)

    target = name.strip().lower()
    for idx, grp in enumerate(GROUPS):
        if grp.lower() == target:
            return idx
    raise ValueError(err_msg)


def _canonical_group(name):
    """Chuẩn hóa tên nhóm đúng chữ theo GROUPS."""
    rank = group_rank(name)
    return GROUPS[rank]


def _normalize_ticket(ticket):
    """Kiểm tra mã vé VJ + 4 chữ số; trả mã viết hoa."""
    err_msg = "Mã vé phải có dạng VJ và 4 chữ số"
    if not isinstance(ticket, str):
        raise ValueError(err_msg)

    clean = ticket.strip().upper()
    if len(clean) != 6 or not clean.startswith("VJ") or not clean[2:].isdigit():
        raise ValueError(err_msg)
    return clean


def _boarding_key(passenger):
    """Khóa so sánh: (hạng nhóm tăng dần, -hàng ghế để hàng lớn đứng trước, chữ ghế A-F)."""
    _, group, seat = passenger
    row, letter = parse_seat(seat)
    return (group_rank(group), -row, letter)


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    clean_ticket = _normalize_ticket(ticket)
    clean_group = _canonical_group(group)
    row, letter = parse_seat(seat)
    clean_seat = f"{row}{letter}"

    for existing_ticket, _, existing_seat in passengers:
        if existing_ticket.strip().upper() == clean_ticket:
            raise ValueError(f"Hành khách đã check-in: {clean_ticket}")
        if existing_seat.strip().upper() == clean_seat:
            raise ValueError(f"Ghế {clean_seat} đã có người")

    passengers.append([clean_ticket, clean_group, clean_seat])
    return clean_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Tạo bản chép sâu từng phần tử để không ảnh hưởng danh sách gốc
    result = [item[:] for item in passengers]

    for i in range(1, len(result)):
        current = result[i]
        current_key = _boarding_key(current)
        j = i - 1

        # Dịch các khách đứng sau current (khóa lớn hơn) sang phải
        while j >= 0 and _boarding_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    err_msg = f"Số khách phải từ 1 đến {n}"

    if not isinstance(k_text, str):
        k_str = str(k_text).strip()
    else:
        k_str = k_text.strip()

    if not k_str.isdigit():
        raise ValueError(err_msg)

    k = int(k_str)
    if n == 0 or not (1 <= k <= n):
        raise ValueError(err_msg)

    ordered = boarding_order(passengers)
    invited = ordered[:k]
    invited_tickets = [p[0] for p in invited]

    # Xóa đúng các khách đã mời khỏi danh sách chờ gốc
    for ticket in invited_tickets:
        for idx, p in enumerate(passengers):
            if p[0] == ticket:
                passengers.pop(idx)
                break

    return invited_tickets