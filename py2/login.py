from data import students
from user import user
def login():
    enrollment=input("Enter the enrollment number: ").lower()
    if(students.get(enrollment)):
        print("user found")
        user(students[enrollment])
    else:
        print("No user registered with that enrollement number")
        from register import register  
        register()