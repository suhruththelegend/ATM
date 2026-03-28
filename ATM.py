account = True
pin = 1061016
balance = 201256

if account:
    enter_password = int(input("Enter your password: "))
    
    if enter_password == pin:
        withdrawal_amt = int(input("Enter the amount you want to withdraw here: "))
        
        if withdrawal_amt < balance:
            balance -= withdrawal_amt
            print("Withdrawal is successful", balance)
        else:
            print("Insufficient balance entered")
    
    else:
        print("Wrong password entered")

else:
    print("Account is not active")
    
