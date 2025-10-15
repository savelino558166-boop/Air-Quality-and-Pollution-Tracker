from PyQt5.QtCore import Qt
from AirQualTrackerCalculator import update
from collections import defaultdict
from PyQt5.QtGui import QColor, QBrush
from PyQt5.QtWidgets import (
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
    QTableWidget,
    QTableWidgetItem
)
import sqlite3

conn = sqlite3.connect("AirQuality.db")
editing_id: int | None = None



color_map = {
    "Good": QColor("green"),
    "Moderate": QColor("yellow"),
    "USG": QColor(255, 165, 0),
    "Unhealthy": QColor("red"),
    "VeryUnhealthy": QColor("magenta"),
    "Hazardous": QColor(139, 0, 0)
}

class ViewTable(QWidget):
    def __init__(self):
        super().__init__()
        layout = QHBoxLayout()
        DetailViewer = QVBoxLayout()
        Buttonslayout = QHBoxLayout()
        ViewerWidget = QWidget()
        self.updated = None
        
        
        # --- Initialization ---
        self.outerTable = QTableWidget(1,2)
        self.outerTable.setHorizontalHeaderLabels(["Year","Records"])
        self.outerTable.horizontalHeader().hasAutoScroll()
        self.outerTable.horizontalHeader().setStretchLastSection(True)
        
        
        self.outerTable.resizeColumnsToContents()
        self.outerTable.resizeRowsToContents()
            # -- Detail Viewer --
        self.Date = QLineEdit()
        self.Pollutants = QComboBox()
        self.Pollutants.addItems(["Select Pollutant","O3", "PM2.5", "PM10", "CO", "SO2", "NO2"])
        Updatable_Loc_lbl = QLabel("Location:")
        self.Updatable_Loc = QLineEdit()
        Updatable_GasAmount_lbl = QLabel("Pollutant Amount:")
        self.Updatable_GasAmount = QLineEdit()
        AirIndex_lbl = QLabel("Air Quality Index (AQI):")
        self.AirIndex = QLineEdit()
        AirStatus_lbl = QLabel("Status:")
        self.AirStatus = QLineEdit()   
        self.Update_btn = QPushButton("Update Record")
        self.Delete_btn = QPushButton("Delete Record")
        self.Show_btn = QPushButton("Show Records")
        
            # -- Customize Widgets --
            
        self.outerTable.setStyleSheet("background-color: #ffffff;")
        
        self.Date.setReadOnly(True)
        self.Pollutants.setStyleSheet("QComboBox {background-color: #ffffff;} QComboBox::hover {background-color: #deddd9;}")
        Updatable_GasAmount_lbl.setStyleSheet("font-weight: bold;")
        Updatable_Loc_lbl.setStyleSheet("font-weight: bold;")
        AirIndex_lbl.setStyleSheet("font-weight: bold;")
        AirStatus_lbl.setStyleSheet("font-weight: bold;")
        self.Updatable_Loc.setStyleSheet("background-color: #ffffff;")
        self.Updatable_GasAmount.setStyleSheet("background-color: #ffffff;")
        self.AirIndex.setStyleSheet("background-color: #ffffff;")
        self.AirIndex.setReadOnly(True)
        self.AirStatus.setStyleSheet("background-color: #ffffff;")
        self.AirStatus.setReadOnly(True)
        self.Update_btn.setCursor(Qt.PointingHandCursor)
        self.Update_btn.setFixedSize(120, 30)
        self.Update_btn.setStyleSheet("""QPushButton {background-color: #fcfcfa; color: black; font-weight: bold; padding: 5px; border-radius: 4px;}
        QPushButton:hover {
            background-color: #9cbcdb;
            }
        QPushButton:pressed {
            background-color: #7aa0cf;
            }""")
        
        self.Delete_btn.setCursor(Qt.PointingHandCursor)
        self.Delete_btn.setFixedSize(120, 30)
        self.Delete_btn.setStyleSheet("""QPushButton {background-color: #fcfcfa; color: black; font-weight: bold; padding: 5px; border-radius: 4px;}
        QPushButton:hover {
            background-color: #9cbcdb;
            }
        QPushButton:pressed {
            background-color: #7aa0cf;
            }""")
        self.Show_btn.setCursor(Qt.PointingHandCursor)
        self.Show_btn.setFixedSize(120, 30)
        self.Show_btn.setStyleSheet("""QPushButton {background-color: #fcfcfa; color: black; font-weight: bold; padding: 5px; border-radius: 4px;}
        QPushButton:hover {
            background-color: #9cbcdb;
            }
        QPushButton:pressed {
            background-color: #7aa0cf;
            }""")
        # --- add widgets ---
        Buttonslayout.addWidget(self.Update_btn)
        Buttonslayout.addWidget(self.Show_btn)
        Buttonslayout.addWidget(self.Delete_btn)
        
        DetailViewer.addWidget(self.Date)
        DetailViewer.addWidget(self.Pollutants)
        DetailViewer.addWidget(Updatable_GasAmount_lbl)
        DetailViewer.addWidget(self.Updatable_GasAmount)
        DetailViewer.addWidget(Updatable_Loc_lbl)
        DetailViewer.addWidget(self.Updatable_Loc)
        DetailViewer.addWidget(AirIndex_lbl)
        DetailViewer.addWidget(self.AirIndex)
        DetailViewer.addWidget(AirStatus_lbl)
        DetailViewer.addWidget(self.AirStatus)
        DetailViewer.addLayout(Buttonslayout)
      
        ViewerWidget.setLayout(DetailViewer)
        
        ViewerWidget.setStyleSheet("background-color: #ebdea4;")
        ViewerWidget.resize(300,50)
        
        layout.addWidget(self.outerTable)
        layout.addWidget(ViewerWidget)
        
        self.setLayout(layout)
        
        #-- Connect Signals ---
        self.Update_btn.clicked.connect(self.Update_Record)
        self.Delete_btn.clicked.connect(self.Delete_Record)
        self.Show_btn.clicked.connect(self.Load_Records)
        self.outerTable.cellDoubleClicked.connect(self.DoubleClicked_cellSelected)
    
    # Functions
    def Load_Records(self):
        
        # -- for reloading the table ---
        self.outerTable.clear()
        self.outerTable.setRowCount(0)
        self.outerTable.setColumnCount(2)
        self.outerTable.setHorizontalHeaderLabels(["Year","Records"])
        
        stmt = "SELECT * FROM AirTrackerDB"
        rows = conn.execute(stmt).fetchall()
        
        data_by_year = defaultdict(list)
        for row in rows:
            year = row[1].split("-")[0]
            data_by_year[year].append(row)
        
        for i, (year, records) in enumerate (data_by_year.items()):
            self.outerTable.insertRow(i)
            self.outerTable.setItem(i, 0, QTableWidgetItem(year))
            self.inner_table = QTableWidget(len(records), 6)
            self.inner_table.setHorizontalHeaderLabels(["Date","Status","Pollutant","AQI","Location","ID"])
            self.inner_table.horizontalHeader().hasAutoScroll()
            self.inner_table.horizontalHeader().setStretchLastSection(True)
            self.inner_table.setStyleSheet("background-color: #fafcfc;")
            
            for j, record in enumerate(records):
                id_, date, pollutant, aqi, status, location = record

                self.inner_table.setItem(j, 0, QTableWidgetItem(date))
                self.inner_table.setItem(j, 1, QTableWidgetItem(status))
                self.inner_table.setItem(j, 2, QTableWidgetItem(pollutant))
                self.inner_table.setItem(j, 3, QTableWidgetItem(str(aqi)))
                self.inner_table.setItem(j, 4, QTableWidgetItem(location))
                self.inner_table.setItem(j, 5, QTableWidgetItem(id_))
                
                if status in color_map:
                    brush = QBrush(color_map[status])
                    for k in range(5):
                        self.inner_table.item(j, k).setBackground(brush)

                            
            self.outerTable.setCellWidget(i, 1, self.inner_table)
            self.outerTable.resizeColumnsToContents()
            self.outerTable.resizeRowsToContents()
        
        
    
    def DoubleClicked_cellSelected(self, row,column):  
        inner_table = self.outerTable.cellWidget(row, 1)   # like initialize
        
        if inner_table:                                    
            selected_row = inner_table.currentRow()        # after initializing, calling the inner_table to get the row
            
            if selected_row >= 0:
                record_id = inner_table.item(selected_row, 5)  
                if record_id:
                    global editing_id
                    
                    get_stmt ="""
                    SELECT id FROM AirTrackerDB
                    """
                    gotten_id = conn.execute(get_stmt).fetchall()
                    
                    editing_id = gotten_id[0][0]               # getting the id of the selected record
                    print(editing_id)
                # giving the QLineEdit the values from the selected cell
                self.Date.setText(inner_table.item(selected_row, 0).text())
                self.Pollutants.setCurrentText(inner_table.item(selected_row, 2).text())
                self.Updatable_Loc.setText(inner_table.item(selected_row, 4).text())
                self.AirIndex.setText(inner_table.item(selected_row, 3).text())
                self.AirStatus.setText(inner_table.item(selected_row, 1).text())
        
    def Update_Record(self):    # doesn't work
        SelectedDateTime = self.Date.text()
        SplitDateTime = SelectedDateTime.strip().split("-")
        SelectedElement = self.Pollutants.currentIndex()-1
        NewGasAmount = self.Updatable_GasAmount.text()
        NewLocation = self.Updatable_Loc.text()
        
           
        if NewGasAmount == "":
            self.Updatable_GasAmount.setText("No Gas Amount Yet")
            return
        
        if SelectedElement <5 and SelectedElement>(-1):
            self.updated = update(year = int(SplitDateTime[0]), month = int(SplitDateTime[1]), day = int(SplitDateTime[2]), gas_amount = float(NewGasAmount), newElement = SelectedElement, location = NewLocation)
            
            if not self.updated :                                   # Will run when no there's no value inside the 'updated'
                self.Date.setText("Select and update first")
            
            if self.updated:
                                       
                stmt = """
                CREATE TABLE IF NOT EXISTS AirTrackerDB(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT '',
                Pollutants TEXT NOT NULL,
                output_AirQuality INTEGER NOT NULL,
                output_Status TEXT NOT NULL,
                inpt_LocData TEXT NOT NULL
                )
                """
        
                conn.execute(stmt)
                conn.commit()
        
                update_stmt = """
                UPDATE AirTrackerDB 
                SET created_at=?, Pollutants=?, output_AirQuality=?, output_Status=?, inpt_LocData=? 
                WHERE id=?
                """
        
                if editing_id:
                    conn.execute(update_stmt, (self.updated.get('DateTime'), 
                                               self.updated.get('Pollutant'), 
                                               self.updated.get('index'), 
                                               self.updated.get('status'), 
                                               self.updated.get('Location'), 
                                               editing_id))
        
                conn.commit()
            
        
            
        self.Date.clear()
        self.Pollutants.setCurrentIndex(0)
        self.Updatable_GasAmount.clear()
        self.Updatable_Loc.clear()
        self.AirIndex.clear()
        self.AirStatus.clear()
        self.Load_Records()

        
    def Delete_Record(self):
        selected_outer_row = self.outerTable.currentRow()
        
       
        if selected_outer_row <0:
            return None
        
        inner_table = self.outerTable.cellWidget(selected_outer_row,1)
            
            
        if inner_table:
            selected_inner_row = inner_table.currentRow()
            
            if selected_inner_row <0:
                return
            
            id_item = inner_table.item(selected_inner_row, 5)
            
            if id_item:
                record_id = int(id_item.text())
            
                stmt = """
                DELETE FROM AirTrackerDB WHERE id=?
                """
            
                conn.execute(stmt, (record_id,))
                conn.commit()
                
                self.Load_Records()
                
                updt_to_text = """
                SELECT * FROM AirTrackerDB 
                """
                
                rows = conn.execute(updt_to_text).fetchall()
                
                with open ("AirIndex.txt", "w") as f:
                    f.write("")
                    
                with open ("AirIndex.txt", "a") as f:
                    for row in rows:
                        id_, created_at, pollutant, aqi, status, location = row
                        f.write(f"{created_at}#{pollutant}#{aqi}#{status}#{location}\n")
            