from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
app = QApplication([])
window = QWidget()
window.setWindowTitle('Hello PyQt5')
title = QLabel('Hello, World!')
line = QVBoxLayout()
line.addWidget(title)
window.setLayout(line)
window.show()
app.exec_()