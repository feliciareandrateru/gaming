from PyQt5.QtCore import Qt
from random import *
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QRadioButton, QPushButton, QMessageBox 


app = QApplication([])
window = QWidget()
window.setWindowTitle('Hello PyQt5')
window.cur_question = -1
window.score = 0
window.total = 0
result = QMessageBox()

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

question1 = Question("What is the capital of France?", "Paris", "London", "Berlin", "Madrid")
question2 = Question("What is the largest planet in our solar system?", "Jupiter", "Saturn", "Neptune", "Uranus")
question3 = Question("What is the capital of Japan?", "Tokyo", "Beijing", "Seoul", "Bangkok")
question4 = Question("Who is the best man in the world?", "Teru Minamoto", "Jane Smith", "John Doe", "Alice Williams")
question5 = Question("Who is the most baddie woman in the world?", "hange zoe", "Sarah Johnson", "Emily Davis", "Lisa Wilson")

questions = [question1, question2, question3, question4, question5]

question_txt = QLabel('stiker blue lucu')
btn_1 = QRadioButton('sticker car')
btn_2 = QRadioButton('sticker cake')
btn_3 = QRadioButton('sticker furtniture')
btn_4 = QRadioButton('sticker bunga')
btn_answer = QPushButton("Submit")
answers = [btn_1,btn_2,btn_3,btn_4]
lb_end = QLabel('Quiz selesai!!')
lb_end2 = QLabel('Berikut adalah nilai yang kamu dapatkan: ')
lb_score = QLabel('Jawaban benar: 0/0')
lb_grade = QLabel('Nilai: 0/0')
btn_end = QPushButton('Selesai')
lb_end.hide()
lb_end2.hide()
lb_score.hide()
lb_grade.hide()
btn_end.hide()

line = QVBoxLayout()
line.addWidget(question_txt)
line.addWidget(btn_1) #widget untuk menempelken tombol jawaban ke layout
line.addWidget(btn_2)
line.addWidget(btn_3)
line.addWidget(btn_4)
line.addWidget(btn_answer)
layout_end = QVBoxLayout()
layout_end.addWidget(lb_end)
layout_end.addWidget(lb_end2)
layout_end.addWidget(lb_score)
layout_end.addWidget(lb_grade)
layout_end.addWidget(btn_end)
layout_main = QVBoxLayout()
layout_main.addLayout(line)
layout_main.addLayout(layout_end)
window.setLayout(layout_main)


def ask(q: Question):
    shuffle(answers)
    question_txt.setText(q.question)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)

def check_answer():
    if answers[0].isChecked():
        window.score += 1
        result.setText("Correct!")
    else:
        result.setText("Incorrect!")
    result.show()

def next_question():
    window.cur_question += 1
    if window.cur_question >= len(questions):
        window.cur_question = -1
        show_result()
        lb_end.show()
        lb_end2.show()
        lb_score.show()
        lb_grade.show()
        btn_end.show()
        btn_1.hide()
        btn_2.hide()
        btn_3.hide()
        btn_4.hide()
        question_txt.hide()
        btn_answer.hide()
    else:
        ask(questions[window.cur_question])

def show_result():
    window.total = len(questions)
    lb_score.setText(f'Jawaban benar: {window.score}/{window.total}')
    lb_grade.setText(f'Nilai: {window.score}/{window.total}')

next_question()
btn_answer.clicked.connect(check_answer)
result.buttonClicked.connect(next_question)
window.show()
app.exec_()