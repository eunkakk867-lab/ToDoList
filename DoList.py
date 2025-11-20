import sys
from PyQt6.QtWidgets import QApplication, QMainWindow


class ToDoListApp(QMainWindow):
    """
    To-Do List 애플리케이션의 메인 윈도우 클래스
    """
    def __init__(self):
        super().__init__()

        self.setWindowTitle("To-Do List")  # 윈도우 제목 설정
        self.setGeometry(100, 100, 400, 600)  # 윈도우 위치와 크기 설정 (x, y, width, height)


if __name__ == '__main__':
    app = QApplication(sys.argv) # QApplication 인스턴스 생성
    window = ToDoListApp() # 메인 윈도우 인스턴스 생성
    window.show() # 윈도우 보이기
    sys.exit(app.exec()) # 이벤트 루프 시작