details= {
'name':"",
'enrollment_number':"",
'scholar_number':"",
'semester':"",
'section':"",
'email':"",
'mobile_number':'',
'password':"",
'dob':"",
'address':"",
'score':{
    'java':0,
    'python':0,
    'dbms':0,
}
}

def register():
    global name, enrollment_number, scholar_number, semester, section, email, mobile_number, password, dob, address #global add krne se global variable ko modify kr skta hu
    print("Registration Form".center(30,'*'))
    details["name"] = input("Enter your full name: ").lower()
    details["enrollment_number"] = input("Enter your enrollment number: ").upper()
    details["scholar_number"] = input("Enter your scholar number: ").lower()
    details["semester"] = input("Enter your current semester: ").lower()
    details["section"] = input("Enter your section: ").lower()
    details["email"] = input("Enter your email address: ").lower()
    details["mobile_number"] =(input("Enter your mobile number: "))
    details["password"] = input("Create a password: ")
    details["dob"] = input("Enter your date of birth (DD/MM/YYYY): ")
    details["address"] = input("Enter your address (street name, city, state): ")

    if (details["name"] and details["enrollment_number"] and details["scholar_number"] and details["semester"] and details["section"] and details["email"] and details["mobile_number"].isnumeric() and details["password"] and details["dob"] and details["address"]):
        from data import insert_data
        status = insert_data(details)
        if status:
           print("Registration Successful!")
           from main import main
           main()
        else:
           print("some error took place during registration. Please try again.") 
           register()           
    else:
        print("All fields are required with valid data!\n Please try again.")
        register()    
    
    
