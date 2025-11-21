from data import insert_data
details= {'name':"",
'enrollment_number':"",
'scholar_number':"",
'semester':"",
'section':"",
'email':"",
'mobile_number':0,
'password':"",
'dob':"",
'address':""}

def register():
    global name, enrollment_number, scholar_number, semester, section, email, mobile_number, password, dob, address #global add krne se global variable ko modify kr skta hu
    print("Registration Form".center(30,'&'))
    details["name"] = input("Enter your full name: ").lower()
    details["enrollment_number"] = input("Enter your enrollment number: ").lower()
    details["scholar_number"] = input("Enter your scholar number: ").lower()
    details["semester"] = input("Enter your current semester: ").lower()
    details["section"] = input("Enter your section: ").lower()
    details["email"] = input("Enter your email address: ").lower()
    details["mobile_number"] =(input("Enter your mobile number: ")).lower()
    details["password"] = input("Create a password: ").lower()
    details["dob"] = input("Enter your date of birth (DD/MM/YYYY): ").lower()
    details["address"] = input("Enter your address: ").lower()
    if (details["name"] and details["enrollment_number"] and details["scholar_number"] and details["semester"] and details["section"] and details["email"] and details["mobile_number"] and details["password"] and details["dob"] and details["address"]):
        from login import login
        print("Registration Successful!")
        insert_data(details)
        login()
    else:
        print("All fields are required. Please try again.")
        register()    