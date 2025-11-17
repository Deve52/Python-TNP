
# students={}
# def insert_data(a):
#     students[a["enrollment_number"]]=a
   
# print(students)

# admin={
#     "username":"admin",
#     "password":"admin123"
# }

import pickle

def fetch_all_data(a):
    try:
        if a:
            with open("studentLoginSystemData.pkl","rb") as f:
                data = pickle.load(f)
                return data
    except:
        return {}
      


def insert_data(student):
    try:
       with open("studentLoginSystemData.pkl","rb") as rb:
           data = pickle.load(rb)   
       f = open("studentLoginSystemData.pkl","wb")
       data[student["enrollment_number"]]=student
       pickle.dump(data,f)
       f.close()
       return True
    except:
        return False


def fetch_data(a,b):
    with open("studentLoginSystemData.pkl","rb") as f:
            try:
                dict= pickle.load(f)
                # print(dict["enrollment_number"],dict["enrollment_number"]["password"])
                if a in dict:
                    if b==dict[a]["password"]:
                        return dict
                    else: 
                        print("credential Incorrect!❌")
                        return False
                else:
                    print("credential Incorrect!❌")
                    return False
            except:
                print("due to some error login failed!❌")
                return False
            
def modify_data(data):
    try:
        f = open("studentLoginSystemData.pkl","wb")
        pickle.dump(data,f)
        f.close()
        return True
    except:
        return False

            


    
# readFile= open("studentLoginSystemData.pkl","rb")
# while True:
#     try:
#         data = pickle.load(readFile)
#         print(data)
#     except:
#         break
# readFile.close()

def adminData():
    fileData = open("adminLoginSystemData.pkl","rb")
    data =pickle.load(fileData)
    fileData.close() 
    return data                                   

#Quiz data initialization (run once to create the quiz data file)
# quiz_data = {
#     "python": [
#         {
#             "question": "Which of the following is a mutable data type?",
#             "options": ["list", "tuple", "string", "int"],
#             "answer": "list"
#         },
#         {
#             "question": "What is the output of: print(type({}))?",
#             "options": ["<class 'set'>", "<class 'dict'>", "<class 'tuple'>", "<class 'list'>"],
#             "answer": "<class 'dict'>"
#         },
#         {
#             "question": "Which operator is used for exponentiation?",
#             "options": ["^", "**", "//", "%%"],
#             "answer": "**"
#         },
#         {
#             "question": "What is the correct file extension for Python files?",
#             "options": [".p", ".py", ".python", ".pt"],
#             "answer": ".py"
#         },
#         {
#             "question": "Which keyword is used to create a function?",
#             "options": ["func", "define", "def", "function"],
#             "answer": "def"
#         },
#         {
#             "question": "What is the output of: print(10 // 3)?",
#             "options": ["3.33", "4", "3", "3.0"],
#             "answer": "3"
#         },
#         {
#             "question": "Which method converts a string to lowercase?",
#             "options": ["lower()", "down()", "small()", "strlower()"],
#             "answer": "lower()"
#         },
#         {
#             "question": "Which collection does NOT allow duplicate values?",
#             "options": ["list", "tuple", "set", "dictionary"],
#             "answer": "set"
#         },
#         {
#             "question": "What does the len() function return?",
#             "options": ["sum of digits", "size of memory", "number of items in object", "index position"],
#             "answer": "number of items in object"
#         },
#         {
#             "question": "Which loop is used when you know the number of iterations?",
#             "options": ["while", "for", "switch", "iterate"],
#             "answer": "for"
#         },
#         {
#             "question": "What is the output of: print(bool(''))?",
#             "options": ["True", "False", "None", "Error"],
#             "answer": "False"
#         },
#         {
#             "question": "Which keyword is used to handle exceptions?",
#             "options": ["try", "catch", "except", "error"],
#             "answer": "except"
#         },
#         {
#             "question": "Which of these is a correct way to define a list?",
#             "options": ["list()", "{}", "[]", "()"],
#             "answer": "[]"
#         },
#         {
#             "question": "Which of the following is NOT a Python data type?",
#             "options": ["dict", "list", "real", "tuple"],
#             "answer": "real"
#         },
#         {
#             "question": "What is the output of: print('a' * 3)?",
#             "options": ["aaa", "a3", "3a", "Error"],
#             "answer": "aaa"
#         },
#         {
#             "question": "What will print(type(3.14)) return?",
#             "options": ["<class 'float'>", "<class 'int'>", "<class 'double'>", "<class 'number'>"],
#             "answer": "<class 'float'>"
#         },
#         {
#             "question": "Which built-in function returns the largest value?",
#             "options": ["big()", "max()", "largest()", "upper()"],
#             "answer": "max()"
#         },
#         {
#             "question": "Which keyword is used to stop a loop?",
#             "options": ["stop", "exit", "quit", "break"],
#             "answer": "break"
#         },
#         {
#             "question": "What is the output of: print(2 == '2')?",
#             "options": ["True", "False", "None", "Error"],
#             "answer": "False"
#         },
#         {
#             "question": "Which is used for comments?",
#             "options": ["/* */", "#", "//", "<!-- -->"],
#             "answer": "#"
#         },
#         {
#             "question": "What is the output of: print(type(True))?",
#             "options": ["<class 'bool'>", "<class 'int'>", "<class 'string'>", "<class 'binary'>"],
#             "answer": "<class 'bool'>"
#         },
#         {
#             "question": "What does append() do?",
#                        "options": ["adds element at end", "adds element at start", "removes element", "sorts the list"],
#             "answer": "adds element at end"
#         },
#         {
#             "question": "Which method removes the last element of a list?",
#             "options": ["delete()", "pop()", "remove()", "cut()"],
#             "answer": "pop()"
#         },
#         {
#             "question": "Which keyword is used to create a class?",
#             "options": ["object", "def", "class", "create"],
#             "answer": "class"
#         },
#         {
#             "question": "What is the output of: print(5 > 10)?",
#             "options": ["True", "False", "None", "Error"],
#             "answer": "False"
#         },
#         {
#             "question": "Which of these is used to open a file?",
#             "options": ["open()", "file()", "read()", "scan()"],
#             "answer": "open()"
#         },
#         {
#             "question": "Which function converts a number to string?",
#             "options": ["toString()", "str()", "string()", "intToStr()"],
#             "answer": "str()"
#         },
#         {
#             "question": "What is the output of: print(None == 0)?",
#             "options": ["True", "False", "None", "Error"],
#             "answer": "False"
#         },
#         {
#             "question": "Which keyword creates an anonymous function?",
#             "options": ["lambda", "anon", "func", "def"],
#             "answer": "lambda"
#         },
#         {
#             "question": "What is the output of: print(len([1, 2, 3]))?",
#             "options": ["2", "3", "4", "Error"],
#             "answer": "3"
#         }
#     ],

