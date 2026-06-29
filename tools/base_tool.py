from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ui.canvas import Canvas
    
    
class BaseTool:
    def __init__(self, canvas: "Canvas"):
        self.canvas = canvas
    def mousePressEvent(self, event):
        pass
    def mouseMoveEvent(self, event):
        pass
    def mouseReleaseEvent(self, event):
        pass