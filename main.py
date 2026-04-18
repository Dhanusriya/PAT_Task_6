print("Question 1 - Bank Account")

class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print("Depositing to bank account of Rs.", amount)
        else:
            print("Deposit failed due to invalid amount.")

    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            print("Withdrawing from bank account of Rs.", amount)
        else:
            print("Withdraw failed due to insufficient balance.")

    def balance(self):
        return self._balance


class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance, interest_rate):
        self.interest_rate = interest_rate
        super().__init__(account_number, balance)

    def calculate_interest(self):
        interest = (self._balance * self.interest_rate) / 100
        return interest


class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance, minimum_balance):
        self.minimum_balance = minimum_balance
        super().__init__(account_number, balance)

    def withdraw(self, amount):
        if self._balance - amount >= self.minimum_balance:
            self._balance -= amount
            print("Withdrawing from bank account of Rs.", amount)
        else:
            print("Minimum balance not maintained.")


account = SavingsAccount("ACCOUNT2908", 15000, 5)
print("Account balance:", account.balance())

account.deposit(1000)

account.withdraw(1500)

print("Interest:", account.calculate_interest())

print("\n Current Account")

curr_acc = CurrentAccount("CURR_ACCOUNT001", 3000, 500)

print("Account balance:", curr_acc.balance())

curr_acc.deposit(1000)
curr_acc.withdraw(1000)
print("Balance After withdrawl:", curr_acc.balance()) #minimum balance
curr_acc.withdraw(2600) # minimum balance should fail

print("---------------------------------------------------------------------------------------------------------------")

print("Question 2 - Employee Management")

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary

class RegularEmployee(Employee):
    def calculate_salary(self):
        return self.salary

class ContractEmployee(Employee):
    def __init__(self, name, rate_per_hour, no_of_hours_worked):
        super().__init__(name, 2)
        self.rate_per_hour = rate_per_hour
        self.no_of_hours_worked = no_of_hours_worked

    def calculate_salary(self):
        return self.rate_per_hour * self.no_of_hours_worked

class Manager(Employee):
    def __init__(self, name, salary, increment):
        super().__init__(name, salary)
        self.increment = increment

    def calculate_salary(self):
        return self.increment + self.salary

reg_employee = RegularEmployee("Dhanu", 20000)
print("Regular employee salary:", reg_employee.calculate_salary())

con_employee = ContractEmployee("Roshan", 2000, 2)
print("Contract employee salary:", con_employee.calculate_salary())

manager_employee = Manager("Suren", 100000, 5000)
print("Manager employee salary:", manager_employee.calculate_salary())

print("-----------------------------------------------------------------------------------------------------------------")

print("Question 3 - Vehicle Rental")

class Vehicle:
    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate

    def calculate_rental_cost(self, no_of_days):
        rental_cost = self.rental_rate * no_of_days
        return rental_cost

class Car(Vehicle):
    def calculate_rental_cost(self, no_of_days):
        return (self.rental_rate * no_of_days) + 200

class Bike(Vehicle):
    def calculate_rental_cost(self, no_of_days):
        return self.rental_rate * no_of_days

class Truck(Vehicle):
    def __init__(self, model, rental_rate, load_charge):
        super().__init__(model, rental_rate)
        self.load_charge = load_charge

    def calculate_rental_cost(self, no_of_days):
        return (self.rental_rate * no_of_days) + self.load_charge

car = Car("Audi", 1000)
print("Car Rental for (3) days:", car.calculate_rental_cost(3))

bike = Bike("Yamaha", 500)
print("Bike for (3) days:", bike.calculate_rental_cost(3))

truck = Truck("Volvo", 2000, 500)
print("Truck rental for (3) days:", truck.calculate_rental_cost(3))

print("---------------------------------------------------------------------------------------------------------------")

