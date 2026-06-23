class Salesperson:
    def __init__(self, id, name, base_salary, sales_amount, commission_rate):
        self.id = id
        self.name = name
        self.base_salary = base_salary
        self.sales_amount = sales_amount
        self.commission_rate = commission_rate
        self.commission_amount = 0.0
        self.total_income = 0.0
        self.income_type = ""
        self.calculate_commission()
        self.calculate_income()
        self.classify_income()

    def calculate_commission(self):
        self.commission_amount = self.sales_amount * self.commission_rate / 100

    def calculate_income(self):
        self.total_income = self.base_salary + self.commission_amount

    def classify_income(self):
        if self.total_income < 8_000_000:
            self.income_type = "Thấp"
        elif self.total_income < 15_000_000:
            self.income_type = "Trung bình"
        elif self.total_income < 30_000_000:
            self.income_type = "Khá"
        else:
            self.income_type = "Xuất sắc"

    def recalculate(self):
        self.calculate_commission()
        self.calculate_income()
        self.classify_income()


class SalespersonManager:
    def __init__(self):
        self.salespersons = []

    def add_salesperson(self, salesperson):
        self.salespersons.append(salesperson)

    def show_all(self):
        if not self.salespersons:
            print("\nDanh sách nhân viên bán hàng đang rỗng!\n")
            return

        print("\n{:<10} {:<25} {:>12} {:>14} {:>12} {:>15} {:>15} {:>16}".format(
            "Mã NV", "Họ tên", "Lương cứng", "Doanh số", "Hoa hồng", "Tiền hoa hồng", "Tổng thu nhập", "Phân loại"))
        print("-" * 120)
        for sp in self.salespersons:
            print("{:<10} {:<25} {:>12,.0f} {:>14,.0f} {:>12,.2f}% {:>15,.0f} {:>15,.0f} {:>16}".format(
                sp.id,
                sp.name,
                sp.base_salary,
                sp.sales_amount,
                sp.commission_rate,
                sp.commission_amount,
                sp.total_income,
                sp.income_type
            ))
        print()

    def find_by_id(self, salesperson_id):
        for salesperson in self.salespersons:
            if salesperson.id == salesperson_id:
                return salesperson
        return None

    def is_duplicate_id(self, salesperson_id):
        return self.find_by_id(salesperson_id) is not None

    def update_salesperson(self, salesperson_id, base_salary, sales_amount, commission_rate):
        salesperson = self.find_by_id(salesperson_id)
        if salesperson is None:
            return False
        salesperson.base_salary = base_salary
        salesperson.sales_amount = sales_amount
        salesperson.commission_rate = commission_rate
        salesperson.recalculate()
        return True

    def delete_salesperson(self, salesperson_id):
        salesperson = self.find_by_id(salesperson_id)
        if salesperson is None:
            return False
        self.salespersons.remove(salesperson)
        return True

    def search_salesperson(self, keyword):
        keyword_lower = keyword.strip().lower()
        results = []
        for salesperson in self.salespersons:
            if keyword_lower in salesperson.name.lower():
                results.append(salesperson)
        return results


def input_nonempty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Giá trị không được để trống. Vui lòng thử lại.")


def input_float(prompt, min_value=None, max_value=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Giá trị phải là một số. Vui lòng nhập lại.")
            continue

        if min_value is not None and value < min_value:
            if max_value is not None:
                print(f"Giá trị phải nằm trong khoảng [{min_value}, {max_value}]. Vui lòng nhập lại.")
            else:
                print(f"Giá trị phải lớn hơn hoặc bằng {min_value}. Vui lòng nhập lại.")
            continue

        if max_value is not None and value > max_value:
            print(f"Giá trị phải nhỏ hơn hoặc bằng {max_value}. Vui lòng nhập lại.")
            continue

        return value


def display_menu():
    print("================ MENU ================")
    print("1. Hiển thị danh sách nhân viên bán hàng")
    print("2. Thêm nhân viên bán hàng mới")
    print("3. Cập nhật nhân viên bán hàng")
    print("4. Xóa nhân viên bán hàng")
    print("5. Tìm kiếm nhân viên bán hàng")
    print("6. Thoát")
    print("=====================================")


def input_menu_choice():
    while True:
        choice = input("Nhập lựa chọn của bạn: ").strip()
        if choice in {"1", "2", "3", "4", "5", "6"}:
            return int(choice)
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 6.")


def input_yes_no(prompt):
    while True:
        choice = input(prompt).strip().lower()
        if choice in {"y", "n"}:
            return choice
        print("Lựa chọn không hợp lệ. Vui lòng nhập Y hoặc N.")


def add_salesperson_workflow(manager):
    print("\n=== Thêm nhân viên bán hàng mới ===")
    while True:
        salesperson_id = input_nonempty_string("Nhập mã nhân viên: ").upper()
        if manager.is_duplicate_id(salesperson_id):
            print("Mã nhân viên đã tồn tại. Vui lòng nhập mã khác.")
        else:
            break

    name = input_nonempty_string("Nhập họ tên nhân viên: ")
    base_salary = input_float("Nhập lương cứng: ", min_value=0)
    sales_amount = input_float("Nhập doanh số bán hàng: ", min_value=0)
    commission_rate = input_float("Nhập tỷ lệ hoa hồng (%): ", min_value=0, max_value=100)

    salesperson = Salesperson(
        id=salesperson_id,
        name=name,
        base_salary=base_salary,
        sales_amount=sales_amount,
        commission_rate=commission_rate
    )
    manager.add_salesperson(salesperson)
    print("Thêm nhân viên bán hàng thành công!\n")


