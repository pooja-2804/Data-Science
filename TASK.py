#TASK1  ====PAYMENT SYSTEM USING OOPS CONCEPTS=======
# from abc import ABC, abstractmethod

# class PaymentGateway(ABC):        # Abstraction
#     @abstractmethod
#     def pay(self, amount):
#         pass

# class CardPayment(PaymentGateway):    # Inheritance
#     def pay(self, amount):             # Polymorphism
#         print(f"Paid ₹{amount} using Card")

# class UPIPayment(PaymentGateway):
#     def pay(self, amount):
#         print(f"Paid ₹{amount} using UPI")

# class BankPayment(PaymentGateway):
#     def pay(self, amount):
#         print(f"Paid ₹{amount} using Bank Transfer")

# # Object creation
# payment1 = UPIPayment()
# payment1.pay(1000)
# payment2 = CardPayment()
# payment2.pay(2000)
# payment3 = BankPayment()
# payment3.pay(3000)

#TASK2 ======Media player using OOPS CONCEPTS=========
# from abc import ABC, abstractmethod

# class MediaPlayer(ABC):
#     @abstractmethod
#     def play(self):
#         pass

# class TV(MediaPlayer):
#     def play(self):
#         print("Playing video on TV")

# class Mobile(MediaPlayer):
#     def play(self):
#         print("Playing video on Mobile")

# class Tablet(MediaPlayer):
#     def play(self):
#         print("Playing video on Tablet")

# device = Mobile()
# device.play()
# device1 = TV()
# device1.play()
# device2 = Tablet()
# device2.play()

#TASK3 ======Notification System using OOPS CONCEPTS=========
# from abc import ABC, abstractmethod

# class Notification(ABC):
#     @abstractmethod
#     def send(self, message):
#         pass

# class WhatsApp(Notification):
#     def send(self, message):
#         print(f"WhatsApp message sent: {message}")

# class Email(Notification):
#     def send(self, message):
#         print(f"Email sent: {message}")

# class SMS(Notification):
#     def send(self, message):
#         print(f"SMS sent: {message}")

# notify = Email()
# notify.send("Your order is confirmed")
# notify1 = WhatsApp()
# notify1.send("Your package has been shipped")
# notify2 = SMS()
# notify2.send("Your payment is successful")
#TASK4 ======ATM Machine using OOPS CONCEPTS=========
# class ATM:
#     def __init__(self, balance):
#         self.__balance = balance     # Encapsulation (private variable)

#     def deposit(self, amount):
#         self.__balance += amount
#         print("Deposited:", amount)

#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#             print("Withdrawn:", amount)
#         else:
#             print("Insufficient Balance")

#     def check_balance(self):
#         print("Balance:", self.__balance)

# atm = ATM(5000)
# atm.deposit(2000)
# atm.withdraw(3000)
# atm.check_balance()
# atm.withdraw(5000)
# # atm.__balance = 10000  # This will not change the balance due to 
# # encapsulation
# # atm.check_balance()
