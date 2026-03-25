class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if not hours:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if not email:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment

    def salary(self):
        return self.hours * self.hourly_payment

# 1. Создаем сотрудника с расчетом часов по выходным
emp1 = EmployeeSalary.get_hours("Alexandra", None, 2, "sasha@test.com")
print(f"Часы Александре: {emp1.hours}") # (7-2)*8 = 40

# 2. Создаем сотрудника с генерацией email
emp2 = EmployeeSalary.get_email("Aleksei", 20, 0, None)
print(f"Email Алексея: {emp2.email}") # Aleksei@email.com

# 3. Меняем ставку для всех
EmployeeSalary.set_hourly_payment(500)
print(f"Зарплата Алексея при новой ставке: {emp2.salary()}") # 20 * 500 = 10000
