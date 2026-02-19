# # 1 завдання
# class BankAccount:
#     def __init__(self, balance=0):
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#         else:
#             print("Сума повинна бути додатною")

#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Недостатньо коштів або некоректна сума")

#     @property
#     def balance(self):
#         return self.__balance
# # 2 завдання
# class UserProfile:
#     def __init__(self,email):
#         self.__email = email
#     def email(self):
#         return self.__email
#     def email(self,value):
#         if '@' in value:
#             self.__email = value
#         else:
#             print('Некоректний ввід')
# # 3 завдання 
# class Battery:
#     def __init__(self, charge=100):
#         self.__charge = 100
#         self.charge = charge

#     @property
#     def charge(self):
#         return self.__charge

#     @charge.setter
#     def charge(self, value):
#         if 0 <= value <= 100:
#             self.__charge = value
#         else:
#             print("Заряд повинен бути від 0 до 100")
# # 4 завдання
# class Speaker:
#     def __init__(self, volume=5):
#         self.__volume = 5
#         self.volume = volume

#     @property
#     def volume(self):
#         return self.__volume

#     @volume.setter
#     def volume(self, value):
#         if 0 <= value <= 10:
#             self.__volume = value
#         else:
#             print("Гучність повинна бути від 0 до 10")
# # 5 завдання
# class Character:
#     def __init__(self, health=100):
#         self.__health = health

#     def damage(self, amount):
#         if amount > 0:
#             self.__health -= amount
#             if self.__health < 0:
#                 self.__health = 0

#     def heal(self, amount):
#         if amount > 0:
#             self.__health += amount

#     @property
#     def health(self):
#         return self.__health
