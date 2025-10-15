import sys 
from Calculate_Add import Cal_Add_Widget
from View import ViewTable
from Search import SearchWidget

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QLabel,
    QVBoxLayout,
    QWidget,
    QTabWidget,

)

    
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setStyleSheet("background: qlineargradient(x2:0, y2:0, x2:3, y2:3, stop:0 #e6f2ff, stop:1 #1e449e);")
        self.title = "Air Quality and Pollution Tracker System"
        self.left = 300
        self.top = 100
        self.width = 800
        self.height = 600
        self.intro = QLabel("Air Quality and Pollution Tracker System")
        self.intro.setAlignment(Qt.AlignVCenter | Qt.AlignHCenter)
        self.intro.setStyleSheet("font-size: 24px; font-weight: bold; color: #003366;")
        self.intro.setContentsMargins(40, 20, 20, 20)
       
       
        self.InitUI()
        
        
        
    def InitUI(self):
        page = QVBoxLayout()

        
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
        
        
        
        
        page.addWidget(self.intro)
        page.addLayout(self.Choices(),2)
        
        self.setLayout(page)
        
        self.show()
        

    def Choices(self):
        selections = QVBoxLayout()
        tabs = QTabWidget()
        #---Initialize----
        self.AddTab = Cal_Add_Widget()
        self.ReadTab = ViewTable()
        self.SearchTab = SearchWidget()
        tabs.resize(300,200)
        
        tabs.addTab(self.AddTab, "Add")
        tabs.addTab(self.ReadTab, "View")
        tabs.addTab(self.SearchTab, "Search")

        tabs.setStyleSheet("background-color: #f2e8bb; padding: 3px; border-radius: 4px;")
        


        selections.addWidget(tabs)
        return selections
        

    
 
app = QApplication(sys.argv)
window = MainWindow()

sys.exit(app.exec_())