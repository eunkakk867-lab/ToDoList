import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, \
    QListWidget

class ToDoListApp(QMainWindow):
    """
    To-Do List 애플리케이션의 메인 윈도우 클래스
    """
    def __init__(self):
        super().__init__()

        self.save_file = "todolist.txt" # 저장할 파일 이름

        self.setWindowTitle("To-Do List")
        self.setGeometry(100, 100, 400, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        self.todo_list_widget = QListWidget()
        main_layout.addWidget(self.todo_list_widget)

        input_layout = QHBoxLayout()
        self.todo_input = QLineEdit()
        self.todo_input.setPlaceholderText("할 일을 입력하세요...")
        self.add_button = QPushButton("추가")
        self.delete_button = QPushButton("삭제")
        input_layout.addWidget(self.todo_input)
        input_layout.addWidget(self.add_button)
        input_layout.addWidget(self.delete_button)
        main_layout.addLayout(input_layout)

        self.add_button.clicked.connect(self.add_todo_item)
        self.todo_input.returnPressed.connect(self.add_todo_item)
        self.delete_button.clicked.connect(self.delete_todo_item)

        self.load_list_from_file() # 프로그램 시작 시 목록 불러오기

    def add_todo_item(self):
        item_text = self.todo_input.text().strip()
        if item_text:
            self.todo_list_widget.addItem(item_text)
            self.todo_input.clear()

    def delete_todo_item(self):
        selected_items = self.todo_list_widget.selectedItems()
        if not selected_items:
            return
        for item in selected_items:
            self.todo_list_widget.takeItem(self.todo_list_widget.row(item))

    def load_list_from_file(self):
        if os.path.exists(self.save_file):
            with open(self.save_file, "r", encoding="utf-8") as f:
                for line in f:
                    self.todo_list_widget.addItem(line.strip())

    def save_list_to_file(self):
        with open(self.save_file, "w", encoding="utf-8") as f:
            for i in range(self.todo_list_widget.count()):
                f.write(self.todo_list_widget.item(i).text() + "\n")

    def closeEvent(self, event):
        self.save_list_to_file() # 윈도우가 닫힐 때 목록 저장
        super().closeEvent(event)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ToDoListApp()
    window.show()
    sys.exit(app.exec())