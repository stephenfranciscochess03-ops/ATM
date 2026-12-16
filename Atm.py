Bal = 1000
ATM_Interface = "===== ATM ====="

def Gui():
    print(ATM_Interface)
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    Option = input("Please choose an option>>")


while True:
    print(ATM_Interface)
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    Option = input("Please choose an option>>")
    if Option == "1":
        print("Your balance is", Bal)

    elif Option == "2":
        while True:
            try:
                Deposit = int(input("How much do you want to deposit?: "))

                if Deposit > 0:
                    Bal += Deposit
                    print("Deposit Successful!")
                    print("Your balance is", Bal)
                    break
                else:
                    print("Invalid Amount")

            except ValueError:
                print("Invalid Amount")

    elif Option == "3":
        while True:
            try:
                Withdraw = int(input("How much do you want to withdraw?"))

                if Withdraw < Bal:
                    Bal -= Withdraw
                    print("Withdrawal Succesful!")
                    print("Your Balance is", Bal)
                    break

                elif Withdraw > Bal:
                    print("Not enough funds to withdraw")
                else:
                    print("Invalid Amount")

            except ValueError:
                print("Invalid Amount")



    elif Option == "4":
        print("Have a nice day!")
        break

    else:
        print("Not a valid Option")

bot_name: str = 'Bob'
print(f'Hello, I am {bot_name}! How can i assist you today?')

while True:
    user_input: str = input('You: ').lower()
    if user_input in ['hi', 'hello', 'hey']:
        print(f'{bot_name}: Hi there how can i help you?')
    elif user_input in ['bye', 'see you']:
        print(f'{bot_name}: Bye!')
    elif user_input in ['+', 'add']:
        print(f'{bot_name}: Sure! Let\'s do some addition please enter two numbers')
        try:
            num1: float = float(input('First number: '))
            num2: float = float(input('Second number: '))
            print(f'{bot_name}: The sum is {num1 + num2}!')
        except ValueError:
            print(f'{bot_name}: Please enter a number!')
    else:
        print("I'm sorry, I don't understand. Please try again.")