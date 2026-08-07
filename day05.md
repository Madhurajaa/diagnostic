# Day 5 Journal

## 1. What did you learn today?

Today I learned about refactoring and why it is important in software development. I understood that refactoring means improving the structure of existing code without changing what the program does.

I learned more about functions, parameters, arguments, return values, scope, and docstrings. I also understood the difference between returning a value and printing it, and why returning values makes functions more reusable.

The main concept I learned today was using functions as values and creating lookup tables. Instead of writing many if-elif conditions, we can store functions inside a dictionary and make the code cleaner and easier to extend.

I also learned about modules and how separating logic into different files makes projects easier to manage.

---

## 2. What was challenging?

The most challenging part was refactoring the Unit Converter because I had to change the internal structure while making sure the output and behavior remained the same.

Understanding how the lookup table works and connecting menu choices with functions took some time.

In the File Organizer task, the challenging part was handling file operations safely. Implementing dry-run mode helped me understand why we should preview changes before modifying actual files.

---

## 3. What did you complete today?

Today I completed the Unit Converter refactoring and the File Organizer project.

For the Unit Converter:
- Refactored the code using a lookup table.
- Reduced repeated if-elif conditions.
- Handled temperature conversion using the same structure as other conversions.
- Tested different conversion options and invalid inputs.

For the File Organizer:
- Created a program to scan files in a directory.
- Identified file extensions and grouped files accordingly.
- Created folders based on extensions and moved files into them.
- Added dry-run mode to preview changes without moving files.
- Handled files without extensions.
- Split the project into two modules:
  - `organizer.py` for the main logic
  - `main.py` for running the program

I also practiced using Git branches, commits, and pull requests.

---

## 4. What did the refactor make easier that was hard before?

Before refactoring, adding a new conversion required adding more conditions, which made the code longer and harder to maintain.

After using the lookup table approach, adding a new conversion became much easier because I only need to create a function and add it to the dictionary.

This made the code cleaner, easier to understand, and easier to modify in the future.

---

## 5. How did you handle temperature?

I handled temperature conversion using the same lookup table structure instead of creating separate special logic.

I created separate conversion functions for temperature and added them to the same dictionary as other conversions. This kept the code organized and consistent.

---

## Key Learning

Today I understood that writing code is not only about making it work. Good code should also be clean, reusable, easy to test, and easy for other developers to understand.