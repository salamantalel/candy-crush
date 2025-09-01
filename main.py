import game_logic
import sys, random
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QGridLayout, QLabel, QVBoxLayout
from PyQt5.QtCore import QSize
import dictionary 

settings = dictionary.get_game_setting()
CANDY_EMOJIS = settings["candies"]

GRID_SIZE = int(settings["rows"])

class CandyCrush(QWidget):
    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
        QWidget {
        background-image: url('background.jpeg');
        background-repeat: no-repeat;
        background-position: center;
        background-size: cover;
    }
""")
        self.setWindowTitle("Candy Crush Clone")
        self.grid_layout = QGridLayout()
        main_layout = QVBoxLayout()
        self.score = 0
        self.score_label = QLabel(f"Score: {self.score}")
        main_layout.addWidget(self.score_label)

        overlay_style = """
            background-color: rgba(128, 0, 128, 0.40);
            border-radius: 12px;
        """
        self.overlay_widget = QWidget()
        self.overlay_widget.setStyleSheet(overlay_style)

        self.overlay_layout = QVBoxLayout(self.overlay_widget)
        self.overlay_layout.setContentsMargins(12, 12, 12, 12)
        self.overlay_layout.addLayout(self.grid_layout)

        main_layout.addWidget(self.overlay_widget)
        self.setLayout(main_layout)

        self.buttons = [[None for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.first_click = None

        self.logic = game_logic.GameLogic(GRID_SIZE, GRID_SIZE, CANDY_EMOJIS)

        self.init_grid()
        self.update_board()

    def handle_click(self, row, col):
        if not self.first_click:
            self.first_click = (row, col)
            return

        pos1 = self.first_click
        pos2 = (row, col)

        if self.logic.swap_candies(pos1, pos2):
            self.update_board()
    
            removed_count = self.logic.remove_matches()
            while removed_count:
                self.score += removed_count
                self.score_label.setText(f"Score: {self.score}")
                self.update_board()
                removed_count = self.logic.remove_matches()

            self.first_click = None
        
    def update_board(self):
        for row in range(self.logic.rows):
            for col in range(self.logic.cols):
                candy = self.logic.board[row][col]
                emoji = CANDY_EMOJIS[candy]
                self.buttons[row][col].setText(emoji)
                self.buttons[row][col].setStyleSheet("font-size: 30px;")  

    def init_grid(self):
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                btn = QPushButton()
                btn.setFixedSize(QSize(50, 50))
                self.grid_layout.addWidget(btn, row, col)
                self.buttons[row][col] = btn
                btn.clicked.connect(self.make_click_handler(row, col)) 

    def make_click_handler(self, row, col):
        def handler():
            self.handle_click(row, col)
        return handler

    def get_button_position(self, button):
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                if self.buttons[row][col] == button:
                    return (row, col)
        return None
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    with open("styles.qss", "r") as f:
        app.setStyleSheet(f.read())
    window = CandyCrush()
    window.show()
    sys.exit(app.exec_())