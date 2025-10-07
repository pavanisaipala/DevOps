
import bank

my_account = bank.create_account("Pavani", 1000)
print("Account created:", my_account)


bank.deposit(my_account, 500)

bank.withdraw(my_account, 300)


bank.withdraw(my_account, 1500)


print("Final account details:", my_account)
