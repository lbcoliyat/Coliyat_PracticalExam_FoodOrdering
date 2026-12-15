print("========== FOOD MENU ==========")
print("1. Chicken Burger - PHP 120")
print("2. Pepperoni Pizza - PHP 250")
print("3. Carbonara - PHP 180")
print("===============================")

from abc import ABC, abstractmethod

class Payment(ABC):
  def __init__(self, custname: str, foodit: str, quantity: int, unitpr:float):
    self.__custname = custname
    self.__foodit = foodit
    self.__quantity = quantity
    self.__unitpr = unitpr

  def get_custname(self):
    return self.__custname

  def get_foodit(self):
    return self.__foodit
  def get_quantity(self):
    return self.__quantity

  def get_unitpr(self):
    return self.__unitpr

  def get_total_amount(self):
    return self.__quantity * self.__unitpr

  def display_payment(self):
    print(f"Customer Name: {self.__custname}")
    print(f"Food Item: {self.__foodit}")
    print(f"Quantity: {self.__quantity}")
    print(f"Unit Price: {self.__unitpr}")
    print(f"Total Amount: {self.get_total_amount()}")

  @abstractmethod
  def proc_pay(self):
    pass

class cashPay(Payment):
  def __init__(self, custname: str, foodit: str, quantity: int, unitpr: float, cash_rec:float ):
    super().__init__(custname, foodit, quantity, unitpr)
    self.cash_rec = cash_rec

  def get_cash_rec(self):
    return self.cash_rec

  def proc_pay(self):
    total = self.get_total_amount()
    print("Cash Recieved: ", self.cash_rec)
    if total > self.cash_rec:
      print("Payment should be greater than or equal to total")
    else:
      print("Payment Method: Cash")
      print("cash recieved; Transmission complete!")
      change = self.cash_rec - total
      print("Change: ",change)

class GcashPay(Payment):
  def __init__(self, custname: str, foodit:str, quantity:int, unitpr:float, ref_no:str):
    super().__init__(custname, foodit, quantity, unitpr)
    self.ref_no = ref_no

  def proc_pay(self):
    print("Payment Method: Gcash")
    print(f"Reference Number: {self.ref_no}")
    print("Transmission complete!")

class cardPay(Payment):
  def __init__(self, custname: str, foodit:str, quantity:int, unitpr:float, card_type: str):
    super().__init__(custname, foodit, quantity, unitpr)
    self.card_type = card_type

  def proc_pay(self):
    print("Payment Method: Card")
    print(f"Enter Card Type(Visa/Mastercard): {self.card_type}")
    print("Transmission complete!")


print("\n=======CASH ORDER=====")
custname = input("Name of Customer: ")
choice = int(input("Select food it(1-3): "))
quantity = int(input("Quantity: "))

if choice == 1:
  foodit = "Chicken Bruger"
  unitpr = 120.0
elif choice == 2:
  foodit = "Pepperoni Pizza"
  unitpr = 250.0
elif choice == 3:
  foodit = "Carbonara"
  unitpr = 180.0
else:
  print("Invalid Input! Only select from the range(1-3)")

order1 = cashPay(custname, foodit, quantity, unitpr, 0)
print("Total Amount: ", order1.get_total_amount())
cash_rec = float(input("Cash Recieved: "))
order1 = cashPay(custname, foodit, quantity, unitpr, cash_rec)


print("\n=======GCASH ORDER====")
custname = input("Name of Customer: ")
choice = int(input("Select food it(1-3): "))
quantity = int(input("Quantity: "))

if choice == 1:
  foodit = "Chicken Bruger"
  unitpr = 120.0
elif choice == 2:
  foodit = "Pepperoni Pizza"
  unitpr = 250.0
elif choice == 3:
  foodit = "Carbonara"
  unitpr = 180.0
else:
  print("Invalid Input! Only select from the range(1-3)")

order2 = GcashPay(custname, foodit, quantity, unitpr, "")
print("Total Amount: ", order2.get_total_amount())
ref_no = str(input("GCash Reference Number: "))
order2 = GcashPay(custname, foodit, quantity, unitpr, ref_no)

print("\n=======CARD ORDER=====")
custname = input("Name of Customer: ")
choice = int(input("Select food it(1-3): "))
quantity = int(input("Quantity: "))

if choice == 1:
  foodit = "Chicken Bruger"
  unitpr = 120.0
elif choice == 2:
  foodit = "Pepperoni Pizza"
  unitpr = 250.0
elif choice == 3:
  foodit = "Carbonara"
  unitpr = 180.0
else:
  print("Invalid Input! Only select from the range(1-3)")
  
order3 = cardPay(custname, foodit, quantity, unitpr, "")
print("Total Amount: ", order3.get_total_amount())
card_type = str(input("Card Type(Visa/Mastercard): "))
order3 = cardPay(custname, foodit, quantity, unitpr, card_type)

print("\n=============")
print("Order Summary")
print("=============\n")

ordz = [order1, order2, order3]
for order in ordz:
  order.display_payment()
  order.proc_pay()
  print("")

print("\n=============")
print("End of the Program")
print("=============\n")
input("Enter any key to exit")