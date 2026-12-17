"""Giao dien CLI cho he thong An Khang Prescription."""

from don_thuoc import (
    make_book,
    create_order,
    list_customer_orders,
    most_purchased_medicine,
    cancel_order,
)


def show_menu():
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    orders_by_id, order_ids_by_phone = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            phone = input("Số điện thoại: ")
            raw_medicines = input("Thuốc: ")
            try:
                order_id = create_order(
                    orders_by_id, order_ids_by_phone, phone, raw_medicines
                )
                print(f"Đã tạo đơn: {order_id}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            phone = input("Số điện thoại: ")
            try:
                # Kiem tra khach mot lan truoc khi hien menu phu.
                list_customer_orders(order_ids_by_phone, phone)
                sub_choice = input(
                    "1. Danh sách đơn  2. Thuốc mua nhiều nhất\nChọn: "
                ).strip()
                if sub_choice == "1":
                    order_ids = list_customer_orders(order_ids_by_phone, phone)
                    print(f"Các đơn: {', '.join(order_ids)}")
                elif sub_choice == "2":
                    code, quantity = most_purchased_medicine(
                        orders_by_id, order_ids_by_phone, phone
                    )
                    print(f"Mua nhiều nhất: {code} ({quantity})")
                else:
                    print("Lựa chọn không hợp lệ")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            order_id = input("Mã đơn: ")
            try:
                cancel_order(orders_by_id, order_ids_by_phone, order_id)
                print(f"Đã hủy đơn: {order_id.strip().upper()}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ")
        print()


if __name__ == "__main__":
    main()
