from data import students


def show_profile(dic):
    print("YOUR PROFILE".center(50,"#"))
    print(f"NAME: {dic["name"]}")
    print(f"ENROLLMENT NUMBER: {dic["enrollment_number"]}")
    print(f"SCHOLAR NUMBER: {dic["scholar_number"]}")
    print(f"SEMESTER: {dic["semester"]}")
    print(f"SECTION: {dic["section"]}")
    print(f"EMAIL: {dic["email"]}")
    print(f"PASSWORD: {dic["password"]}")   
    print(f"MOBILE NUMBER: {dic["mobile_number"]}")
    print(f"DOB: {dic["dob"]}")
    print(f"ADDRESS: {dic["address"]}")
    inputw= input("Enter 1 for modifying your profile and 2 for logging out: ")
    if(inputw=='1'):
        modify_profile(dic)
    if(inputw=='2'):
        logout()
    else:
        show_profile(dic)


def modify_profile(dic):
    key=['name',
    'enrollment_number',
    'scholar_number',
    'semester',
    'section',
    'email',
    'mobile_number',
    'password',
    'dob',
    'address']
    
    print("1. NAME 2. ENROLLMENT NUMBER 3. SCHOLAR NUMBER 4. SEMESTER 5. SECTION 6. EMAIL 7. MOBILE NUMBER 8. PASSWORD 9. DOB 10. ADDRESS")  
    choice=int(input("Enter the field number you want to modify: "))
    if(choice in range(1,11)):
        new_value=input("Enter the new value: ").lower()
        dic[key[choice-1]]=new_value
        print("Profile updated successfully!")
        ans = input("Do you want to modify another field? (y/n): ").lower()
        if ans == 'y':
            modify_profile(dic)
        else:
            show_profile(dic)
    else:
        print("Invalid choice. Please try again.")
        modify_profile(dic)
     




def logout():
    from login import login
    print("You have been logged out successfully.")
    login()


def user(a):
    print(f"WELCOME {a["name"]}".split(" ")[0].center(40,"%"))
    print("WHAT DO YOU LIKE TO DO:")
    print("1. SHOW PROFILE")
    print("2. MODIFY PROFILE")
    print("3. LOGOUT")

    decision = input("Enter your choices(1/2/3): ")
    if(decision=='1'):
        show_profile(a)
    if(decision=='2'):
        modify_profile(a)
    if(decision=='3'):
        logout()
