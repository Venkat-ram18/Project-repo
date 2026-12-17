

# 2  (New updated Atm code, with PIN verification..)

Balance = 1000

#PIN verrification
while True:
    pin = int(input('enter your pin number: '))

    if pin == 1452:
        print('Valid Pin')
        break
    
    else:
        print('invalid pin, try again')
        


#ATM operations
while True:
    print('1. check amount')
    print('2. amount withdrawl')
    print('3. amount deposite')
    print('4. Exit')



    choose = int(input('enter the choice: '))

    if choose == 1:
        print('Your available balance is: ', Balance)

    elif choose == 2:
        withdrwal_amount = int(input('enter withdrwal_amount: '))
        if withdrwal_amount <= Balance:
            Balance -= withdrwal_amount
            print('Your amount withdrwal is: ', withdrwal_amount)
            print('Your total_balace is: ', Balance)

        else:
            print('Insufficinet Balance')

    elif choose == 3:
        deposite_amount = int(input('enter the deposite amount: '))
        Balance += deposite_amount
        print('Your deposite_amount is: ', deposite_amount)
        print('Your available balace is: ', Balance)

    elif choose == 4:
        print('Thanks for choosing our bank, You are always Welcome')
        break
        
    else:
        print('Error')


