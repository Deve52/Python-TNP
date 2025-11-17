def changeQuizQuestions(field):
    print("\n")
    from data import fetch_quiz_data,modify_quiz_data
    quizData= fetch_quiz_data()
    print(" Current Questions ".center(50,'*'))
    count=1
    for i in quizData[field]:
        
        
        print(f"{count} {i['question']} ")
        count+=1
    questionNo = int(input("Enter the question number you want to modify: ")) 
    questionData= input("Enter the new question: ")
    opt=[]
    for j in range(4):
        val= input(f"Enter option {j+1}: ")
        opt.append(val)
    answer= input("Enter the correct answer: ")

    quizData[field][questionNo-1]={
        "question": questionData,
        "options": opt,
        "answer": answer}
    if modify_quiz_data(quizData):
        print("Quiz question updated successfully!")
    else:
        print("Error updating quiz question. Please try again.")
    
    print("\nDo you want to modify another question? ")
    ans = input("(y/n): ").lower()
    if ans == 'y':
        changeQuizQuestions(field)
    else:
        adminOption()

def adminOption2(userData):
        print("\nACTIVITIES:\n1. view score history of user\n2. back to admin menu ")
        activity = int(input("Enter your choice(1/2): "))
        if activity == 1:
                en = input("Enter enrollment number of user: ").upper()
                if en in userData:
                    from data import fetch_score_data
                    scoreData = fetch_score_data(en)
                    if scoreData==[]:
                        print("No Quiz attempts found for this user.")
                        adminOption2(userData)
                        return
                    else:
                       for i in scoreData:
                           print(i)
                        #---------------------------------------------------------------------------------------------------------------HERE
                       print("\nwhat you want to do next?")
                       print("1. view another user score history\n2. back to admin menu")
                       choice = int(input("Enter your choice(1/2): "))
                       if choice == 1:
                           adminOption2(userData)
                       elif choice == 2:
                           adminOption()
                else:
                    print("Enrollment not found.")
                    adminOption2(userData)
                    return
        elif activity == 2:
                adminOption()
        else:
                print("Invalid choice. Please try again.")
                adminOption()
        
    

def adminOption():
        print("\n")
        print(" Welcome, Admin! ".center(30,'*'))
        print("1. View all users\n2. Edit Quiz Data\n3. Logout")
        choice = int(input("Enter your choice(1/2/3): "))
        if choice == 1:
            from data import fetch_all_data
            userData = fetch_all_data(True)
            print("\n User Details ".center(50,'*'))
            k=0
            for key,value in userData.items():
                print(f"{k+1}. {userData[key]["name"]} {key.upper()}")
                k+=1
            adminOption2(userData)
        elif choice == 2:
            field =int(input("FIELDS:\n1.python\n2.java\n3.dbms\nEnter the quiz field you want(1/2/3) : "))
            if field == 1:
                changeQuizQuestions("python")
            elif field == 2:
                changeQuizQuestions("java")
            elif field == 3:
                changeQuizQuestions("dbms")
            else:
                print("Invalid choice. Please try again.")
                adminOption()

        elif choice == 3:
            from main import main
            print("You have been logged out successfully.")
            main()
        else:
            print("Invalid choice. Please try again.")
            adminOption()


def adminLogin():
    
    print(" Admin login ".upper().center(30,'*'))
    username = input("Enter admin username(admin): ")
    password = input("Enter admin password(admin123): ")
    from data import adminData as ad
    data = ad()
    if username == data["username"] and password == data["password"]:
        print("\nAdmin login successful!")
        adminOption()
        
    else:
        print("\nInvalid admin credentials.")
        from main import main           
        main()

        ##############################################################333admin under development