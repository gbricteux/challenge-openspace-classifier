# OpenSpace Organizer
[![forthebadge made-with-python](https://ForTheBadge.com/images/badges/made-with-python.svg)](https://www.python.org/)


## 🏢 Description

This project aims to create a Python script to assign people randomly to tables in an open space. The open space contains 6 tables of 4 seats.

![image](utils/open_space.jpg)

## 📦 Repo structure

```
.
├── utils/
|  ├── file_utils.py
│  ├── openspace.py
│  └── table.py
├── main.py
├── new_colleagues.txt
└── README.md
```

## 🛎️ Usage

1. Clone the repository to your local machine.

2. Write the names of the colleagues in the input file (new_colleagues.txt), one name per line.  
Example :
```
   John
   Marc
   Paul
   Sarah
```

3. To run the script, you can execute the `main.py` file from your command line:

```
   python main.py
```

4. The script reads your input file (new_colleagues.txt) that contains the names of the colleagues, and organizes your colleagues to random seat assignments. The resulting seating plan is displayed in your terminal and also saved to an "output.txt" file in json format in your root directory.  
The displayed organization in the terminal is as follows : Table *number* (*number_of_occupied_seats*/*number_of_seats*) : *names_of_the_occupants* :  
Here is an example :
```
   Openspace :
   Table 1 (2/4) : Guillermo John
   Table 2 (4/4) : Gunay Mahalakshmi Max Sarah 
   Table 3 (0/4) : 
   Table 4 (4/4) : Dan Gaetan Hussein Paul
   Table 5 (3/4) : Imad Jeong Marc
   Table 6 (1/4) : Anna
```

## ⏱️ Timeline

This project took two days for completion.

## 📌 Personal Situation
This project was done as part of the AI Boocamp at BeCode.org.

