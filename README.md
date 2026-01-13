# Student Management System

A Python-based CLI application to manage student records using JSON for data persistence.

## Features
* **Create:** Add new students with unique IDs.
* **Read:** View a formatted list of all students or search by name/ID.
* **Update:** Modify existing student details (Name, Age).
* **Delete:** Remove students from the system.
* **Persistence:** Data is automatically saved to `students.json`.

## File Structure
* `main.py`: The entry point and menu logic.
* `students.py`: Core logic for student data manipulation.
* `storage.py`: Handles file I/O (loading and saving JSON).
* `menu.py`: Contains the visual menu display.

## How to Run
1. Ensure you have Python 3.x installed.
2. Run `python main.py`.