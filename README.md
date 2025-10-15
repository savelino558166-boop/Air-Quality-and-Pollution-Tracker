# Project Title

Air Quality and Pollution Tracker

## Proponents

Siegfried Ellezer B. Avelino

### Project Overview

What this project does is to calculate and give a certain result whether your area is safe or polluted. This application can be used to those who have air quality measurement, but it is free for all who are willing to use it. The project was developed using Python, PyQt5 and Sqlite3.

### Features

- Calculate and Add, having the option to add the calculated air quality to the database

- View, view the table with the ability to update and delete.
    Note: In order to update a specific choice, you need to click the specific cell inside the assigned year once, then double click the year that it is assigned to.

- Search, ability to search the specific date and show the date


### Code Design and Structure

- Main.py - contains the main program, usually the base for the GUI

- Modules:
    * AirQualTrackerCalculator.py - contains the code for most of the calculations in the system. The math of how to get the Air Quality Index (AQI).
    * Calculate_Add.py - contains the code for the UI of adding and calculating.
    * View.py - the most complex one, since it has both the view, delete, and update feature.
    * Search - able to search for the specific day and the data with of that.

- data:
    * AirIndex.txt and AirQuality.db
    * I kept it clean by separting the functions, adding comments as barriers or where the certain thing end (eg: initialize, customize, etc)


## Screenshots

-------------------
The Main Interface When Running the App
![alt text](<App preview Screenshots Markdowns/md-Calculate.png>) [alt text](README.md)

- You have to enter datas into the specified tables in order to calculate your AirQuality

![alt text](<App preview Screenshots Markdowns/md-Adding_to_the_DB.png>) [alt text](README.md)

- You can store the data you've given after the calculations.
--------------

![alt text](<App preview Screenshots Markdowns/md-View.png>) [alt text](README.md)

- The second button in the application, you have to press the "Show Records" before you can delete and update,

    - Update, does what it does, select the table you want to update.
        to select one the items:
            First. Select on of the items inside the stated year.
            Second. after selecting one of the items, double click the year that
                    the item is located.

    - Delete, to delete the selected Item

![alt text](<App preview Screenshots Markdowns/md-Search.png>) [alt text](README.md)

- enter a specific day (Year, Month, Day) to see the list of data that have been entered into the data base.

# How to run the Program

-- so far, I only know how VS Code works so you have to drag and drop the file to VS Code (or find the file) to run the system.

1. Make sure to install Python 3.13.0

2. install the neccesary items:
python3 -m venv venv
source venv/bin/activate
pip install PyQt5
pip3 install PyQt5

Note:

    pip3 install --upgrade pip 
    if it need be


    cd /Users/yourusername/Documents/myproject
    if there's a problem, then follow the step 2 again.



To run the code:
Press the play button while on the 'Main.py'

or 

python Main.py

python3 Main.py
