class Employee:
    def __init__(self, name, salary, department):
        self.name = name
        self._salary = salary
        self.__department = department


    def get_salary(self):
        return self._salary

    def set_salary(self, new_salary):
        if new_salary >= self._salary:
            self._salary = new_salary
        else:
            print("Зарплату не можна зменшити!")




    def get_department(self):
        return self.__department


    def set_department(self, dep):
        self.__department = dep


emp = Employee("Іван", 1000, "IT")

print(emp.name)
print(emp.get_salary())

emp.set_salary(1200)
emp.set_salary(800)

emp.add_salary(200)

print(emp.get_department())