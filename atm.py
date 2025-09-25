balance = 1000

def atm():
    global balance
    print("_Polaris bank")
    print(f"balance: ${balance}")

amount = int(input("Enter amount to withdraw:"))

if amount > balance:
    print("Insufficient funds")
else:
    balance -= amount
    print("Withdrawal successful")
    print(f"remaining balance: ${balance}")

atm()