#     "java": [
#         {
#             "question": "Which method is the entry point of Java programs?",
#             "options": ["start()", "run()", "main()", "init()"],
#             "answer": "main()"
#         },
#         {
#             "question": "Which keyword is used to inherit a class?",
#             "options": ["extends", "inherits", "super", "continue"],
#             "answer": "extends"
#         },
#         {
#             "question": "Which data type stores true/false?",
#             "options": ["int", "boolean", "byte", "flag"],
#             "answer": "boolean"
#         },
#         {
#             "question": "Which symbol is used for single-line comments?",
#             "options": ["#", "//", "/* */", "<!-- -->"],
#             "answer": "//"
#         },
#         {
#             "question": "What is the size of int in Java?",
#             "options": ["2 bytes", "4 bytes", "8 bytes", "depends on OS"],
#             "answer": "4 bytes"
#         },
#         {
#             "question": "Which keyword prevents inheritance?",
#             "options": ["final", "static", "sealed", "private"],
#             "answer": "final"
#         },
#         {
#             "question": "Which operator compares two values?",
#             "options": ["=", "==", ":=", "eq"],
#             "answer": "=="
#         },
#         {
#             "question": "Which memory area stores objects?",
#             "options": ["Stack", "Heap", "Register", "Source"],
#             "answer": "Heap"
#         },
#         {
#             "question": "Which package is imported automatically?",
#             "options": ["java.util", "java.io", "java.lang", "java.main"],
#             "answer": "java.lang"
#         },
#         {
#             "question": "Which of the following is NOT a primitive datatype?",
#             "options": ["float", "boolean", "String", "char"],
#             "answer": "String"
#         },
#         {
#             "question": "Which loop runs at least once?",
#             "options": ["for", "while", "do-while", "foreach"],
#             "answer": "do-while"
#         },
#         {
#             "question": "Which keyword is used to create an object?",
#             "options": ["create", "make", "new", "object"],
#             "answer": "new"
#         },
#         {
#             "question": "Which access modifier gives maximum restriction?",
#             "options": ["public", "private", "protected", "default"],
#             "answer": "private"
#         },
#         {
#             "question": "Which concept is Java based on?",
#             "options": ["Procedure-oriented", "Object-oriented", "Functional", "None"],
#             "answer": "Object-oriented"
#         },
#         {
#             "question": "Which operator is used for logical AND?",
#             "options": ["&", "&&", "and", "##"],
#             "answer": "&&"
#         },
#         {
#             "question": "Which class is the parent of all classes?",
#             "options": ["Object", "Main", "Base", "Root"],
#             "answer": "Object"
#         },
#         {
#             "question": "Which keyword refers to the current object?",
#             "options": ["self", "this", "me", "object"],
#             "answer": "this"
#         },
#         {
#             "question": "Which method is used to print output?",
#             "options": ["print()", "println()", "display()", "out()"],
#             "answer": "println()"
#         },
#         {
#             "question": "What is JVM?",
#             "options": ["Compiler", "Interpreter", "Virtual Machine", "Debugger"],
#             "answer": "Virtual Machine"
#         },
#         {
#             "question": "Which collection does NOT allow duplicates?",
#             "options": ["ArrayList", "Vector", "HashSet", "LinkedList"],
#             "answer": "HashSet"
#         },
#         {
#             "question": "Which method is called when an object is destroyed?",
#             "options": ["destroy()", "delete()", "finalize()", "remove()"],
#             "answer": "finalize()"
#         },
#         {
#             "question": "Which keyword defines a constant?",
#             "options": ["final", "const", "static", "immutable"],
#             "answer": "final"
#         },
#         {
#             "question": "Which loop is used to iterate arrays easily?",
#             "options": ["for-each", "while", "do-while", "repeat"],
#             "answer": "for-each"
#         },
#         {
#             "question": "What is the extension of Java bytecode?",
#             "options": [".class", ".java", ".jar", ".exe"],
#             "answer": ".class"
#         },
#         {
#             "question": "Which method compares strings?",
#             "options": ["equals()", "compare()", "match()", "same()"],
#             "answer": "equals()"
#         },
#         {
#             "question": "Which is used for exception handling?",
#             "options": ["try-catch", "run-catch", "while-catch", "throw-try"],
#             "answer": "try-catch"
#         },
#         {
#             "question": "Which operator increments value by 1?",
#             "options": ["++", "+=", "--", "increase()"],
#             "answer": "++"
#         },
#         {
#             "question": "Which of these is used to create threads?",
#             "options": ["Runnable", "Class", "Objects", "Static"],
#             "answer": "Runnable"
#         },
#         {
#             "question": "Which function stops execution immediately?",
#             "options": ["break", "stop", "return", "exit"],
#             "answer": "return"
#         },
#         {
#             "question": "Which collection stores key-value pairs?",
#             "options": ["List", "Set", "HashMap", "Array"],
#             "answer": "HashMap"
#         }
#     ],

