plans = {
    "1" : 199,
    "2" : 299,
    "3" : 399,
    "4" : 499,
    "5" : 599
}

mobile = input("Enter Your Phone Number: ")
Balance = 10000

if len(mobile) == 10 and mobile.isdigit():
    while True:
        if Balance <= 198:
            print("Please Enter Balance into wallet for Recharge.")
            Balance = int(input("Enter Amount: "))
        else:
            print(f"Your wallet Balance is: Rs. {Balance}")
        print("1. Recharge - Rs. 199 ")
        print("2. Recharge - Rs. 299 ")
        print("3. Recharge - Rs. 399 ")
        print("4. Recharge - Rs. 499 ")
        print("5. Recharge - Rs. 599 ")
        print("6. Exit\n")
        choice = input("\nEnter Your recharge Plan: ")

        if choice in plans:
            amount = plans[choice]
            print(f"\nPlease Comfirme the Recharge Amount...{amount} and Mobile number...{mobile}")
            print("         |Yes|           |No|         ")
            confirm = input("\nEnter confirmation:  ")
            if "yes" == confirm.lower():
                print("\nRecharge Successfull For...", mobile)
                print(f"Recharge Amount: {amount}")
                Balance -= amount
                print(f"Remaining Wallet amount is: Rs. {Balance}")
                break
            elif confirm.lower() == "no":
                print("Recharge Cancled...!")
                break
            else:
                print("Thank you for using our recharge service!")
                break
        elif choice == "6":
            print("Thank you for using our recharge service!")
            break
        else:
            print("Invalid Plan! Please try again.")
            break
else:
    print("Invalide Phone Number....!")