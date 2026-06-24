
def showBalance(balance):
    print("*****************************")
    print(f"Your balance is :${balance:.2f}")
    print("*****************************")


def deposit():
    amount=float(input("enter your deposit:"))
    if amount<0:
        print("*****************************")
        print("enter valid deposit.")
        print("*****************************")
        return 0
    else:
        return amount


def withdraw(balance):
    amount=float(input("enter an amount to withdraw:"))
    if amount>balance:
        print("*****************************")
        print("Insufficient Funds")
        print("*****************************")
        return 0
    elif amount<0:
        print("*****************************")
        print("enter valid amount.")
        print("*****************************")
        return 0
    else:
        return amount


balance=0
isRunning=True


while isRunning:
    print("*****************************")
    print("       Banking Program:      ")
    print("*****************************")
    choice=input("enter your choice from ( 1/Show Balance , 2/Deposite , 3/Withdraw , 4/Exit ):")
    match choice:
        case "1":
            showBalance(balance)
        case "2":
            balance=balance+deposit()
        case "3":
            balance=balance-withdraw(balance)
        case "4":
            isRunning=False
            print("Program End Have A Nice Day ^_^")
        case  _ :
            print("enter valid choice!")
