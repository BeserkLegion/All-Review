from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton,QLabel
import sys

class MWindow:
    def __init__(self):
        self.Mwindow = QMainWindow()
        self.Mwindow.resize(500, 500)
        self.Mwindow.setWindowTitle("MAIN WINDOW")

    def show(self):
        self.Mwindow.show()

    def hide(self):
        self.Mwindow.hide()


class Window(MWindow):
    def __init__(self):
        super().__init__()

        self.window = QWidget(self.Mwindow)
        self.window.setWindowTitle("Window 1")
        self.window.resize(500, 400)
        self.header = QLabel("All Review")
        self.header.resize(300, 300)
        self.button1 = QPushButton("Anime")
        self.button2 = QPushButton("Movies")
        self.button3 = QPushButton("Games")
        self.button1.clicked.connect(self.showAnime)

        self.WLayout = QVBoxLayout()
        self.WLayout.addWidget(self.header)
        self.WLayout.addWidget(self.button1)
        self.WLayout.addWidget(self.button2)
        self.WLayout.addWidget(self.button3)
        self.window.setLayout(self.WLayout)

        self.Mwindow.setCentralWidget(self.window)

        self.window2 = Window2()
        self.window3 = Window3()
        self.window4 = Window4()

    def show(self):
        self.Mwindow.show()

    def showAnime(self):
        self.Mwindow.hide()
        self.window2.show()
    
    def showMovies(self):
        self.Mwindow.hide()
        self.window3.show()

    def showGames(self):
        self.Mwindow.hide()
        self.window4.show()


class Window2(MWindow):
    def __init__(self):
        super().__init__()

        self.window2 = QWidget(self.Mwindow)
        self.window2.resize(500, 400)
        self.Mwindow.setWindowTitle("Window 2")

        self.w2Layout = QVBoxLayout()
        self.button2 = QPushButton("Button 2")
        self.button2.clicked.connect(self.switch_to_window3)  # ← renamed for clarity
        self.w2Layout.addWidget(self.button2)
        self.window2.setLayout(self.w2Layout)

        self.Mwindow.setCentralWidget(self.window2)

        self.window3 = Window3()   # ← instance created here

    def show(self):
        self.Mwindow.show()

    def switch_to_window3(self):        # ← clean dedicated method
        self.Mwindow.hide()
        self.window3.show()


class Window3(MWindow):                 # ← top-level class
    def __init__(self):                 # ← fixed typo
        super().__init__()

        self.window3 = QWidget(self.Mwindow)
        self.window3.resize(500, 500)
        self.Mwindow.setWindowTitle("Window 3")

        self.button3 = QPushButton("Button 3")
        self.button3.clicked.connect(self.hide)
        self.w3Layout = QVBoxLayout()
        self.w3Layout.addWidget(self.button3)
        self.window3.setLayout(self.w3Layout)
        self.Mwindow.setCentralWidget(self.window3)
        self.window4 = Window4()



    def show(self):
        self.Mwindow.show()

    def hide(self):
        self.Mwindow.hide()
        self.window4.show()

class Window4(MWindow):
    def __init__(self):
        super().__init__()
        self.window4 = QWidget(self.Mwindow)
        self.window4.setWindowTitle("Window4")
        self.window4.resize(800, 500)
        self.W4Laout = QVBoxLayout()
        self.button4 = QPushButton("button4")
        self.button4.clicked.connect(self.hide)
        self.W4Laout.addWidget(self.button4)
        self.window4.setLayout(self.W4Laout)
        self.Mwindow.setCentralWidget(self.window4)

    def show(self):
        self.Mwindow.show()

    def hide(self):
        self.Mwindow.hide()


app = QApplication(sys.argv)

w = Window()
w.show()

app.exec_()