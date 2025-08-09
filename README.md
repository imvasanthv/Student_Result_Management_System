# Student Result Management System (Python + MySQL)

## Overview
A console-based CRUD application to manage student academic records.  
Uses Python for logic and MySQL for storage.

## Features
- Add new students
- View all students
- Search by roll number
- Update marks
- Delete records
- Generate report cards

## Requirements
- Python 3.x
- MySQL Server
- mysql-connector-python (`pip install mysql-connector-python`)
- tabulate (`pip install tabulate`)

## Setup
1. Run `database_script.sql` in MySQL.
2. Update MySQL username/password in `student_result_system.py`.
3. Run the program:
```bash
python student_result_system.py
