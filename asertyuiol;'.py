class Employee:
    def __init__(self, name, salary, department):
        self.name = name                  # публічний
        self._salary = salary            # захищений
        self.__department = department   # приватний
    def get_salary(self):
        return self._salary
    def set_salary(self, new_salary):
        if new_salary >= self._salary:
            self._salary = new_salary
        else:
            print("Не можна зменшувати зарплату")
    def get_department(self):
        return self.__department
    def set_department(self, department):
        self.__department = department
emp = Employee("Іван", 1000, "IT")
print(emp.name)
print(emp.get_salary())
print(emp.get_department())
emp.set_salary()(1200)
emp.set_salary(900)
print(emp.get_salary())