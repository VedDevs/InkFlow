import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

def main():
    #Creating the application
    app = QApplication(sys.argv)
    
    #Creating the main window
    window = MainWindow()
    
    #rendering Our Main Window
    window.show()
    
    #starting the event loop
    sys.exit(app.exec())
    
if __name__ == "__main__":
    main()