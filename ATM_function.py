# def balance(user:int)->int:
#     opening_balance=0
#     if user<0:
#         raise ValueError("the opening balance should not be negative!")
#     if user==0:
#         print("ok! i wish you have good day!")
#     else:
#             opening_balance+=user
#     return opening_balance

def deposit(initial_balance:int):
    user = int(input("enter amount to deposit: "))
    if user>0:
        initial_balance+=user
    else:
        print("number should be positive")
    return initial_balance

def withdraw(initial_balance:int)->int:
    user = int(input("enter amount to withdrew: "))
    if initial_balance>= user:
        initial_balance-=user
    else:
        print("insufficient balance!")
    return initial_balance


