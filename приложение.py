import sys
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLineEdit,
    QListWidget,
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

    # 1. Создаём виджеты
    self.input_field = QLineEdit()
    self.input_field.setPlaceholderText("Введите задачу и нажмите Enter...")

    self.add_button = QPushButton("Добавить")
    self.clear_button = QPushButton("Очистить всё")
    self.task_list = QListWidget()

    # 2. Связываем сигналы со слотами
    self.add_button.clicked.connect(self.add_task)
    # Добавление по нажатию Enter в поле ввода
    self.input_field.returnPressed.connect(self.add_task)
    self.clear_button.clicked.connect(self.clear_tasks)
    # Удаление задачи по двойному клику на неё
    self.task_list.itemDoubleClicked.connect(self.remove_task)

    # 3. Компоновка элементов
    # Горизонтальный слой для поля ввода и кнопки «Добавить»
    input_layout = QHBoxLayout()
    input_layout.addWidget(self.input_field)
    input_layout.addWidget(self.add_button)

    # Основной вертикальный слой
    main_layout = QVBoxLayout()
    main_layout.addLayout(input_layout)
    main_layout.addWidget(self.task_list)
    main_layout.addWidget(self.clear_button)

    container = QWidget()
    container.setLayout(main_layout)
    self.setCentralWidget(container)

  def add_task(self):
    text = self.input_field.text().strip()
    if text:
      self.task_list.addItem(text)
      self.input_field.clear()
    else:
      QMessageBox.warning(self, "Пустой ввод", "Сначала введите текст задачи!")

  def remove_task(self, item):
    # Удаляем конкретный элемент из списка по двойному клику
    row = self.task_list.row(item)
    self.task_list.takeItem(row)

  def clear_tasks(self):
    self.task_list.clear()


if __name__ == "__main__":
  app = QApplication(sys.argv)
  window = TodoApp()
  window.show()
  sys.exit(app.exec())