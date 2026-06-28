from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QLabel
from PySide6.QtWidgets import QApplication

from ui.canvas import Canvas

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("InkFlow")
        
        # Get the available screen size
        screen = QApplication.primaryScreen()
        geometry = screen.availableGeometry()
        print(f"Available screen size: {geometry.width()}x{geometry.height()}")  # Debugging line

        # Window size = 85% of screen
        width = int(geometry.width() * 0.85)
        height = int(geometry.height() * 0.85)

        self.resize(width, height)

        # Center the window
        x = geometry.x() + (geometry.width() - width) // 2
        y = geometry.y() + (geometry.height() - height) // 2
        self.move(x, y)

        # Prevent the window from becoming too small
        self.setMinimumSize(1000, 700)
        
        # label = QLabel("Welcome to InkFlow")
        # label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.canvas = Canvas()
        self.setCentralWidget(self.canvas)