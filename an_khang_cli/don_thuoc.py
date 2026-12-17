"""Nghiep vu quan ly don thuoc An Khang.

Cau truc du lieu:
- orders_by_id: ma don -> thong tin don (phone, medicines).
- order_ids_by_phone: so dien thoai -> danh sach ma don theo thu tu tao.
"""

import re


def make_book():
    """Tao so mau gom 3 don cua 2 khach.

    Tra ve (orders_by_id, order_ids_by_phone). Thu tu dict/list duoc giu
    de bao toan thu tu tao don va thu tu xuat hien cua thuoc.
    """
    orders_by_id = {
        "DT0001": {
            "phone": "0912345678",
            "medicines": [("PARA", 2), ("VITC", 1)],
        },
        "DT0002": {
            "phone": "0987654321",
            "medicines": [("AMOX", 1), ("PARA", 1)],
        },
        "DT0003": {
            "phone": "0912345678",
            "medicines": [("VITC", 3)],
        },
    }
    order_ids_by_phone = {
        "0912345678": ["DT0001", "DT0003"],
        "0987654321": ["DT0002"],
    }
    return orders_by_id, order_ids_by_phone


def normalize_phone(phone):
    """Bo moi khoang trang va kiem tra so dien thoai."""
    normalized = "".join(str(phone).split())
    if not re.fullmatch(r"0\d{9}", normalized):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return normalized


def parse_medicines(raw_medicines):
    """Phan tich chuoi 'PARA x2, VITC x1' thanh list (ma, so_luong).

    Ma duoc chuan hoa thanh chu hoa. Set phat hien ma trung khong phan biet
    chu hoa/chu thuong. Moi dong sai se bao dung phan chuoi sai.
    """
    parsed = []
    seen = set()
    for part in str(raw_medicines).split(","):
        item = part.strip()
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s+[xX]\s*(\d+)", item)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {item}")
        code = match.group(1).upper()
        quantity = int(match.group(2))
        if not 1 <= quantity <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {item}")
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")
        seen.add(code)
        parsed.append((code, quantity))
    if not parsed:
        raise ValueError("Dòng thuốc sai dạng: ")
    return parsed


def next_order_id(orders_by_id):
    """Sinh ma tiep theo dua tren so don lon nhat hien co."""
    highest = 0
    for order_id in orders_by_id:
        match = re.fullmatch(r"DT(\d+)", order_id)
        if match:
            highest = max(highest, int(match.group(1)))
    return f"DT{highest + 1:04d}"


def create_order(orders_by_id, order_ids_by_phone, phone, raw_medicines):
    """Tao don hop le; don loi khong thay doi so va khong lay ma don."""
    normalized_phone = normalize_phone(phone)
    medicines = parse_medicines(raw_medicines)

    # Chi cap ma sau khi toan bo dau vao da duoc kiem tra thanh cong.
    order_id = next_order_id(orders_by_id)
    orders_by_id[order_id] = {
        "phone": normalized_phone,
        "medicines": medicines,
    }
    order_ids_by_phone.setdefault(normalized_phone, []).append(order_id)
    return order_id


def list_customer_orders(order_ids_by_phone, phone):
    """Tra ve ban sao danh sach ma don cua khach theo thu tu tao."""
    normalized_phone = normalize_phone(phone)
    order_ids = order_ids_by_phone.get(normalized_phone, [])
    if not order_ids:
        raise ValueError(f"Khách {normalized_phone} chưa có đơn")
    return list(order_ids)


def most_purchased_medicine(orders_by_id, order_ids_by_phone, phone):
    """Tra (ma_thuoc, tong_so_luong); hoa neu bang nhau uu tien xuat hien truoc."""
    normalized_phone = normalize_phone(phone)
    order_ids = order_ids_by_phone.get(normalized_phone, [])
    if not order_ids:
        raise ValueError(f"Khách {normalized_phone} chưa có đơn")

    totals = {}
    for order_id in order_ids:
        for code, quantity in orders_by_id[order_id]["medicines"]:
            # Dict giu thu tu chen; max on values giu phan tu dau khi bang nhau.
            totals[code] = totals.get(code, 0) + quantity
    best_code = max(totals, key=totals.get)
    return best_code, totals[best_code]


def cancel_order(orders_by_id, order_ids_by_phone, order_id):
    """Huy don; dong bo ca hai dict. Tra ve so dien thoai cua don bi huy."""
    normalized_id = str(order_id).strip().upper()
    if normalized_id not in orders_by_id:
        raise ValueError(f"Không có đơn {normalized_id}")

    phone = orders_by_id[normalized_id]["phone"]
    del orders_by_id[normalized_id]
    customer_orders = order_ids_by_phone[phone]
    customer_orders.remove(normalized_id)
    if not customer_orders:
        del order_ids_by_phone[phone]
    return phone
