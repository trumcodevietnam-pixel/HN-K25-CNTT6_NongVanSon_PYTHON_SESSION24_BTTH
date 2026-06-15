from tabulate import tabulate

class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True
    
    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available\

def display_menu(menu):
    headers = ["Mã món", "Tên món", "Giá bán", "Trạng thái"]
    menu_display = []
    for item in menu:
        status = "Đang bán" if item.is_available else "Ngừng bán"
        menu_display.append([
            item.code, item.name, item.price, status
        ])
    print(tabulate(menu_display, headers=headers, tablefmt="github"))

def add_drink(menu):
    code = input("Nhập mã món: ").strip().upper()
    for item in menu:
        if item.code == code:
            print("Mã món đã tồn tại trong hệ thống!")
            return
    name = input("Nhập tên món: ").strip()
    if not name:
        print("Tên món không được để trống!")
        return
    try:
        price = int(input("Nhập giá bán: ").strip())
        if price <= 0:
            print("Giá bán không hợp lệ!")
            return
    except ValueError:
        print("Giá nhập vào phải là số nguyên")
        return
    menu.append(Drink(code, name, price))
    print(f'Thành công: Đã thêm món {name} vào thực đơn!')

def update_drink(menu):
    code = input("Nhập mã món cần cập nhật: ").strip().upper()
    found_drink = None
    for item in menu:
        if item.code == code:
            found_drink = item
            break
    if found_drink:
        found_drink.toggle_available()
        status = "Đang bán" if found_drink.is_available else "Ngừng bán"
        print(f"Đã cập nhật trạng thái món {code}.")
        print(f"Trạng thái hiện tại: {status}")
    else:
        print("Không tìm thấy món có mã này!")

def main():
    menu = [
        Drink("CF01", "Cà phê sữa", 35000),
        Drink("TS01", "Trà sữa matcha", 45000),
        Drink("TD01", "Trà đào cam sả", 40000)
    ]
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                display_menu(menu)
            case "2":
                add_drink(menu)
            case "3":
                update_drink(menu)
            case "4":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                break
            case _:
                print("Lựa chọn không hợp lệ")
main()