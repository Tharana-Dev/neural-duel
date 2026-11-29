import sys
import cv2
import mediapipe as mp
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("Neural Duel - Windows Test")
window.resize(500, 300)

label = QLabel("Success! PySide6, OpenCV, and MediaPipe are working on Windows.")
label.setStyleSheet("font-size: 15px; padding: 20px;")
window.setCentralWidget(label)

window.show()
sys.exit(app.exec())
