"""Giao diện dòng lệnh Phúc Long Shift Sales CLI."""

from ban_hang import make_menu, sell_item, get_shift_stats, get_best_sellers


def show_menu():
    """In menu chức năng."""
    print("===== PHÚC LONG - QUẦY BÁN =====")
    print("1. Xem thực đơn")
    print("2. Bán món")
    print("3. Thống kê ca")
    print("4. Món bán chạy nhất")
    print("5. Thoát")


def show_food_menu(menu):
    """In các món theo đúng thứ tự thực đơn."""
    for item_code, (item_name, price) in menu.items():
        print(f"{item_code} | {item_name} | {price:,}đ".replace(",", "."))


def main():
    menu = make_menu()
    sales = {}

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Đã thoát chương trình.")
            break

        if choice == "1":
            show_food_menu(menu)

        elif choice == "2":
            try:
                code = input("Mã món: ")
                quantity = input("Số ly: ")
            except EOFError:
                print("Dữ liệu nhập không đầy đủ.")
                continue

            message = sell_item(menu, sales, code, quantity)
            if message.startswith("Không có món") or message == "Số ly phải từ 1 đến 20":
                print(f"Lỗi: {message}")
            else:
                print(message)

        elif choice == "3":
            for line in get_shift_stats(menu, sales):
                print(line)

        elif choice == "4":
            best_sellers = get_best_sellers(menu, sales)
            if not best_sellers:
                print("Lỗi: Ca này chưa bán món nào")
            else:
                print("Món bán chạy nhất:")
                for item_code, item_name, cups_sold in best_sellers:
                    print(f"{item_code} | {item_name} | {cups_sold} ly")

        elif choice == "5":
            print("Đã kết thúc ca bán hàng.")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")


if __name__ == "__main__":
    main()
