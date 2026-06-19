import logging

DRINK_MENU = {
    "P1": {
        "name": "Phin Sữa Đá",
        "price": 35000
    },
    "F1": {
        "name": "Freeze Trà Xanh",
        "price": 55000
    },
    "T1": {
        "name": "Trà Sen Vàng",
        "price": 45000
    }
}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class ItemNotFoundError(Exception):
    """
    Raised when drink code does not exist.
    """
    pass


class InvalidQuantityError(Exception):
    """
    Raised when quantity is less than or equal to zero.
    """
    pass


def format_currency(amount):
    """
    Format currency with commas.
    """
    return f"{amount:,}"


def view_menu():
    """
    Display drink menu.
    """
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(
            f"[{code}] - "
            f"{item['name']} - "
            f"{format_currency(item['price'])} VNĐ"
        )


def add_to_order(order, drink_code, quantity):
    """
    Add item into order list.

    Args:
        order (list): Current order list.
        drink_code (str): Drink code.
        quantity (int): Quantity.

    Raises:
        ItemNotFoundError:
            If drink code does not exist.

        InvalidQuantityError:
            If quantity <= 0.
    """
    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError(drink_code)

    if quantity <= 0:
        raise InvalidQuantityError(quantity)

    order.append(
        {
            "code": drink_code,
            "name": DRINK_MENU[drink_code]["name"],
            "price": DRINK_MENU[drink_code]["price"],
            "quantity": quantity
        }
    )

    logging.info(
        "Added %s of %s to order",
        quantity,
        drink_code
    )


def handle_add_to_order(order):
    """
    Handle add item operation.
    """
    print("\n--- THÊM MÓN VÀO GIỎ ---")

    try:
        drink_code = input(
            "Nhập mã đồ uống: "
        )

        quantity = int(
            input(
                "Nhập số lượng: "
            )
        )

        add_to_order(
            order,
            drink_code,
            quantity
        )

        drink_name = DRINK_MENU[
            drink_code.strip().upper()
        ]["name"]

        print(
            f"Đã thêm {quantity} x "
            f"{drink_name} vào giỏ hàng."
        )

    except ValueError:
        logging.error(
            "ValueError - Invalid quantity input"
        )

        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

    except ItemNotFoundError as error:
        logging.warning(
            "ItemNotFoundError - Code: %s",
            error
        )

        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

    except InvalidQuantityError as error:
        logging.warning(
            "InvalidQuantityError - Quantity: %s",
            error
        )

        print(
            "Số lượng phải lớn hơn 0!"
        )


def calculate_total(order):
    """
    Calculate total amount.

    Args:
        order (list): Current order.

    Returns:
        int: Total payment.
    """
    return sum(
        item["price"] * item["quantity"]
        for item in order
    )


def view_order(order):
    """
    Display current order.
    """
    if not order:
        print(
            "Giỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")

    print(
        "Mã SP | Tên đồ uống          "
        "| Đơn giá  | Số lượng | Thành tiền"
    )

    print("-" * 65)

    total = 0

    for item in order:
        item_total = (
            item["price"]
            * item["quantity"]
        )

        total += item_total

        print(
            f"{item['code']:<5} | "
            f"{item['name']:<20} | "
            f"{format_currency(item['price']):<8} | "
            f"{item['quantity']:<8} | "
            f"{format_currency(item_total)} VNĐ"
        )

    print("-" * 65)

    print(
        f"Tổng tiền cần thanh toán: "
        f"{format_currency(total)} VNĐ"
    )


def checkout(order):
    """
    Checkout current order.
    """
    if not order:
        print(
            "Giỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    total = calculate_total(order)

    print("\n--- THANH TOÁN ---")

    print(
        f"Tổng tiền cần thanh toán: "
        f"{format_currency(total)} VNĐ"
    )

    confirm = input(
        f"Xác nhận thanh toán "
        f"{format_currency(total)} VNĐ? "
        f"(y/n): "
    ).strip().lower()

    if confirm == "y":

        logging.info(
            "Checkout successful"
        )

        order.clear()

        print(
            "Thanh toán thành công."
        )

        print(
            "Giỏ hàng đã được làm trống."
        )

    elif confirm == "n":

        print(
            "Đã hủy thao tác thanh toán. "
            "Quay lại menu chính."
        )

    else:

        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )


def display_menu():
    """
    Display main menu.
    """
    print(
        "\n========== "
        "HIGHLANDS MINI POS "
        "=========="
    )

    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")

    print(
        "========================================"
    )


def main():
    """
    Main program loop.
    """
    current_order = []

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":

            view_menu()

        elif choice == "2":

            handle_add_to_order(
                current_order
            )

        elif choice == "3":

            view_order(
                current_order
            )

        elif choice == "4":

            checkout(
                current_order
            )

        elif choice == "5":

            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "Đã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )

            break

        else:

            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()