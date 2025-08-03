from PyQt6.QtWidgets import QApplication, QMainWindow
from login_ui import Ui_MainWindow as LoginUI
from main_ui import Ui_MainWindow as MainUI
from register_ui import Ui_MainWindow as RegisterUI

app = QApplication([])

login_window = QMainWindow()
login_ui = LoginUI()
login_ui.setupUi(login_window)

main_window = QMainWindow()
main_ui = MainUI()
main_ui.setupUi(main_window)

selected_label = {"label": None}

def set_label2_text(label):
    def handler(event):
        main_ui.label_2.setText(label.text())
        main_ui.editLine.setText(label.text())
        selected_label["label"] = label
    return handler

# Use all labels from the scroll area
for lbl in main_ui.scroll_labels:
    lbl.mousePressEvent = set_label2_text(lbl)

def edit_label():
    label = selected_label["label"]
    if label:
        new_text = main_ui.editLine.text()
        label.setText(new_text)
        main_ui.label_2.setText(new_text)

main_ui.editButton.clicked.connect(edit_label)

register_window = QMainWindow()
register_ui = RegisterUI()
register_ui.setupUi(register_window)

def show_main():
    login_window.close()
    main_window.show()

def close_main():
    main_window.close()
    login_window.show()

def close_app():
    app.quit()

def show_register():
    login_window.close()
    register_window.show()

def back_to_login():
    register_window.close()
    login_window.show()

login_ui.pushButton.clicked.connect(show_main)
main_ui.pushButton.clicked.connect(close_main)
main_ui.pushButton_2.clicked.connect(close_app)
login_ui.label_6.mousePressEvent = lambda event: show_register()
register_ui.pushButton_2.clicked.connect(back_to_login)

login_window.show()
app.exec()