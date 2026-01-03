🧮 Python Menu-Driven Calculator & Module Reload Demo
This repository contains two small Python programs created for learning purposes:
A menu-driven calculator using functions and modules
A module reload example using importlib.reload()
Both projects are useful for understanding functions, modules, imports, loops, and user input in Python.
📌 Project 1: Menu-Driven Calculator
This program performs basic mathematical operations using a menu system.
✅ Features
Addition
Subtraction
Multiplication
Division
Modulo Division
Floor Division
Exponentiation
Exit option
📂 Files Used
aotex1.py → contains all arithmetic functions
menuex.py → displays the menu
main.py → main program that runs the menu and calls functions
🧠 How It Works
The program displays a menu.
User selects an option (1–8).
Based on the choice, the corresponding function is executed.
The program runs continuously until the user selects Exit.
🧪 Sample Menu Output
Copy code

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulo Division
6. Floor Division
7. Exponentiation
8. Exit
▶️ Run the Program
Copy code
Bash
python main.py
📌 Project 2: Module Reload (Live Data Update)
This program demonstrates how Python can reload a module at runtime.
✅ Features
Displays share name and value
Pauses execution using time.sleep()
Reloads module using importlib.reload()
Shows updated data without restarting the program
📂 Files Used
reload1.py → contains shareinfo() function
main.py → imports and reloads the module
