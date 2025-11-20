import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, \
    QListWidget

class ToDoListApp(QMainWindow):
    """
    To-Do List 애플리케이션의 메인 윈도우 클래스
    """
    def __init__(self):
        super().__init__()

        self.setWindowTitle("To-Do List")  # 윈도우 제목 설정
        self.setGeometry(100, 100, 400, 600)  # 윈도우 위치와 크기 설정 (x, y, width, height)

        # 중앙 위젯 및 레이아웃 설정
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # 할 일 목록을 보여줄 리스트 위젯
        self.todo_list_widget = QListWidget()
        main_layout.addWidget(self.todo_list_widget)

        # 할 일 입력을 위한 레이아웃
        input_layout = QHBoxLayout()
        self.todo_input = QLineEdit()
        self.todo_input.setPlaceholderText("할 일을 입력하세요...")
        self.add_button = QPushButton("추가")
        input_layout.addWidget(self.todo_input)
        input_layout.addWidget(self.add_button)
        main_layout.addLayout(input_layout)

        # 시그널과 슬롯 연결
        self.add_button.clicked.connect(self.add_todo_item)
        self.todo_input.returnPressed.connect(self.add_todo_item)

    def add_todo_item(self):
        item_text = self.todo_input.text().strip()
        if item_text:
            self.todo_list_widget.addItem(item_text)
            self.todo_input.clear()


if __name__ == '__main__':
    app = QApplication(sys.argv)  # QApplication 인스턴스 생성
    window = ToDoListApp()  # 메인 윈도우 인스턴스 생성
    window.show()  # 윈도우 보이기
    sys.exit(app.exec())  # 이벤트 루프 시작