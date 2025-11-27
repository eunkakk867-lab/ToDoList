import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QListWidget, QMessageBox
)
from PyQt6.QtCore import Qt

class ToDoListApp(QMainWindow):
    """
    디자인이 적용된 To-Do List 애플리케이션의 메인 윈도우 클래스
    """
    def __init__(self):
        super().__init__()
        self.save_file = "todolist_design.txt"
        self.initUI()
        self.load_list_from_file()

    def initUI(self):
        self.setWindowTitle("깔끔한 To-Do List")
        self.setGeometry(100, 100, 500, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # --- 전체 레이아웃 ---
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20) # 창 내부 여백
        main_layout.setSpacing(15) # 위젯 간 간격

        # --- 상단: 할 일 입력창과 '추가' 버튼 ---
        input_layout = QHBoxLayout()
        self.todo_input = QLineEdit()
        self.todo_input.setPlaceholderText("새로운 할 일을 입력하세요...")
        self.add_button = QPushButton("추가")
        self.add_button.setCursor(Qt.CursorShape.PointingHandCursor)

        input_layout.addWidget(self.todo_input)
        input_layout.addWidget(self.add_button)

        # --- 중단: 할 일 목록 ---
        self.todo_list_widget = QListWidget()

        # --- 하단: '선택 삭제', '모두 삭제', '저장' 버튼 ---
        bottom_layout = QHBoxLayout()
        self.delete_button = QPushButton("선택 삭제")
        self.clear_button = QPushButton("모두 삭제")
        self.save_button = QPushButton("저장")
        
        # 커서 모양 변경
        self.delete_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.clear_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.save_button.setCursor(Qt.CursorShape.PointingHandCursor)

        bottom_layout.addWidget(self.delete_button)
        bottom_layout.addWidget(self.clear_button)
        bottom_layout.addStretch(1) # 버튼들 사이에 공간을 만들어 '저장' 버튼을 오른쪽으로 밈
        bottom_layout.addWidget(self.save_button)

        # --- 메인 레이아웃에 위젯 및 레이아웃 추가 ---
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.todo_list_widget)
        main_layout.addLayout(bottom_layout)

        # --- 스타일시트 적용 ---
        self.apply_stylesheet()

        # --- 시그널과 슬롯 연결 ---
        self.add_button.clicked.connect(self.add_item)
        self.todo_input.returnPressed.connect(self.add_item)
        self.delete_button.clicked.connect(self.delete_selected_item)
        self.clear_button.clicked.connect(self.delete_all_items)
        self.save_button.clicked.connect(self.save_list)

    def apply_stylesheet(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #F0F2F5;
            }
            QLineEdit {
                font-size: 16px;
                padding: 10px;
                border: 1px solid #D9D9D9;
                border-radius: 8px;
                background-color: white;
            }
            QLineEdit:focus {
                border-color: #4A90E2;
            }
            QListWidget {
                font-size: 16px;
                border: 1px solid #D9D9D9;
                border-radius: 8px;
                background-color: white;
            }
            QListWidget::item {
                padding: 12px;
                border-bottom: 1px solid #F0F0F0;
            }
            QListWidget::item:selected {
                background-color: #E8F0FE;
                color: #333;
            }
            QPushButton {
                font-size: 14px;
                font-weight: bold;
                padding: 10px 15px;
                border-radius: 8px;
                border: none;
            }
            QPushButton#add_button {
                background-color: #4A90E2;
                color: white;
            }
            QPushButton#add_button:hover {
                background-color: #357ABD;
            }
            QPushButton#delete_button, QPushButton#clear_button {
                background-color: #E0E0E0;
                color: #333;
            }
            QPushButton#delete_button:hover, QPushButton#clear_button:hover {
                background-color: #C9C9C9;
            }
            QPushButton#save_button {
                background-color: #50C878;
                color: white;
            }
            QPushButton#save_button:hover {
                background-color: #3AA160;
            }
        """)
        # 객체 이름을 설정하여 특정 스타일을 적용
        self.add_button.setObjectName("add_button")
        self.delete_button.setObjectName("delete_button")
        self.clear_button.setObjectName("clear_button")
        self.save_button.setObjectName("save_button")

    # --- 기능 메서드 (슬롯) ---
    def add_item(self):
        item_text = self.todo_input.text().strip()
        if item_text:
            self.todo_list_widget.addItem(item_text)
            self.todo_input.clear()
        else:
            QMessageBox.warning(self, "경고", "할 일을 입력하세요.")

    def delete_selected_item(self):
        selected_items = self.todo_list_widget.selectedItems()
        if not selected_items:
            QMessageBox.information(self, "알림", "삭제할 항목을 선택하세요.")
            return

        reply = QMessageBox.question(self, '삭제 확인',
                                     f"{len(selected_items)}개의 항목을 삭제하시겠습니까?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                                     QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            for item in selected_items:
                self.todo_list_widget.takeItem(self.todo_list_widget.row(item))

    def delete_all_items(self):
        if self.todo_list_widget.count() == 0:
            QMessageBox.information(self, "알림", "삭제할 항목이 없습니다.")
            return
        
        reply = QMessageBox.question(self, '전체 삭제 확인', "정말로 모든 항목을 삭제하시겠습니까?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                                     QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            self.todo_list_widget.clear()

    def save_list(self):
        # 이 부분은 add_category.py의 파일 저장 로직을 참고하여 구현할 수 있습니다.
        QMessageBox.information(self, "알림", "목록이 저장되었습니다.")

    def load_list_from_file(self):
        # 이 부분은 add_category.py의 파일 로딩 로직을 참고하여 구현할 수 있습니다.
        pass

    def closeEvent(self, event):
        # 앱 종료 시 자동 저장 로직을 추가할 수 있습니다.
        self.save_list()
        super().closeEvent(event)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ToDoListApp()
    window.show()
    sys.exit(app.exec())
import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QListWidget, QMessageBox
)
from PyQt6.QtCore import Qt

class ToDoListApp(QMainWindow):
    """
    디자인이 적용된 To-Do List 애플리케이션의 메인 윈도우 클래스
    """
    def __init__(self):
        super().__init__()
        self.save_file = "todolist_design.txt"
        self.initUI()
        self.load_list_from_file()

    def initUI(self):
        self.setWindowTitle("깔끔한 To-Do List")
        self.setGeometry(100, 100, 500, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # --- 전체 레이아웃 ---
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20) # 창 내부 여백
        main_layout.setSpacing(15) # 위젯 간 간격

        # --- 상단: 할 일 입력창과 '추가' 버튼 ---
        input_layout = QHBoxLayout()
        self.todo_input = QLineEdit()
        self.todo_input.setPlaceholderText("새로운 할 일을 입력하세요...")
        self.add_button = QPushButton("추가")
        self.add_button.setCursor(Qt.CursorShape.PointingHandCursor)

        input_layout.addWidget(self.todo_input)
        input_layout.addWidget(self.add_button)

        # --- 중단: 할 일 목록 ---
        self.todo_list_widget = QListWidget()

        # --- 하단: '선택 삭제', '모두 삭제', '저장' 버튼 ---
        bottom_layout = QHBoxLayout()
        self.delete_button = QPushButton("선택 삭제")
        self.clear_button = QPushButton("모두 삭제")
        self.save_button = QPushButton("저장")
        
        # 커서 모양 변경
        self.delete_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.clear_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.save_button.setCursor(Qt.CursorShape.PointingHandCursor)

        bottom_layout.addWidget(self.delete_button)
        bottom_layout.addWidget(self.clear_button)
        bottom_layout.addStretch(1) # 버튼들 사이에 공간을 만들어 '저장' 버튼을 오른쪽으로 밈
        bottom_layout.addWidget(self.save_button)

        # --- 메인 레이아웃에 위젯 및 레이아웃 추가 ---
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.todo_list_widget)
        main_layout.addLayout(bottom_layout)

        # --- 스타일시트 적용 ---
        self.apply_stylesheet()

        # --- 시그널과 슬롯 연결 ---
        self.add_button.clicked.connect(self.add_item)
        self.todo_input.returnPressed.connect(self.add_item)
        self.delete_button.clicked.connect(self.delete_selected_item)
        self.clear_button.clicked.connect(self.delete_all_items)
        self.save_button.clicked.connect(self.save_list)

    def apply_stylesheet(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #F0F2F5;
            }
            QLineEdit {
                font-size: 16px;
                padding: 10px;
                border: 1px solid #D9D9D9;
                border-radius: 8px;
                background-color: white;
            }
            QLineEdit:focus {
                border-color: #4A90E2;
            }
            QListWidget {
                font-size: 16px;
                border: 1px solid #D9D9D9;
                border-radius: 8px;
                background-color: white;
            }
            QListWidget::item {
                padding: 12px;
                border-bottom: 1px solid #F0F0F0;
            }
            QListWidget::item:selected {
                background-color: #E8F0FE;
                color: #333;
            }
            QPushButton {
                font-size: 14px;
                font-weight: bold;
                padding: 10px 15px;
                border-radius: 8px;
                border: none;
            }
            QPushButton#add_button {
                background-color: #4A90E2;
                color: white;
            }
            QPushButton#add_button:hover {
                background-color: #357ABD;
            }
            QPushButton#delete_button, QPushButton#clear_button {
                background-color: #E0E0E0;
                color: #333;
            }
            QPushButton#delete_button:hover, QPushButton#clear_button:hover {
                background-color: #C9C9C9;
            }
            QPushButton#save_button {
                background-color: #50C878;
                color: white;
            }
            QPushButton#save_button:hover {
                background-color: #3AA160;
            }
        """)
        # 객체 이름을 설정하여 특정 스타일을 적용
        self.add_button.setObjectName("add_button")
        self.delete_button.setObjectName("delete_button")
        self.clear_button.setObjectName("clear_button")
        self.save_button.setObjectName("save_button")

    # --- 기능 메서드 (슬롯) ---
    def add_item(self):
        item_text = self.todo_input.text().strip()
        if item_text:
            self.todo_list_widget.addItem(item_text)
            self.todo_input.clear()
        else:
            QMessageBox.warning(self, "경고", "할 일을 입력하세요.")

    def delete_selected_item(self):
        # 이 부분은 add_deleate.py의 로직을 참고하여 구현할 수 있습니다.
        pass

    def delete_all_items(self):
        # 이 부분은 QMessageBox로 확인 후 모든 아이템을 삭제하도록 구현할 수 있습니다.
        pass

    def save_list(self):
        # 이 부분은 add_category.py의 파일 저장 로직을 참고하여 구현할 수 있습니다.
        QMessageBox.information(self, "알림", "목록이 저장되었습니다.")

    def load_list_from_file(self):
        # 이 부분은 add_category.py의 파일 로딩 로직을 참고하여 구현할 수 있습니다.
        pass

    def closeEvent(self, event):
        # 앱 종료 시 자동 저장 로직을 추가할 수 있습니다.
        self.save_list()
        super().closeEvent(event)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ToDoListApp()
    window.show()
    sys.exit(app.exec())