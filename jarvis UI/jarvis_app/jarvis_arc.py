import sys
from datetime import datetime
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QPushButton, QLineEdit, QTextEdit, QVBoxLayout
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal, QPoint
from PyQt5.QtGui import QPainter, QColor, QPen, QRadialGradient, QFont, QBrush
import math

class ArcReactorWidget(QWidget):
    """Custom widget to draw the arc reactor circle"""
    
    def __init__(self):
        super().__init__()
        self.angle = 0
        self.setMinimumSize(400, 400)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Get center
        center_x = self.width() // 2
        center_y = self.height() // 2
        
        # Draw outer glow
        gradient = QRadialGradient(center_x, center_y, 180)
        gradient.setColorAt(0, QColor(0, 217, 255, 100))
        gradient.setColorAt(0.5, QColor(0, 217, 255, 50))
        gradient.setColorAt(1, QColor(0, 217, 255, 0))
        painter.setBrush(QBrush(gradient))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(center_x - 180, center_y - 180, 360, 360)
        
        # Draw outer ring
        pen = QPen(QColor(0, 217, 255), 3)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawEllipse(center_x - 150, center_y - 150, 300, 300)
        
        # Draw middle ring
        painter.drawEllipse(center_x - 120, center_y - 120, 240, 240)
        
        # Draw inner ring
        pen.setWidth(4)
        painter.setPen(pen)
        painter.drawEllipse(center_x - 90, center_y - 90, 180, 180)
        
        # Draw rotating segments
        pen.setWidth(2)
        painter.setPen(pen)
        for i in range(36):
            angle = (self.angle + i * 10) % 360
            rad = math.radians(angle)
            x1 = center_x + 95 * math.cos(rad)
            y1 = center_y + 95 * math.sin(rad)
            x2 = center_x + 110 * math.cos(rad)
            y2 = center_y + 110 * math.sin(rad)
            painter.drawLine(int(x1), int(y1), int(x2), int(y2))
        
        # Draw center core
        gradient = QRadialGradient(center_x, center_y, 60)
        gradient.setColorAt(0, QColor(0, 255, 255, 255))
        gradient.setColorAt(0.5, QColor(0, 217, 255, 200))
        gradient.setColorAt(1, QColor(0, 150, 200, 100))
        painter.setBrush(QBrush(gradient))
        painter.setPen(QPen(QColor(0, 255, 255), 2))
        painter.drawEllipse(center_x - 50, center_y - 50, 100, 100)
        
        # Draw JARVIS text in center
        painter.setPen(QColor(255, 255, 255))
        painter.setFont(QFont("Arial", 20, QFont.Bold))
        painter.drawText(center_x - 60, center_y + 10, "J.A.R.V.I.S")
    
    def rotate(self):
        self.angle = (self.angle + 2) % 360
        self.update()

class JarvisArcGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("J.A.R.V.I.S. Arc Reactor Interface")
        self.setGeometry(100, 100, 1000, 800)
        self.setStyleSheet("background-color: #0a0e1a;")
        
        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # Layout
        layout = QVBoxLayout(main_widget)
        layout.setContentsMargins(50, 20, 50, 20)
        
        # Arc Reactor
        self.arc_reactor = ArcReactorWidget()
        layout.addWidget(self.arc_reactor, alignment=Qt.AlignCenter)
        
        # Status
        self.status_label = QLabel("● SYSTEM ONLINE")
        self.status_label.setFont(QFont("Arial", 14, QFont.Bold))
        self.status_label.setStyleSheet("color: #00ff00;")
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)
        
        # Command input
        self.command_input = QLineEdit()
        self.command_input.setFont(QFont("Courier", 14))
        self.command_input.setPlaceholderText("Enter command...")
        self.command_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(26, 35, 50, 180);
                color: #00d9ff;
                border: 2px solid #00d9ff;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        layout.addWidget(self.command_input)
        
        # Response display
        self.response_display = QTextEdit()
        self.response_display.setReadOnly(True)
        self.response_display.setFont(QFont("Courier", 11))
        self.response_display.setMaximumHeight(150)
        self.response_display.setStyleSheet("""
            QTextEdit {
                background-color: rgba(26, 35, 50, 180);
                color: #00ff00;
                border: 2px solid #00d9ff;
                border-radius: 10px;
                padding: 10px;
            }
        """)
        self.response_display.setText("JARVIS ONLINE - Ready for commands")
        layout.addWidget(self.response_display)
        
        # Animation timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.arc_reactor.rotate)
        self.timer.start(30)  # 30ms for smooth animation

def main():
    app = QApplication(sys.argv)
    window = JarvisArcGUI()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