#     "dbms": [
#         {
#             "question": "What does DBMS stand for?",
#             "options": ["Database Management System", "Data Management Software", "Data Backup Machine", "None"],
#             "answer": "Database Management System"
#         },
#         {
#             "question": "Which command retrieves data?",
#             "options": ["GET", "SELECT", "SHOW", "EXTRACT"],
#             "answer": "SELECT"
#         },
#         {
#             "question": "Which is a DDL command?",
#             "options": ["CREATE", "INSERT", "UPDATE", "DELETE"],
#             "answer": "CREATE"
#         },
#         {
#             "question": "Which key uniquely identifies a row?",
#             "options": ["Foreign key", "Candidate key", "Primary key", "Alternate key"],
#             "answer": "Primary key"
#         },
#         {
#             "question": "Which SQL clause sorts data?",
#             "options": ["ORDER BY", "SORT", "GROUP BY", "ARRANGE"],
#             "answer": "ORDER BY"
#         },
#         {
#             "question": "Which command removes all rows but keeps structure?",
#             "options": ["DROP", "DELETE", "TRUNCATE", "REMOVE"],
#             "answer": "TRUNCATE"
#         },
#         {
#             "question": "Foreign key refers to?",
#             "options": ["Primary key of same table", "Primary key of another table", "Any attribute", "None"],
#             "answer": "Primary key of another table"
#         },
#         {
#             "question": "Which normal form removes partial dependency?",
#             "options": ["1NF", "2NF", "3NF", "BCNF"],
#             "answer": "2NF"
#         },
#         {
#             "question": "Which normal form removes transitive dependency?",
#             "options": ["1NF", "2NF", "3NF", "BCNF"],
#             "answer": "3NF"
#         },
#         {
#             "question": "Which JOIN returns only matching rows?",
#             "options": ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL JOIN"],
#             "answer": "INNER JOIN"
#         },
#         {
#             "question": "What does SQL stand for?",
#             "options": ["Structured Query Language", "Simple Query Language", "Sequence Query Language", "None"],
#             "answer": "Structured Query Language"
#         },
#         {
#             "question": "Which command deletes table structure?",
#             "options": ["DELETE", "DROP", "TRUNCATE", "CLEAR"],
#             "answer": "DROP"
#         },
#         {
#             "question": "Which term means duplicate-free?",
#             "options": ["DISTINCT", "UNION", "GROUP", "SORT"],
#             "answer": "DISTINCT"
#         },
#         {
#             "question": "Which constraint ensures values cannot be NULL?",
#             "options": ["UNIQUE", "CHECK", "NOT NULL", "DEFAULT"],
#             "answer": "NOT NULL"
#         },
#         {
#             "question": "Which operator finds a pattern?",
#             "options": ["LIKE", "WHERE", "IN", "BETWEEN"],
#             "answer": "LIKE"
#         },
#         {
#             "question": "Which aggregate function counts rows?",
#             "options": ["SUM()", "COUNT()", "MAX()", "SIZE()"],
#             "answer": "COUNT()"
#         },
#         {
#             "question": "Which clause filters rows?",
#             "options": ["WHERE", "HAVING", "GROUP BY", "ORDER BY"],
#             "answer": "WHERE"
#         },
#         {
#             "question": "Which clause filters groups?",
#             "options": ["GROUP BY", "WHERE", "HAVING", "ORDER"],
#             "answer": "HAVING"
#         },
#         {
#             "question": "Which JOIN includes all rows from left table?",
#             "options": ["LEFT JOIN", "RIGHT JOIN", "FULL JOIN", "INNER JOIN"],
#             "answer": "LEFT JOIN"
#         },
#         {
#             "question": "What is a tuple?",
#             "options": ["Row", "Column", "Table", "Database"],
#             "answer": "Row"
#         },
#         {
#             "question": "What is schema?",
#             "options": ["Database structure", "Row name", "Column type", "User"],
#             "answer": "Database structure"
#         },
#         {
#             "question": "Which form removes multivalued attributes?",
#             "options": ["1NF", "2NF", "3NF", "BCNF"],
#             "answer": "1NF"
#         },
#         {
#             "question": "Which SQL keyword combines results?",
#             "options": ["JOIN", "UNION", "MERGE", "INTERSECT"],
#             "answer": "UNION"
#         },
#         {
#             "question": "Which constraint enforces uniqueness?",
#             "options": ["UNIQUE", "PRIMARY KEY", "CHECK", "FOREIGN KEY"],
#             "answer": "UNIQUE"
#         },
#         {
#             "question": "Which of these is a DML command?",
#             "options": ["INSERT", "CREATE", "DROP", "ALTER"],
#             "answer": "INSERT"
#         },
#         {
#             "question": "Which of these is a data model?",
#             "options": ["Relational", "Procedural", "Object-based", "Flowchart"],
#             "answer": "Relational"
#         },
#         {
#             "question": "Which schedules avoid conflicts?",
#             "options": ["Serial", "Parallel", "Strict", "Optimistic"],
#             "answer": "Serial"
#         },
#         {
#             "question": "Which operation selects specific columns?",
#             "options": ["Projection", "Selection", "Join", "Union"],
#             "answer": "Projection"
#         },
#         {
#             "question": "Which operation selects specific rows?",
#             "options": ["Projection", "Selection", "Join", "Group"],
#             "answer": "Selection"
#         },
#         {
#             "question": "Which anomaly is removed by normalization?",
#             "options": ["Insertion", "Deletion", "Update", "All"],
#             "answer": "All"
#         }
#     ]
# }
# with open("quizData.pkl","wb") as f:
#     pickle.dump(quiz_data,f)
#     print("Quiz data initialized successfully.")


def fetch_quiz_data():
    with open("quizData.pkl","rb") as f:
        data = pickle.load(f)
        return data
def modify_quiz_data(data):
    try:
        f = open("quizData.pkl","wb")
        pickle.dump(data,f)
        f.close()
        return True
    except:
        return False
    

# def scoreData():
#     try:
#         with open("scoreData.pkl","wb") as f:
#             pickle.dump({},f)
#         with open("scoreData.pkl","rb") as f:
#             data = pickle.load(f)
#             return data
#     except:
#         return {}



def fetch_score_data(en):
    try:
        with open("scoreData.pkl","rb") as f:
            # print("Fetching score data...")
            data = pickle.load(f)
            filter_data=[]
            for key,value in data.items():
                if key==en:
                    filter_data.append(value)
            return filter_data
    except:
        return []
def modify_score_data(data):
    scoreInstance= {
        data["enrollment_number"]:data
    }
    try:
        with open("scoreData.pkl","wb") as f:
            pickle.dump(scoreInstance,f)
        return True
    except:
        return False
