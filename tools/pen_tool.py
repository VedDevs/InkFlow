from tools.base_tool import BaseTool

from PySide6.QtCore import Qt
from PySide6.QtGui import QPen, QPainterPath, QBrush
from PySide6.QtWidgets import QGraphicsPathItem


class PenTool(BaseTool):
    def __init__(self, canvas):
        super().__init__(canvas)

        # Drawing
        self.is_drawing = False
        self.last_point = None
        self.has_moved = False

        # Current stroke
        self.current_path = None
        self.current_path_item = None

        # Pen
        self.pen = QPen(Qt.black)
        self.pen.setWidth(3)
        self.pen.setCapStyle(Qt.RoundCap)
        self.pen.setJoinStyle(Qt.RoundJoin)

    def mousePressEvent(self, event):
        self.is_drawing = True
        self.has_moved = False

        self.last_point = self.canvas.mapToScene(event.position().toPoint())

        self.current_path = QPainterPath()
        self.current_path.moveTo(self.last_point)

        self.current_path_item = QGraphicsPathItem()
        self.current_path_item.setPen(self.pen)
        self.current_path_item.setPath(self.current_path)

        self.canvas.scene.addItem(self.current_path_item)

    def mouseMoveEvent(self, event):
        if not self.is_drawing:
            return

        current_point = self.canvas.mapToScene(event.position().toPoint())

        self.current_path.lineTo(current_point)
        self.current_path_item.setPath(self.current_path)

        self.last_point = current_point
        self.has_moved = True

    def mouseReleaseEvent(self, event):
        if not self.is_drawing:
            return

        if not self.has_moved:
            brush = QBrush(self.pen.color())

            dot_width = self.pen.width()
            radius = dot_width / 2

            x = self.last_point.x() - radius
            y = self.last_point.y() - radius

            self.canvas.scene.addEllipse(
                x,
                y,
                dot_width,
                dot_width,
                self.pen,
                brush
            )

        self.reset()

    def reset(self):
        self.is_drawing = False
        self.has_moved = False
        self.last_point = None
        self.current_path = None
        self.current_path_item = None