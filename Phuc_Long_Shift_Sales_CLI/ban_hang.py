"""Các hàm nghiệp vụ cho chương trình Phúc Long Shift Sales CLI."""


def make_menu():
    """Trả về thực đơn: mã món -> (tên món, đơn giá)."""
    return {
        "TS01": ("Trà sữa Phúc Long", 55000),
        "TD02": ("Trà đào", 50000),
        "CF03": ("Cà phê sữa", 45000),
        "TV04": ("Trà vải", 50000),
        "MT05": ("Matcha đá xay", 65000),
    }


def normalize_code(code):
    """Chuẩn hóa mã món, không phân biệt chữ hoa/chữ thường."""
    return str(code).strip().upper()


def parse_quantity(quantity):
    """Chuyển số ly thành số nguyên; trả về None nếu dữ liệu không hợp lệ."""
    if isinstance(quantity, bool):
        return None

    # Chỉ chấp nhận chuỗi biểu diễn số nguyên, không chấp nhận 1.0 hoặc chữ.
    raw_quantity = str(quantity).strip()
    if not raw_quantity:
        return None

    try:
        # int() từ chối số thập phân dạng '1.5'.
        return int(raw_quantity)
    except (TypeError, ValueError):
        return None


def sell_item(menu, sales, code, quantity):
    """Ghi nhận một lần bán và trả về thông báo; không nhập/xuất dữ liệu."""
    item_code = normalize_code(code)

    if item_code not in menu:
        return f"Không có món {item_code}"

    number_of_cups = parse_quantity(quantity)
    if number_of_cups is None or not 1 <= number_of_cups <= 20:
        return "Số ly phải từ 1 đến 20"

    # Cập nhật trực tiếp theo khóa, không duyệt menu hoặc lịch sử bán.
    sales[item_code] = sales.get(item_code, 0) + number_of_cups
    item_name = menu[item_code][0]
    return f"Đã bán {item_name}. Trong ca: {sales[item_code]} ly"


def get_shift_stats(menu, sales):
    """Trả về danh sách dòng thống kê theo thứ tự thực đơn và tổng doanh thu."""
    result = []
    total_revenue = 0

    for item_code, (item_name, price) in menu.items():
        cups_sold = sales.get(item_code, 0)
        if cups_sold > 0:
            revenue = cups_sold * price
            total_revenue += revenue
            result.append(
                f"{item_code} | {item_name} | {cups_sold} ly | {revenue:,}đ"
                .replace(",", ".")
            )

    result.append(f"Tổng doanh thu: {total_revenue:,}đ".replace(",", "."))
    return result


def get_best_sellers(menu, sales):
    """Trả về mã và tên tất cả món đạt số ly cao nhất theo thứ tự thực đơn."""
    if not sales:
        return []

    highest_count = max(sales.values())
    if highest_count <= 0:
        return []

    return [
        (item_code, menu[item_code][0], highest_count)
        for item_code in menu
        if sales.get(item_code, 0) == highest_count
    ]
