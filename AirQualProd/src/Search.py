from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
    QTableWidgetItem
)

import sqlite3

conn = sqlite3.connect("AirQuality.db")



class SearchWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QHBoxLayout()
        SearchWidget = QWidget()
        SearchLayout = QVBoxLayout()
        ButtonLayout = QHBoxLayout()
        OutputWidget = QWidget()
        OutputLayout = QVBoxLayout()
        
        
        # --- Initialization ---
        YearLbl = QLabel("Year:")
        self.YearInput = QLineEdit()
        MonthLbl = QLabel("Month:")
        self.MonthInput = QLineEdit()
        DayLbl = QLabel("Day:")
        self.DayInput = QLineEdit()
        self.Search_btn = QPushButton("Search Record")
        self.Clear_btn = QPushButton("Clear")
        
        self.DayOutput = QLineEdit()
        self.StatusOutput = QLineEdit()
        self.PollutantOutput = QLineEdit()
        self.AirIndexOutput = QLineEdit()
        self.LocationOutput = QLineEdit()
        DayOutput_lbl = QLabel("Day:")
        StatusOutput_lbl = QLabel("Status:")
        PollutantOutput_lbl = QLabel("Pollutant:")
        AirIndexOutput_lbl = QLabel("Air Quality Index (AQI):")
        LocationOutput_lbl = QLabel("Location:")
        
        self.SearchResult = QTableWidget(0,5)
        self.SearchResult.setHorizontalHeaderLabels(["Day","Status","Pollutant","AQI","Location"])
        self.SearchResult.horizontalHeader().hasAutoScroll()
        self.SearchResult.horizontalHeader().setStretchLastSection(True)


        # -- customize widgets ---
        YearLbl.setStyleSheet("font-weight: bold;")
        self.YearInput.setStyleSheet("background-color: #ffffff;")
        MonthLbl.setStyleSheet("font-weight: bold;")
        self.MonthInput.setStyleSheet("background-color: #ffffff;")
        DayLbl.setStyleSheet("font-weight: bold;")
        self.DayInput.setStyleSheet("background-color: #ffffff;")
        
        DayOutput_lbl.setStyleSheet("font-weight: bold;")
        self.DayOutput.setReadOnly(True)
        self.DayOutput.setStyleSheet("background-color: #f0f0f0;")
        StatusOutput_lbl.setStyleSheet("font-weight: bold;")
        self.StatusOutput.setReadOnly(True)
        self.StatusOutput.setStyleSheet("background-color: #f0f0f0;")
        PollutantOutput_lbl.setStyleSheet("font-weight: bold;")
        self.PollutantOutput.setReadOnly(True)
        self.PollutantOutput.setStyleSheet("background-color: #f0f0f0;")
        AirIndexOutput_lbl.setStyleSheet("font-weight: bold;")
        self.AirIndexOutput.setReadOnly(True)
        self.AirIndexOutput.setStyleSheet("background-color: #f0f0f0;")
        LocationOutput_lbl.setStyleSheet("font-weight: bold;")
        self.LocationOutput.setReadOnly(True)
        self.LocationOutput.setStyleSheet("background-color: #f0f0f0;")
        
        self.Search_btn.setCursor(Qt.PointingHandCursor)
        self.Search_btn.setFixedSize(120, 30)
        self.Search_btn.setStyleSheet("""QPushButton {background-color: #fcfcfa; color: black; font-weight: bold; padding: 5px; border-radius: 4px;}
        QPushButton:hover {
            background-color: #9cbcdb;
            }
        QPushButton:pressed {
            background-color: #7aa0cf;
            }""")
        self.Clear_btn.setCursor(Qt.PointingHandCursor)
        self.Clear_btn.setFixedSize(120, 30)
        self.Clear_btn.setStyleSheet("""QPushButton {background-color: #fcfcfa; color: black; font-weight: bold; padding: 5px; border-radius: 4px;}
        QPushButton:hover {
            background-color: #9cbcdb;
            }
        QPushButton:pressed {
            background-color: #7aa0cf;
            }""")
        
        
        self.SearchResult.setStyleSheet("background-color: #fcfcfa")
        
        # --- add widgets to layout ---
            #Search Layout
        SearchLayout.addWidget(YearLbl)
        SearchLayout.addWidget(self.YearInput)
        SearchLayout.addWidget(MonthLbl)
        SearchLayout.addWidget(self.MonthInput)
        SearchLayout.addWidget(DayLbl)
        SearchLayout.addWidget(self.DayInput)
        
        ButtonLayout.addWidget(self.Search_btn)
        ButtonLayout.addWidget(self.Clear_btn)
        SearchLayout.addLayout(ButtonLayout,2)
        
        SearchWidget.setLayout(SearchLayout)
        
            #Output Layout
        OutputLayout.addWidget(self.SearchResult)
        OutputLayout.addWidget(DayOutput_lbl)
        OutputLayout.addWidget(self.DayOutput)
        OutputLayout.addWidget(StatusOutput_lbl)
        OutputLayout.addWidget(self.StatusOutput)
        OutputLayout.addWidget(PollutantOutput_lbl)
        OutputLayout.addWidget(self.PollutantOutput)
        OutputLayout.addWidget(AirIndexOutput_lbl)
        OutputLayout.addWidget(self.AirIndexOutput)
        OutputLayout.addWidget(LocationOutput_lbl)
        OutputLayout.addWidget(self.LocationOutput)
        
        OutputWidget.setLayout(OutputLayout)
        OutputWidget.setStyleSheet("background-color: #d1c799")
        
        layout.addWidget(SearchWidget)
        layout.addWidget(OutputWidget)
        self.setLayout(layout)
        
        #Buttons 
        self.Search_btn.clicked.connect(self.Search)
        self.Clear_btn.clicked.connect(self.Clear)
        self.SearchResult.cellDoubleClicked.connect(self.DoubleClicked_cellSelected)
        
        
    #Functions    
    def Search(self):
        self.SearchResult.clear()
        InputYear = self.YearInput.text()
        InputMonth = self.MonthInput.text()
        InputDay = self.DayInput.text()
        
        stmt = """
        SELECT * FROM AirTrackerDB
        """
        
        rows = conn.execute(stmt).fetchall()
        
        self.SearchResult.setRowCount(len(rows))
        
        if InputYear == "" or InputMonth == "" or InputDay == "":
            self.YearInput.setText("Please complete the form")

        else:
            self.SearchResult.setHorizontalHeaderLabels(["Day","Status","Pollutant","AQI","Location"])
            for r, row in enumerate(rows):
                id_, day, pollutant, AirIndex, status, loc = row
                dayParts = day.strip().split("-")
             
                if int(dayParts[0]) == int(InputYear) and int(dayParts[1]) == int(InputMonth) and int(dayParts[2]) == int(InputDay):
                    self.SearchResult.setItem(r, 0, QTableWidgetItem(str(dayParts[2])))
                    self.SearchResult.setItem(r, 1, QTableWidgetItem(status))
                    self.SearchResult.setItem(r, 2, QTableWidgetItem(pollutant))
                    self.SearchResult.setItem(r, 3, QTableWidgetItem(str(AirIndex)))
                    self.SearchResult.setItem(r, 4, QTableWidgetItem(loc))

                else:
                    self.YearInput.setText("Record not found")
        
        
        
    def Clear(self):
        self.YearInput.clear()
        self.MonthInput.clear()
        self.DayInput.clear()
        self.DayOutput.clear()
        self.StatusOutput.clear()
        self.PollutantOutput.clear()
        self.AirIndexOutput.clear()
        self.LocationOutput.clear()
        self.SearchResult.clearContents()
        
        
    def DoubleClicked_cellSelected(self, _col): 
        selected_row = self.SearchResult.currentRow()
        self.DayOutput.setText(self.SearchResult.item(selected_row, 0).text())
        self.StatusOutput.setText(self.SearchResult.item(selected_row, 1).text())
        self.PollutantOutput.setText(self.SearchResult.item(selected_row, 2).text())
        self.AirIndexOutput.setText(self.SearchResult.item(selected_row, 3).text())
        self.LocationOutput.setText(self.SearchResult.item(selected_row, 4).text())