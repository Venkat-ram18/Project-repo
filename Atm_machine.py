Balance = 1000

while True:
    print("1. Check Balance ")
    print("2. Amount Deposite")
    print("3. Amount withdrawl")
    print("4. Exit")

    Choose = int(input('Enter the Number: '))

    if Choose == 1:
        print("Your Avialable Balance is: ", Balance)

    elif Choose == 2:
        deposite_amount = int((input("enter deposite amount: ")))
        Balance +=  deposite_amount
        print("Amount Deposited :", deposite_amount)
        print("Total Blanace :", Balance)

    elif Choose == 3:
        amount_withdrawl = int((input("enter the amount: ")))
        if amount_withdrawl <= Balance:
            Balance -= amount_withdrawl
            print("Amount withdrawn sucessfully", amount_withdrawl)
            print("Total Balance :", Balance)
        else:
            print('Insufficient balance')

    elif Choose == 4:
        print("Exit")
        break
        
    else:
        print("ERROR")



    


