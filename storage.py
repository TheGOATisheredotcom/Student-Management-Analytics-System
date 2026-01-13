import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_n =  os.path.join(BASE_DIR, "students.json")

def load_file():
    try:
         with open(file_n, 'r') as file:
             return json.load(file)
         
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_file(students):
    try:
        with open(file_n, 'w') as file:
            json.dump(students, file, indent=4)
            
    except Exception as e:
        print(f"Error saving data: {e}")
