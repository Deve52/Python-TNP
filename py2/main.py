from register import register
from login import login

print("Welcome in student login system".center(30,'*'))
ans = input("Are you a new user?(y/n): ").lower()
if ans == 'y':
    register()
else:
    login()