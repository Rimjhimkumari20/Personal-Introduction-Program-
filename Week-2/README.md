# Student Grade Calculator

## Project Overview

The Student Grade Calculator is a Python-based project developed as part of The Developers Arena - Week 2 task.

The main objective of this project is to calculate a student's grade based on their marks and display an encouraging message.

The program accepts the student's name and marks, validates the input, calculates the grade, and displays the final result.

## Grading System

| Marks | Grade |
| 90-100 | A |
| 80-89 | B |
| 70-79 | C |
| 60-69 | D |
| 0-59 | F |

## Features

- Accepts student name and marks.
- Calculates grades automatically.
- Displays encouraging messages for each grade.
- Validates marks between 0 and 100.
- Handles invalid and non-numeric inputs.
- Uses functions for reusable code.
- Uses loops and conditional statements.

## Technologies Used

- Python 3
- VS Code
- Git and GitHub

## Project Structure

```text
Week-2
|-- grade_calculator.py
|-- README.md
|-- test_cases.txt
|-- screenshots/
    |-- valid_input.png
    |-- invalid_input.png
```

## Setup Instructions

1. Install Python 3 on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python grade_calculator.py
```

## Functions Used

- `calculateGrade()`: Determines the grade according to marks.
- `getMessage()`: Returns an encouraging message.
- `getValidMarks()`: Validates user input using a while loop and exception handling.
- `displayResult()`: Displays the student's result.
- `main()`: Controls the overall program execution.

## Input Validation

The program accepts marks only between 0 and 100.

If the user enters an invalid value, the program displays an error message and asks for input again.

## Testing

The program is tested with different marks, including grade boundaries, invalid values, and non-numeric inputs.

Detailed test cases are available in `test_cases.txt`.

## Screenshots

Screenshots demonstrating valid and invalid inputs are available in the `screenshots` folder.

## Conclusion

This project demonstrates the practical use of Python conditional statements, loops, functions, and exception handling.

It helped in understanding decision-making, input validation, and writing clean and organised Python code.

---
**Developed as part of The Developers Arena - Week 2**