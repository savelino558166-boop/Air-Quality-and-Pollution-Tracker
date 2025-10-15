from PyQt5.QtCore import Qt
from AirQualTrackerCalculator import create
from PyQt5.QtWidgets import (
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QComboBox,
    QTextEdit,

)
import sqlite3

conn = sqlite3.connect("AirQuality.db")

  
  
class Cal_Add_Widget(QWidget):
    def __init__(self):
        super().__init__()
        self.last_result = None
        layout = QVBoxLayout()
        
        
        #---Add Tab---
            #--- Input Data ---
        self.Pollutants = QComboBox()
        self.Pollutants.addItems(["Select Pollutant","O3", "PM2.5", "PM10", "CO", "SO2", "NO2"])
        AirDatalbl = QLabel("Air Quality Index (AQI):")
        self.inpt_AirData = QLineEdit()
        LocDatalbl = QLabel("Location:")
        self.inpt_LocData = QLineEdit()
        self.Calculate_btn = QPushButton("Calculate AQI")
        self.AddButton = QPushButton("Add Record")
        
            #--- Output Data ---
        Statuslbl = QLabel("Status:")
        self.output_Status = QLineEdit()
        AirQualityResult = QLabel("Air Quality:")
        self.output_AirQuality = QLineEdit()
        HealthEffect = QLabel("Health Effect:")
        self.output_HealthEffect = QTextEdit()
        
        self.output_Status.setReadOnly(True)
        self.output_AirQuality.setReadOnly(True)
        self.output_HealthEffect.setReadOnly(True)
        
        # -- customize widgets ---
        self.Pollutants.setStyleSheet("QComboBox {background-color: #ffffff;} QComboBox::hover {background-color: #deddd9;}")
        AirDatalbl.setStyleSheet("font-weight: bold;")
        self.inpt_AirData.setStyleSheet("background-color: #ffffff;")
        LocDatalbl.setStyleSheet("font-weight: bold;")
        self.inpt_LocData.setStyleSheet("background-color: #ffffff;")
        self.Calculate_btn.setCursor(Qt.PointingHandCursor)
        self.Calculate_btn.setFixedSize(120, 30)
        self.Calculate_btn.setStyleSheet("""QPushButton {background-color: #fcfcfa; color: black; font-weight: bold; padding: 5px; border-radius: 4px;}
        QPushButton:hover {
            background-color: #9cbcdb;
            }
        QPushButton:pressed {
            background-color: #7aa0cf;
            }""")
        self.AddButton.setCursor(Qt.PointingHandCursor)
        self.AddButton.setFixedSize(120, 30)
        self.AddButton.setStyleSheet("""QPushButton {background-color: #fcfcfa; color: black; font-weight: bold; padding: 5px; border-radius: 4px;}
        QPushButton:hover {
            background-color: #9cbcdb;
            }
        QPushButton:pressed {
            background-color: #7aa0cf;
            }""")
        self.output_Status.setStyleSheet("background-color: #f0f0f0;")
        self.output_AirQuality.setStyleSheet("background-color: #f0f0f0;")
        self.output_HealthEffect.setStyleSheet("background-color: #f0f0f0;")
        
        # -- add widgets to layout ---
        layout.addWidget(self.Pollutants)
        layout.addWidget(AirDatalbl)
        layout.addWidget(self.inpt_AirData)
        layout.addWidget(LocDatalbl)
        layout.addWidget(self.inpt_LocData)
        layout.addWidget(self.Calculate_btn)
        layout.addWidget(QLabel("--- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- "))  # Spacer
        layout.addWidget(Statuslbl)
        layout.addWidget(self.output_Status)
        layout.addWidget(AirQualityResult)
        layout.addWidget(self.output_AirQuality)
        layout.addWidget(HealthEffect)
        layout.addWidget(self.output_HealthEffect)
        layout.addWidget(self.AddButton)
        
        self.setLayout(layout)
        
        #--- Button Action ---
        self.Calculate_btn.clicked.connect(self.Calculate)
        self.AddButton.clicked.connect(self.Add_Record)
        
        
        
    # -- Functions --
    def Calculate(self):
        ElementSelected = self.Pollutants.currentIndex() - 1
        current_location = self.inpt_LocData.text()
        OT_value = self.inpt_AirData.text()
    
        if ElementSelected <5 and ElementSelected>(-1):
            result = create(ElementChoice= ElementSelected, current_location = current_location, OT = float(OT_value))  # calling the create from AirQualTrackerCalculator to calculate the input values
            if result:
                self.last_result = result
                self.Output(result)                                                                                        # to separate it and calling from the function 'Output'
            else:
                self.output_HealthEffect.setText("Could Not Calculate AQI.")
                    
        else:
            self.output_Status.setText("Invalid Pollutant")

    def Add_Record(self):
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
        
        
        if not self.last_result:
            self.output_HealthEffect.setText("Calculate before recording")
            return
        else: 
            insert_stmt = """
            INSERT INTO AirTrackerDB (created_at, Pollutants, output_AirQuality, output_Status, inpt_LocData) VALUES (?, ?, ?, ?, ?)
        """
        
        conn.execute(insert_stmt, (self.last_result.get('DateTime'),
                                   self.last_result.get('Pollutant'),
                                   self.last_result.get('index'), 
                                   self.last_result.get('status'), 
                                   self.last_result.get('Location')))   
        conn.commit()
        
        self.output_AirQuality.clear()
        self.output_HealthEffect.clear()
        self.output_Status.clear()
        self.inpt_AirData.clear()
        self.inpt_LocData.clear()
        self.Pollutants.setCurrentIndex(0)
        
        
    def Output(self,result):
        self.output_Status.setText(result.get('status', 'None'))
        self.output_AirQuality.setText(str(result.get('index', 'None')))
        self.output_HealthEffect.setText(result.get('health_effect', 'None'))
        
        