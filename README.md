# library-inventory-manager-anshikakalhans
# Library Inventory Manager

A mini-project built using Python, following Object-Oriented Programming, JSON persistence, and a menu-driven CLI.
This project simulates a simple library system that helps track books, update status, search entries, and manage the catalog persistently.

Project Overview

This Library Inventory Manager allows users to:

Add new books

Issue and return books

Search books by title or ISBN 

View all books

Save and load data from a JSON file

Run everything using a clean command-line interface

Project Structure 

LIBRARY-INVENTORY-MANAGER/
│
├── cli/
│   ├── main.py               # Menu-driven CLI
│
├── library_manager/
│   ├── __init__.py
│   ├── book.py               # Book class (Task 1)
│   ├── inventory.py          # Inventory Manager class (Task 2)
│
├── catalog.json              # Persistent book storage (Task 3)
├── requirements.txt
├── .gitignore
├── README.md

Features

Book Class 

Methods:

issue()

return_book()

is_available()

to_dict()

___str___()

Inventory Manager

Inside inventory.py:

add_book()

search_by_title()

search_by_isbn()

display_all()

JSON functions: load & save


JSON File Handling

Persistent storage in catalog.json

Auto-loads on startup

Handles missing/corrupted file using try-except

CLI Interface

main.py provides:

1. Add Book
   
3. Issue Book
   
5. Return Book
   
7. Search Book
   
9. View All Books
    
11. Exit

Exception Handling & Logging: 

Handle file errors

Handled input errors

Logging integrated(INFO,ERROR)

Requirements Used:

json

pathlib

logging

Usage:

1. Run the program:
   
   python cli/main.py

3. Use the menu to:
   
   Add a book

   Issue/Return a book

   Search by title/ISBN

   View all books

5. All changes are saved automatically to catalog.json.

Screenshots:
Folder Structure

<img width="223" height="229" alt="files and folders" src="https://github.com/user-attachments/assets/239e32b2-ee9a-45d1-98e4-cb23d0200c1a" />


Executing Program:

<img width="689" height="163" alt="cli" src="https://github.com/user-attachments/assets/7b5a2f04-9d32-46e6-bd27-7f106c93cc7c" />


Add Book:

<img width="682" height="89" alt="add" src="https://github.com/user-attachments/assets/2205295b-159f-49ab-a763-25a4b247a3b1" />


Issue Book:

<img width="679" height="59" alt="issue" src="https://github.com/user-attachments/assets/ad3ec1c1-553b-4c9b-82d4-9d6dbf2c296b" />


Return Book:

<img width="676" height="58" alt="return" src="https://github.com/user-attachments/assets/784ac407-1eba-498e-ade7-428f9120e544" />


View Book:

<img width="337" height="50" alt="view" src="https://github.com/user-attachments/assets/2197167e-d92d-42c2-9d0d-fb208641b283" />


catalog.json

<img width="286" height="231" alt="catalog json" src="https://github.com/user-attachments/assets/9c13f0b1-682b-4e29-83a3-adca18443f0c" />







 


