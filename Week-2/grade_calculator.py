"""
Project: Student Grade Calculator
Developer Arena - week 2

This program accepts a student's name and marks,calculate the grade and display an encouraging message."""

def CalculateGrade(marks):
    if marks>=90:
        return "A"
    elif marks>=80:
        return "B"
    elif marks>=70:
        return "C"
    elif marks>=60:
        return "D"
    else:
        return "F"

def getMessage(grade):
    """ Return an encouraging message for each grade """
    messages = {
        "A" : "Excellent Outstanding Performance!",
        "B" : "Very Good! keep it up!",
        "C" : "Good Effort! You can do better!",
        "D" : "Keep Practising! you are improving!",
        "F" : "Don't give up! Learn and try again!"
    }
    return messages[grade]

def getValidMarks():
    """ Accept Marks only within the range of 0 to 100."""
    while True:
        try:
            marks = float(input("Enter marks(0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Invalid marks! Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a numeric value.")

def displayResult(name , marks):
    grade = CalculateGrade(marks)
    message = getMessage(grade)

    print("==============Student Result========================")
    print(f"Student Name: {name}")
    print(f"Marks: {marks:g}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")


def main():
    name = input("Enter Student Name: ").strip()
    while not name:
        print("Name cannot be empty, please try again!")
        name = input("Enter Student Name: ").strip()
    marks = getValidMarks()
    displayResult(name, marks)

main()


        