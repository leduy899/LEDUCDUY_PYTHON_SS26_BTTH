from abc import ABC,abstractmethod
import sys
class Employee(ABC):
    def __init__(self,id,name,emp_type):
        self.id = id
        self.name = name
        self.emp_type = emp_type
    def display_info(self):
        #Hiển thị thông tin cơ bản của nhân viên
        print(f"Mã NV: {self.id} | Họ tên: {self.name} | Loại: {self.emp_type}")
    @abstractmethod
    def calculate_salary(self):
        #Method trừu tượng để tính lương
        pass
class FullTimeEmployee(Employee):
    def __init__(self,id,name,base_salary,bonus):
        super().__init__(id,name,"Full-time")
        self.base_salary = base_salary
        self.bonus = bonus
    def calculate_salary(self):
        return self.base_salary + self.bonus
class PartTimeEmployee(Employee):
    def __init__(self,id,name,working_hours,hourly_rate):
        super().__init__(id,name,"Part-time")
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate
    def calculate_salary(self):
        return self.working_hours * self.hourly_rate
class InternEmployee(Employee):
    def __init__(self, id, name, allowance):
        super().__init__(id,name,"Intern")
        self.allowance = allowance
    def calculate_salary(self):
        return self.allowance

def display_employee(employees):
    print("---DANH SÁCH NHÂN VIÊN---")
    for employee in employees:
        employee.display_info()
    print("\n")
def display_salaries(employees):
    print("--- BẢNG LƯƠNG NHÂN VIÊN")
    for employee in employees:
        salary = employee.calculate_salary() # Tính đa hình giúp cho việc sẽ in ra bảng lương của từng nhân viên giữ từng chức vụ cụ thể
        print(f"{employee.id} | {employee.name:<12} | Lương: {salary:,.0f} VND")
    print("\n")
def main():
    #Mocking data
    employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
    ]
    while True:
        choice = input("""=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================
Chọn chức năng (1-3):""")
        match choice:
            case '1':
                display_employee(employees)
            case '2':
                display_salaries(employees)
            case '3':
                print("Đang tiến hành thoát chương trình")
                break
if __name__ == "__main__":
    main()
    
