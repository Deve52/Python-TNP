# from data import students
def show_profile(data,en):
    print("\n")
    print(" YOUR PROFILE ".center(50,"*"))
    print(f"NAME: {data[en]["name"]}")
    print(f"ENROLLMENT NUMBER: {data[en]["enrollment_number"]}")
    print(f"SCHOLAR NUMBER: {data[en]["scholar_number"]}")
    print(f"SEMESTER: {data[en]["semester"]}")
    print(f"SECTION: {data[en]["section"]}")
    print(f"EMAIL: {data[en]["email"]}")
    print(f"PASSWORD: {data[en]["password"]}")   
    print(f"MOBILE NUMBER: {data[en]["mobile_number"]}")
    print(f"DOB: {data[en]["dob"]}")
    print(f"ADDRESS: {data[en]["address"]}")
    print(f"SCORES:\n  python:{data[en]['score']['python']}\n  java:{data[en]['score']['java']}\n  dbms:{data[en]['score']['dbms']}")
    inputw= int(input("\nWhat do you want to do next?\n1. Modify Profile\n2. Logout\nEnter your choice(1/2): "))
    if(inputw==1):
        modify_profile(data,en)
    if(inputw==2):
        logout()
    else:
        print("Invalid choice!!")
        show_profile(data,en)


def modify_profile(data,en):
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
    print("\n")
    print("1. NAME \n2. ENROLLMENT NUMBER \n3. SCHOLAR NUMBER \n4. SEMESTER \n5. SECTION \n6. EMAIL \n7. MOBILE NUMBER \n8. PASSWORD \n9. DOB \n10. ADDRESS")  
    choice=int(input("\nEnter the field number you want to modify: "))
    if(choice in range(1,11)):
        new_value=input(f"Enter the new value of {key[choice-1]}: ")
        data[en][key[choice-1]]=new_value 
        if(choice==2):  #if enrollment number is changed then key also has to be changed
           data[new_value] = data.pop(en)

        from data import modify_data
        if modify_data(data):
          
           print("Profile updated successfully!")
        else:
           print("Error updating profile. Please try again.")
           modify_profile(data,en)
        ans = input("\nDo you want to modify another field? (y/n): ").lower()
        if ans == 'y':
            modify_profile(data,en)
        else:
            show_profile(data,en)
    else:
        print("Invalid choice. Please try again.")
        modify_profile(data,en)
     




def logout():
    from main import main
    print("\n")
    print("You have been logged out successfully.")
    main()


def user(data,en):
    print(f" WELCOME {data[en]["name"].split(" ")[0]} ".center(40,"*"))
    print("WHAT DO YOU LIKE TO DO:")
    print("1. SHOW PROFILE")
    print("2. MODIFY PROFILE")
    print("3. PLAY QUIZ")
    print("4. LOGOUT")

    decision = input("Enter your choices(1/2/3): ")
    if(decision=='1'):
        show_profile(data,en)
    elif(decision=='2'):
        modify_profile(data,en)
    elif(decision=='3'):
        from quiz import playQuiz
        playQuiz(data,en)
    elif(decision=='4'):
        logout()
    else:
        print("Invalid choice!!")
        user(data,en)
