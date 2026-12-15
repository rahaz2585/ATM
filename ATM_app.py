import logging

import ATM_function

logging.basicConfig(filename="my_app.log",
                    level=20,
                    format="%(asctime)s - %(levelname)s - %(message)s")
logger=logging.getLogger()

from ATM_function import withdraw,deposit
def print_text():
    print("This message is from ATM_function.py")
if __name__ == "__main__":
    print_text()

    while True:
        print("-"*20,"MENU","-"*20)
        user_choice = input("1.See opening balance\n"
                            "2.Amount to deposit\n"
                            "3.Amount to withdrew\n"
                            "4 Exit\n->")
        logger.info("menu show the user")

        print("-"*44)
        try:
            if user_choice=="1":
                print(f"Your current balance {initial_balance}")
                logger.info(f"The value of balance : {initial_balance}")

            elif user_choice=="2":
                old_balance=initial_balance
                initial_balance=deposit(initial_balance)
                amount_deposited=initial_balance - old_balance
                logger.info(f"Deposit successful _ amount: {amount_deposited} ")

            elif user_choice=="3":
                old_balance_=initial_balance
                initial_balance=withdraw(initial_balance)
                amount_withdrew=old_balance_ - initial_balance
                logger.info(f"withdraw successful _ amount: {amount_withdrew} ")

            elif user_choice=="4":
                logger.info("User enter 4 and exit to app.")
                break
            elif user_choice!="1234":
                print("This number not in menu")
                logger.info(f"The nimber not in menu -> {user_choice}")

        except ValueError as e1:
            print("something went wrong",e1)
            logger.error(e1)
        except Exception as e :
            print("something went wrong!")
            logger.error(e)

