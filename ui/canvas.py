from PySide6.QtWidgets import QGraphicsScene, QGraphicsView
from PySide6.QtCore import Qt
# from PySide6.QtGui import QPainterPath, QPen, QBrush
from PySide6.QtWidgets import QGraphicsScene,QGraphicsView, QGraphicsPathItem, QScrollBar
from tools.pen_tool import PenTool

class Canvas(QGraphicsView):
    def __init__(self):
        super().__init__()
        #Panning
        self.panning = False
        self.pan_start = None
        self.space_pressed = False
        
        # zooming
        self.zoom = 1.0
        self.zoom_factor = 1.1
        self.min_zoom = 0.2
        self.max_zoom = 10.0

        # Create the scene
        self.scene = QGraphicsScene(self)
        self.scene.setSceneRect(0, 0, 5000, 5000)

        self.setScene(self.scene)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setFocusPolicy(Qt.StrongFocus)  # To capture key events
        self.setFocus()  # Set focus to the view to capture key events
        
        
        # Making a Tools Registry to manage different tools
        self.tools = {
            "pen" : PenTool(self)
        }
        
        # Setting the active tool to PenTool by default
        self.active_tool = self.tools["pen"]

        # Configure the view
        self.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
    def mousePressEvent(self, event):
        if event.button() == Qt.MiddleButton or (event.button() == Qt.LeftButton and self.space_pressed):
            self.panning = True
            self.pan_start = event.position()
            self.setCursor(Qt.ClosedHandCursor)
            return
        elif event.button() == Qt.LeftButton:
            self.active_tool.mousePressEvent(event)
            return
        
        
        super().mousePressEvent(event)
        
    def mouseMoveEvent(self, event):
        # Panning
        if self.panning:
            # Current mouse position
            current_pos = event.position()

            # Calculate mouse movement
            delta = current_pos - self.pan_start

            # Move the camera (view)
            self.horizontalScrollBar().setValue(
                self.horizontalScrollBar().value() - int(delta.x())
            )
            self.verticalScrollBar().setValue(
                self.verticalScrollBar().value() - int(delta.y())
            )

            # Update the starting point for the next movement
            self.pan_start = current_pos

            return

        # Drawing
        self.active_tool.mouseMoveEvent(event)

        super().mouseMoveEvent(event)
     
    def mouseReleaseEvent(self, event):
        # Stop panning
        if self.panning and (
            event.button() == Qt.MiddleButton
            or event.button() == Qt.LeftButton
        ):
            self.panning = False
            self.pan_start = None
            self.setCursor(Qt.ArrowCursor)
            return

        # Stop drawing
        if event.button() == Qt.LeftButton:
            
            self.active_tool.mouseReleaseEvent(event)

        super().mouseReleaseEvent(event)
        
    # def _reset_drawing_state(self):
    #     self.has_moved = False
            
    #     self.drawing = False
    #     self.current_path = None
    #     self.current_path_item = None
    #     self.last_point = None
        
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Space:
            self.space_pressed = True
            print("Space pressed: Panning mode activated")

        super().keyPressEvent(event)


    def keyReleaseEvent(self, event):
        if event.key() == Qt.Key_Space:
            self.space_pressed = False
            print("Space released: Panning mode deactivated")
            self.setCursor(Qt.ArrowCursor)

        super().keyReleaseEvent(event)
        
    def wheelEvent(self, event):
        if event.angleDelta().y() > 0:
            # Zoom In
            old_zoom = self.zoom
            
            # Clamping the zoom level to the maximum
            self.zoom *= self.zoom_factor
            self.zoom = min(self.zoom, self.max_zoom)

            # Calculate how much to scale this frame
            factor = self.zoom / old_zoom
            self.scale(factor, factor)

        else:
            # Zoom Out
            old_zoom = self.zoom
            
            # Clamping the zoom level to the minimum
            self.zoom /= self.zoom_factor
            self.zoom = max(self.zoom, self.min_zoom)

            # Calculate how much to scale this frame
            factor = self.zoom / old_zoom
            self.scale(factor, factor)
            
        print(f"Zoom: {self.zoom:.2f}x")