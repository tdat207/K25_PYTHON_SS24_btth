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
        self.is_available = not self.is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

while True:
    print("=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")

    
    choice = input("Chọn chức năng (1-4): ").strip()
    
    match choice:
        case "1":
            print("--- DANH SÁCH ĐỒ UỐNG ---")
            print(f"{'Mã món':<8} | {'Tên món':<16} | {'Giá bán':<8} | Trạng thái")
            print("-" * 50)
            for drink in menu:
                status_display = "Đang bán" if drink.is_available else "Ngừng bán"
                print(f"{drink.code:<8} | {drink.name:<16} | {drink.price:<8} | {status_display}")
                
        case "2":
            print("--- THÊM ĐỒ UỐNG MỚI ---")
            code = input("Nhập mã món: ").strip().upper()
            
            is_duplicate = False
            for drink in menu:
                if drink.code == code:
                    is_duplicate = True
                    break
                    
            if is_duplicate:
                print("Mã món đã tồn tại trong hệ thống!")
                continue
                
            name = input("Nhập tên món: ").strip()
            
            try:
                price = int(input("Nhập giá bán: "))
                if price <= 0:
                    print("Giá bán không hợp lệ!")
                    continue
            except ValueError:
                print("Giá bán phải là số nguyên!")
                continue
                
            new_drink = Drink(code, name, price)
            menu.append(new_drink)
            print(f"Thành công: Đã thêm món {name} vào thực đơn!")
            
        case "3":
            print("--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")
            code = input("Nhập mã món cần cập nhật: ").strip().upper()
            
            target_drink = None
            for drink in menu:
                if drink.code == code:
                    target_drink = drink
                    break
                    
            if target_drink is None:
                print("Không tìm thấy món có mã này!")
                continue
                
            target_drink.toggle_available()
            status_display = "Đang bán" if target_drink.is_available else "Ngừng bán"
            print(f"\nĐã cập nhật trạng thái món {code}.")
            print(f"Trạng thái hiện tại: {status_display}")
            
        case "4":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4!")