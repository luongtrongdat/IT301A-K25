"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re

_ITEM_PATTERN = re.compile(r"^([A-Za-z0-9]{2,8})\s+x([1-9]|10)$")


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def _normalize_phone(phone_text):
    """Chuẩn hóa số điện thoại (bỏ khoảng trắng) và kiểm tra 10 chữ số bắt đầu bằng 0."""
    digits = "".join(str(phone_text).split())
    if not (len(digits) == 10 and digits.isdigit() and digits.startswith("0")):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return digits


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError(f"Dòng thuốc sai dạng: {text}")

    parts = [part.strip() for part in text.split(",")]
    result = []
    seen = set()

    for part in parts:
        match = _ITEM_PATTERN.fullmatch(part)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        code = match.group(1).upper()
        qty = int(match.group(2))

        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        result.append((code, qty))

    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = _normalize_phone(phone_text)
    items = parse_items(items_text)

    order_id = f"DT{book['next']:04d}"
    book["next"] += 1

    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _normalize_phone(phone_text)
    order_ids = book["by_phone"].get(phone)
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}

    for order_id in order_ids:
        order = book["orders"].get(order_id)
        if not order:
            continue
        for code, qty in order["items"]:
            totals[code] = totals.get(code, 0) + qty

    best_code = ""
    best_qty = -1
    for code, qty in totals.items():
        if qty > best_qty:
            best_code = code
            best_qty = qty

    return (best_code, best_qty)


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = str(order_text).strip().upper()
    order = book["orders"].pop(order_id, None)
    if order is None:
        raise ValueError(f"Không có đơn {order_id}")

    phone = order["phone"]
    phone_orders = book["by_phone"].get(phone, [])
    if order_id in phone_orders:
        phone_orders.remove(order_id)
    if not phone_orders:
        book["by_phone"].pop(phone, None)

    return phone