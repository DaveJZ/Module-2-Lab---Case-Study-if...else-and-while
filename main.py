# Name - David Zuniga
# File name - main.py
# Description - This app accepts student names and GPAs to check if they qualify for the Dean's List or Honor Roll.
print("Welcome to the Student Qualifications Checker, lets start with the first student's last name")
while True:
    last_name = input("Enter student's last name (or 'ZZZ' to quit): ")
    
    if last_name == 'ZZZ':
        break
        
    first_name = input("Enter student's first name: ")
    gpa_input = input("Enter student's GPA: ")
    
    gpa = float(gpa_input)
        
    if gpa >= 3.5:
        print(f"{first_name} {last_name} has made the Dean's List.")
    elif gpa >= 3.25:
        print(f"{first_name} {last_name} has made the Honor Roll.")
    else:
        print(f"{first_name} {last_name} did not make the Dean's List or Honor Roll.")
        
    print("---")