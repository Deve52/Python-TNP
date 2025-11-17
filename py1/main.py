def main():
    print("\n")
    print(" Welcome in student login system ".upper().center(50,'*'))
    print("1. Register\n2. Login\n3. Admin-login\n4. Exit".upper())
    choice=int(input("Enter your choice: "))
    if choice==1:
        from register import register
        print("\n")
        register()
    elif choice==2:
        from login import login
        print("\n")
        login()
    elif choice==3:
        from admin import adminLogin
        print("\n")
        adminLogin()
    elif choice==4:
        exit()
    else:
        print("Invalid choice. Please try again.")
        main()
main()
# ans = input("Are you a new user?(y/n): ").lower()
# if ans == 'y':
#     register()
# else:
#     login()


