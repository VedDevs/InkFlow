from PySide6.QtWidgets import QGraphicsScene, QGraphicsView
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainterPath, QPen, QBrush
from PySide6.QtWidgets import QGraphicsScene,QGraphicsView, QGraphicsPathItem, QScrollBar

class Canvas(QGraphicsView):
    def __init__(self):
        super().__init__()
        #drawing
        self.drawing = False
        self.last_point = None
        self.has_moved = False
        
        #Panning
        self.panning = False
        self.pan_start = None
        self.space_pressed = False
        
        # zooming
        self.zoom = 1.0
        self.zoom_factor = 1.1
        self.min_zoom = 0.2
        self.max_zoom = 10.0
        
        #line tools
        self.current_path = None
        self.current_path_item = None

        self.pen = QPen(Qt.black)
        self.pen.setWidth(3)

        # Make strokes look smooth
        self.pen.setCapStyle(Qt.RoundCap)
        self.pen.setJoinStyle(Qt.RoundJoin)

        # Create the scene
        self.scene = QGraphicsScene(self)
        self.scene.setSceneRect(0, 0, 5000, 5000)

        self.setScene(self.scene)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setFocusPolicy(Qt.StrongFocus)  # To capture key events
        self.setFocus()  # Set focus to the view to capture key events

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
            self.drawing = True
            self.has_moved = False

            self.last_point = self.mapToScene(event.position().toPoint())
            # print("PRESS:", self.last_point)

            # Create a new path for this stroke
            self.current_path = QPainterPath()

            # Start the path at the mouse position
            self.current_path.moveTo(self.last_point)

            # Create a graphics item to display the path
            self.current_path_item = QGraphicsPathItem()

            # Give it our pen
            self.current_path_item.setPen(self.pen)

            # Set its path
            self.current_path_item.setPath(self.current_path)

            # Add it to the scene
            self.scene.addItem(self.current_path_item)
            # print("PRESS:", self.mapToScene(event.position().toPoint()))
        
        
        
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
        if self.drawing:
            # Get the current mouse position in scene coordinates
            current_point = self.mapToScene(event.position().toPoint())

            # Extend the path to the new point
            self.current_path.lineTo(current_point)

            # Update the graphics item so the scene redraws it
            self.current_path_item.setPath(self.current_path)

            # Remember this point for the next movement
            self.last_point = current_point
            self.has_moved = True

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
        if self.drawing and event.button() == Qt.LeftButton:
            if not self.has_moved:
                # Draw a dot
                print("dot")
                brush = QBrush(self.pen.color())
                dot_width = self.pen.width()
                radius = dot_width / 2

                x = self.last_point.x() - radius
                y = self.last_point.y() - radius

                self.scene.addEllipse(
                    x,
                    y,
                    dot_width,
                    dot_width,
                    self.pen,
                    brush
                )

            self._reset_drawing_state()

        super().mouseReleaseEvent(event)
        
    def _reset_drawing_state(self):
        self.has_moved = False
            
        self.drawing = False
        self.current_path = None
        self.current_path_item = None
        self.last_point = None
        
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