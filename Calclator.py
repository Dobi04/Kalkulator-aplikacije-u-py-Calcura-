import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt5.QtGui import QIcon
from sympy import sympify

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(800,250,400,600)
        self.setWindowTitle("Calcura")
        self.setWindowIcon(QIcon("C:\\Users\\Ivan\\Desktop\\Pyton kurs\\Kalkultor app\\Calculator.png"))
        
        self.backgroundLabel = QLabel(self)
        self.backgroundLabel.setGeometry(0,0,10000,10000)
        
        self.Buttons_and_labels()
        self.Layout_and_styling()
        self.Signaling_Buttons()
        
        
    def Buttons_and_labels(self):
        self.historyOfCalculations = QLabel(self)
        self.currentCalculation = QLabel(self)
        
        self.clearHistoryButton = QPushButton("AC", self)
        self.clearButton = QPushButton("C", self)
        self.backspaceButton = QPushButton("⌫", self)
        self.devisionButton = QPushButton("÷", self)
        
        self.sevenButton = QPushButton("7", self)
        self.eightButton = QPushButton("8", self)
        self.nineButton = QPushButton("9", self)
        self.multiplicationButton = QPushButton("x", self)
        
        self.fourButton = QPushButton("4", self)
        self.fiveButton = QPushButton("5", self)
        self.sixButton = QPushButton("6", self)
        self.substractionButton = QPushButton("-", self)
        
        self.oneButton = QPushButton("1", self)
        self.twoButton = QPushButton("2", self)
        self.threeButton = QPushButton("3", self)
        self.additionButton = QPushButton("+", self)
        
        self.jaVolimJanuButton = QPushButton("N❤️J", self)
        self.zeroButton = QPushButton("0", self)
        self.floatButton = QPushButton(".", self)
        self.equalsButton = QPushButton("=", self)
        
    def Layout_and_styling(self):
        Vbox = QVBoxLayout()
        Vbox.addWidget(self.historyOfCalculations)
        Vbox.addWidget(self.currentCalculation)
        Vbox.addWidget(self.clearHistoryButton)
        Vbox.addWidget(self.clearButton)
        Vbox.addWidget(self.backspaceButton)
        Vbox.addWidget(self.devisionButton)
        Vbox.addWidget(self.sevenButton)
        Vbox.addWidget(self.eightButton)
        Vbox.addWidget(self.nineButton)
        Vbox.addWidget(self.multiplicationButton)
        Vbox.addWidget(self.fourButton)
        Vbox.addWidget(self.fiveButton)
        Vbox.addWidget(self.sixButton)
        Vbox.addWidget(self.substractionButton)
        Vbox.addWidget(self.oneButton)
        Vbox.addWidget(self.twoButton)
        Vbox.addWidget(self.threeButton)
        Vbox.addWidget(self.additionButton)
        Vbox.addWidget(self.jaVolimJanuButton)
        Vbox.addWidget(self.zeroButton)
        Vbox.addWidget(self.floatButton)
        Vbox.addWidget(self.equalsButton)
        
        self.setLayout(Vbox)
        
        Hbox1 = QHBoxLayout()
        
        Hbox1.addWidget(self.clearHistoryButton)
        Hbox1.addWidget(self.clearButton)
        Hbox1.addWidget(self.backspaceButton)
        Hbox1.addWidget(self.devisionButton)
        Vbox.addLayout(Hbox1)
        
        Hbox2 = QHBoxLayout()
        Hbox2.addWidget(self.sevenButton)
        Hbox2.addWidget(self.eightButton)
        Hbox2.addWidget(self.nineButton)
        Hbox2.addWidget(self.multiplicationButton)
        Vbox.addLayout(Hbox2)
        
        Hbox3 = QHBoxLayout()
        Hbox3.addWidget(self.fourButton)
        Hbox3.addWidget(self.fiveButton)
        Hbox3.addWidget(self.sixButton)
        Hbox3.addWidget(self.substractionButton)
        Vbox.addLayout(Hbox3)
        
        Hbox4 = QHBoxLayout()
        Hbox4.addWidget(self.oneButton)
        Hbox4.addWidget(self.twoButton)
        Hbox4.addWidget(self.threeButton)
        Hbox4.addWidget(self.additionButton)
        Vbox.addLayout(Hbox4)
        
        Hbox5 = QHBoxLayout()
        Hbox5.addWidget(self.jaVolimJanuButton)
        Hbox5.addWidget(self.zeroButton)
        Hbox5.addWidget(self.floatButton)
        Hbox5.addWidget(self.equalsButton)
        Vbox.addLayout(Hbox5)
        self.Button_Styling()
        
    def Button_Styling(self):    
        self.setStyleSheet("""
                           QPushButton{
                               font-size: 40px;
                               background-color: #545454;
                               color: #cccccc;
                           }
                           QPushButton:hover{background-color: #949494;}
                           QLabel{
                               color: white;
                               background-color: black;
                               font-size: 50px;
                           }
                           QLabel#backgroundLabel{
                               background-color: black;
                           }
                           """)
        self.backspaceButton.setFixedHeight(58)
        self.jaVolimJanuButton.setFixedHeight(58)
        
        self.clearHistoryButton.setStyleSheet("color: #cf7730;")
        self.clearButton.setStyleSheet("color: #cf7730;")
        self.backspaceButton.setStyleSheet("color: #cf7730;")
        self.devisionButton.setStyleSheet("color: #cf7730;")
        self.multiplicationButton.setStyleSheet("color: #cf7730;")
        self.additionButton.setStyleSheet("color: #cf7730;")
        self.substractionButton.setStyleSheet("color: #cf7730;")
        self.equalsButton.setStyleSheet("color: #cccccc;"
                                        "background-color: #cf7730;")
        self.jaVolimJanuButton.setStyleSheet("color: #316945;")
        self.historyOfCalculations.setStyleSheet("font-size: 20px;")
        
    def Signaling_Buttons(self):
        self.oneButton.clicked.connect(self.Add_To_Label)
        self.twoButton.clicked.connect(self.Add_To_Label)
        self.threeButton.clicked.connect(self.Add_To_Label)
        self.fourButton.clicked.connect(self.Add_To_Label)
        self.fiveButton.clicked.connect(self.Add_To_Label)
        self.sixButton.clicked.connect(self.Add_To_Label)
        self.sevenButton.clicked.connect(self.Add_To_Label)
        self.eightButton.clicked.connect(self.Add_To_Label)
        self.nineButton.clicked.connect(self.Add_To_Label)
        self.zeroButton.clicked.connect(self.Add_To_Label)
        self.additionButton.clicked.connect(self.Add_To_Label)
        self.substractionButton.clicked.connect(self.Add_To_Label)
        self.multiplicationButton.clicked.connect(self.Add_To_Label)
        self.devisionButton.clicked.connect(self.Add_To_Label)
        self.floatButton.clicked.connect(self.Add_To_Label)
        self.backspaceButton.clicked.connect(self.Backspace)
        self.clearButton.clicked.connect(self.Clear_Curent_Calculation)
        self.clearHistoryButton.clicked.connect(self.Clear_History_Calculations)
        self.equalsButton.clicked.connect(self.Solving_Problem)
        self.jaVolimJanuButton.clicked.connect(self.Ja_volim_Janu)
    
    def Add_To_Label(self):
        clickedButton = self.sender()
        current_text = self.currentCalculation.text()
        if current_text:
            last_Char = self.currentCalculation.text()[-1]
            if ((last_Char == "x" or last_Char == "÷" or last_Char == "+" or last_Char == "-" or last_Char == ".") and 
                (clickedButton.text() == "x" or clickedButton.text() == "÷" or clickedButton.text() == "+" or clickedButton.text() == "-" or clickedButton.text() == ".")):
                current_text = current_text[0:len(current_text)-1]
        else:
            pass
        next_text = current_text + clickedButton.text()
        self.currentCalculation.setText(next_text)
    
    def Move_To_history_Label(self):
        curent_Text = self.historyOfCalculations.text()
        curent_Text = curent_Text + self.currentCalculation.text() + "\n"
        self.historyOfCalculations.setText(curent_Text)
        
    def Backspace(self):
        current_text = self.currentCalculation.text()
        current_text = current_text[0:len(current_text)-1]
        self.currentCalculation.setText(current_text)
    
    def Clear_Curent_Calculation(self):
        self.currentCalculation.setText("")
    
    def Clear_History_Calculations(self):
        self.historyOfCalculations.setText("")
        self.currentCalculation.setText("")
    
    def Solving_Problem(self):
        expression = self.currentCalculation.text()
        if expression:
            if ((expression.count(".") > (expression.count("+") + expression.count("-")+ expression.count("x") + expression.count("÷") + 1)) or
                ("÷0" in expression)):
                self.Clear_Curent_Calculation()
            else:
                if expression[-1] in ".+-x÷":
                    expression = expression[:-1]
                expression = expression.replace("x", "*")
                expression = expression.replace("÷", "/")
                result = sympify(expression)
                
                result = str(result)
                if "." in result:
                    result = result.rstrip("0").rstrip(".")
                    
                self.Move_To_history_Label()
                curent_history = self.historyOfCalculations.text()
                updated_history = curent_history + "=" + str(result) + "\n"
                self.historyOfCalculations.setText(updated_history)
                
                self.currentCalculation.setText(str(result))
        else:
            pass
    
    def Ja_volim_Janu(self):
        self.Clear_History_Calculations()
        self.historyOfCalculations.setStyleSheet("font-size: 50px;"
                                                 "font-weight: bold;")
        self.currentCalculation.setStyleSheet("font-size: 50px;"
                                                 "font-weight: bold;")
        
        self.historyOfCalculations.setText("NIKOLA VOLI")
        self.currentCalculation.setText("JANU ❤️❤️❤️")    
    
def main():
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec_())
    
if __name__ == "__main__":
    main()
    