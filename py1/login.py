# from data import students
# from user import user
def loginOption():
    print("\n")
    print("1. Try again\n2. return to main menu")
    choice = input("enter the choice: ")
    if choice == '1':
        login()
    elif choice == '2':
        from main import main
        main()
    else:
        print("Invalid choice!!")
        loginOption()

def login():
    print("student LOGIN FORM ".upper().center(30,'*'))
    enrollment=input("Enter the enrollment number: ").upper()
    password = input("Enter the password : ")
    from data import fetch_data 
    allData = fetch_data(enrollment,password)
    if allData:
        from user import user
        print("\n")
        user(allData,enrollment)
    else:
        loginOption()  






    # if(students.get(enrollment)):
    #       print("user found")
    #       user(students[enrollment])
    # else:
    #     print("No user registered with that enrollement number")
    #     from register import register  
    #     register()