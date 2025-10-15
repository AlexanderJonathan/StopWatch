# Python PyQt5 StopWatch

# These are all the modules that is needed for the functional Stopwatch
import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel,
                             QPushButton, QVBoxLayout, QHBoxLayout)

from PyQt5.QtCore import QTimer, QTime, Qt

# The Widget Class contains the basic structural elements that enables users to interct with the sytem.
class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0, 0, 0 ,0)
        self.time_label = QLabel("00:00:00.00", self)
        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.reset_button = QPushButton("Reset", self)
        self.timer = QTimer(self)
        self.initUI()
          
# This section of the code initiallizes the User Interface and allow the user to interact with the code.   
    def initUI(self):
        self.setWindowTitle("Stopwatch")
        self.time_label.setObjectName("time_display")
        self.start_button.setObjectName("start_button")
        self.stop_button.setObjectName("stop_button")
        self.reset_button.setObjectName("reset_button")
        
# The QVBoxLayout ensures the vertical Arrangemet of the Widgets in the Program.      
        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)
        self.time_label.setAlignment(Qt.AlignCenter)
        
# The QHBoxLayout ensures the Horizontal arrangement of the Widgets like the PushButtons. 
        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)
        
        vbox.addLayout(hbox)

# The section provide the CSS Styling that gives the User Interface a very good and professional looks.     
        self.setStyleSheet("""
                           QPushButton, QLabel{
                               padding: 20px;
                               font-weight: bold;
                               font-family: calibri;
                           }
                           QPushButton{
                               font-size: 50px;
                               padding: 15px 75px;
                               margin: 25px;
                               border: 3px solid;
                               border-radius: 15px;
                           }
                           QPushButton#start_button{
                               background-color: hsl(140, 80%, 47%)
                           }
                           QPushButton#start_button:hover{
                               background-color: hsl(140, 80%, 27%)
                           }
                           QPushButton#stop_button{
                               background-color: hsl(1, 63%, 54%)
                           }
                           QPushButton#stop_button:hover{
                               background-color: hsl(1, 63%, 34%)
                           }
                           QPushButton#reset_button{
                               background-color: hsl(221, 86%, 56%)
                           }
                           QPushButton#reset_button:hover{
                               background-color: hsl(221, 86%, 36%)
                           }
                           QLabel{
                               font-size: 150px;
                               background-color: hsl(200, 100%, 85%);
                               border-radius: 15px
                           }                 
                           """)

# This is the part of the connect the buttons to a click function, this makes the start, stop, reset button functions.       
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.timer.timeout.connect(self.update_display)

# This part is made up of functions: start, stop, reset format_time and update_display.        
    def start(self):
        self.timer.start(10)
        
    def stop(self):
        self.timer.stop()
        
    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.time_label.setText(self.format_time(self.time))
    
    def format_time(self, time):
        hours = time.hour()
        minutes = time.minute()
        seconds = time.second()
        milliseconds = time.msec()// 10
        return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"
    
    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.format_time(self.time))

# This is the most Crucial part of the code that makes it work, without calling the main funtion, the program won't run.        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())
    