import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt, QPointF
from PyQt5.QtGui import QColor, QLinearGradient, QPainter, QPaintEvent, QRadialGradient, QBrush


class GlassCard(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(320, 200)
        self.setStyleSheet("""
            QWidget {
                border-radius: 20px;
                background: rgba(255,255,255,0.05);
                color: white;
                font-family: Poppins, sans-serif;
                font-size: 16px;
            }
        """)
        self.setAttribute(Qt.WA_TranslucentBackground)

        layout = QVBoxLayout()
        self.title = QLabel("Web Design")
        self.title.setStyleSheet("font-size: 22px; font-weight: bold;")
        self.text = QLabel("Interactive, modern and responsive websites.")
        self.text.setWordWrap(True)

        layout.addWidget(self.title)
        layout.addWidget(self.text)
        layout.addStretch()
        self.setLayout(layout)

        # Variáveis para simular glow
        self.glow_opacity = 0.0
        self.mouse_pos = QPointF(self.width() / 2, self.height() / 2)

    def paintEvent(self, event: QPaintEvent):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Fundo com gradiente transparente
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        gradient.setColorAt(0, QColor(255, 255, 255, 30))
        gradient.setColorAt(1, QColor(255, 255, 255, 10))
        painter.setBrush(QBrush(gradient))
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(self.rect(), 20, 20)

        # Glow (radial gradient dinâmico)
        if self.glow_opacity > 0:
            glow = QRadialGradient(self.mouse_pos, 120)
            glow.setColorAt(0, QColor(0, 255, 200, int(80 * self.glow_opacity)))
            glow.setColorAt(1, QColor(0, 255, 200, 0))
            painter.setBrush(QBrush(glow))
            painter.drawEllipse(self.mouse_pos, 120, 120)

    def enterEvent(self, event):
        self.glow_opacity = 1.0
        self.update()

    def leaveEvent(self, event):
        self.glow_opacity = 0.0
        self.update()

    def mouseMoveEvent(self, event):
        self.mouse_pos = event.pos()  # no PyQt5 usamos .pos(), não .position()
        self.update()


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Glassmorphic Card")
        self.resize(800, 600)

        # Fundo degradê escuro
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(
                    spread:pad, x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1b1b1b, stop:1 #0e0e0e
                );
            }
        """)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        card = GlassCard()
        layout.addWidget(card)
        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_()) 
