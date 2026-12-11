import sys
from database import TaskDatabase
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class TodoApp(QMainWindow):

  def __init__(self):
    super().__init__()

    self.setWindowTitle("Мини-список задач")
    self.resize(350, 400)

    # Подключаем внешний модуль и файл БД
    self.db = TaskDatabase()

    self.input_field = QLineEdit()
    self.input_field.setPlaceholderText("Введите задачу и нажмите Enter...")

    self.add_button = QPushButton("Добавить")
    self.clear_button = QPushButton("Очистить всё")
    self.task_list = QListWidget()

    self.add_button.clicked.connect(self.add_task)
    self.input_field.returnPressed.connect(self.add_task)
    self.clear_button.clicked.connect(self.clear_tasks)
    self.task_list.itemDoubleClicked.connect(self.remove_task)

    input_layout = QHBoxLayout()
    input_layout.addWidget(self.input_field)
    input_layout.addWidget(self.add_button)

    main_layout = QVBoxLayout()
    main_layout.addLayout(input_layout)
    main_layout.addWidget(self.task_list)
    main_layout.addWidget(self.clear_button)

    container = QWidget()
    container.setLayout(main_layout)
    self.setCentralWidget(container)

    self.load_tasks()

  def add_list_item(self, task_id, title):
    item = QListWidgetItem(title)
    item.setData(Qt.ItemDataRole.UserRole, task_id)
    self.task_list.addItem(item)

  def load_tasks(self):
    self.task_list.clear()
    for task_id, title in self.db.get_tasks():
      self.add_list_item(task_id, title)

  def add_task(self):
    text = self.input_field.text().strip()
    if text:
      task_id = self.db.add_task(text)
      self.add_list_item(task_id, text)
      self.input_field.clear()
    else:
      QMessageBox.warning(self, "Пустой ввод", "Сначала введите текст задачи!")

  def remove_task(self, item):
    row = self.task_list.row(item)
    task_id = item.data(Qt.ItemDataRole.UserRole)
    self.db.delete_task(task_id)
    self.task_list.takeItem(row)

  def clear_tasks(self):
    self.db.clear_tasks()
    self.task_list.clear()

  def closeEvent(self, event):
    self.db.close()
    event.accept()


if __name__ == "__main__":
  app = QApplication(sys.argv)
  window = TodoApp()
  window.show()
  sys.exit(app.exec())