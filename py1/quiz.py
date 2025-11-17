from datetime import datetime
def startQuiz(allQuestionsList,data,en,field):
    try:
        import random
        list=random.sample(allQuestionsList,10)
        score = 0
        print("\n")
        for dict in range(0,10):
            print(f"Q{dict+1}. {list[dict]['question']}\n1.{list[dict]['options'][0]}\n2.{list[dict]['options'][1]}\n3.{list[dict]['options'][2]}\n4.{list[dict]['options'][3]}")
            answer = int(input("Enter your answer: "))
            if list[dict]['options'][answer-1]==list[dict]["answer"]:
                score += 1
                print("Correct answer!\n")
            else:
                print(f"Wrong answer! The correct answer is {list[dict]['answer']}\n")
        
        if score>data[en]['score'][field]:
            data[en]['score'][field]=score
            from data import modify_data
            modify_data(data)
            from data import fetch_score_data,modify_score_data
            fetch_score_data(en)
            modify_score_data(
                {
                "enrollment_number": data[en]['enrollment_number'],
                "field": field,
                "score": score,
                "data&time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
            )
        print(f"Your final score is {score}/10".upper())
    except Exception as e:
        print("An error occurred during the quiz. Please try again.")
        print(f"Error details: {e}")
        startQuiz(list,data,en,field)

def optionAfterQuiz(data,en):
    print("1. Play again\n2. Return to profile menu")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        playQuiz(data,en)
    elif choice == 2:
        from user import user
        user(data,en)
    else:
        print("Invalid choice!!")
        optionAfterQuiz(data,en)


def playQuiz(data,en):
    print("\nPLAY QUIZ".center(40,'*'),end='\n\n')
    print("Available fields:\n1. python\n2. java\n3. dbms")
    field_choice = int(input("Enter the field you want to play quiz in: "))
    from data import fetch_quiz_data
    quiz_data = fetch_quiz_data()

    if field_choice == 1:
        field = "python"
        startQuiz(quiz_data[field],data,en,field)
        optionAfterQuiz(data,en)

    elif field_choice == 2:
        field = "java"
        startQuiz(quiz_data[field],data,en,field)    
        optionAfterQuiz(data,en)
    elif field_choice == 3:
        field = "dbms"
        startQuiz(quiz_data[field],data,en,field)    
        optionAfterQuiz(data,en)
    else:
        print("Invalid choice. Please try again.")
        playQuiz()
        
    
        
    