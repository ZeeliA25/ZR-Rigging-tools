#--------------------------------------------------------------#
#                  ZR Make Controler UI                        #
#                     Author : ZeeliA                          #
#                     v.2026-06-30-001                         #
#--------------------------------------------------------------#


# Import modules

import sys


from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QGridLayout, QLabel, QHBoxLayout, \
    QPushButton, QFrame, QLineEdit, QSlider
from PySide6.QtCore import Qt


from ZR_make_controler import *
from ZR_nameCon import *
from ZR_controller_shapes import *


class QHLine(QFrame):
    def __init__(self):
        super(QHLine, self).__init__()
        self.setFrameShape(QFrame.HLine)
        self.setFrameShadow(QFrame.Sunken)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__(parent = None)
        self.init_ui()

        self.setWindowTitle("ZR Make Controllers")
        
        self.size_value = 1

    def init_ui(self):
        
        self.setWindowFlags(Qt.WindowStaysOnTopHint)

        main_layout = QGridLayout()

        layout1 = QVBoxLayout()
        layout1.setContentsMargins(0, 0, 0, 0)
        layout1.setSpacing(10)

        shapes_label = QLabel("Shapes")
        shapes_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        shapes_label.setMaximumHeight(20)
        layout1.addWidget(shapes_label)

        shapes_layout = QGridLayout()
        shapes_layout.setContentsMargins(0, 0, 0, 0)
        shapes_layout.setSpacing(00)

        self.cube_button = QPushButton("Cube", self)
        self.cube_button.setMinimumWidth(100)
        self.sphere_button = QPushButton("Sphere", self)
        self.sphere_button.setMinimumWidth(100)
        self.square_button = QPushButton("Square", self)
        self.square_button.setMinimumWidth(100)
        self.triangle_button = QPushButton("Triangle", self)
        self.triangle_button.setMinimumWidth(100)
        self.stick_button = QPushButton("Stick", self)
        self.stick_button.setMinimumWidth(100)
        self.plus_button = QPushButton("Plus", self)
        self.plus_button.setMinimumWidth(100)
        self.single_arrow_button = QPushButton("Single Arrow", self)
        self.single_arrow_button.setMinimumWidth(100)
        self.cross_arrow_button = QPushButton("Cross Arrow", self)
        self.cross_arrow_button.setMinimumWidth(100)

        shapes_layout.addWidget(self.cube_button, 0, 0)
        shapes_layout.addWidget(self.sphere_button, 0, 1)
        shapes_layout.addWidget(self.square_button, 0, 2)
        shapes_layout.addWidget(self.triangle_button, 0, 3)
        shapes_layout.addWidget(self.stick_button, 1, 0)
        shapes_layout.addWidget(self.plus_button, 1, 1)
        shapes_layout.addWidget(self.single_arrow_button, 1, 2)
        shapes_layout.addWidget(self.cross_arrow_button, 1, 3)

        layout1.addLayout(shapes_layout)

        color_label = QLabel("Color")
        color_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        color_label.setMaximumHeight(20)

        layout1.addWidget(QHLine())
        layout1.addWidget(color_label)

        color_row1 = QHBoxLayout()
        color_row1.setContentsMargins(0, 0, 0, 0)
        color_row1.setSpacing(00)
        color_row2 = QHBoxLayout()
        color_row2.setContentsMargins(0, 0, 0, 0)
        color_row2.setSpacing(00)

        self.deepblue_button = QPushButton("")
        self.deepblue_button.setStyleSheet("background-color: #000360")
        self.blue_button = QPushButton("")
        self.blue_button.setStyleSheet("background-color: #0000ff")
        self.lightblue_button = QPushButton("")
        self.lightblue_button.setStyleSheet("background-color: #65dcff")
        self.purple_button = QPushButton("")
        self.purple_button.setStyleSheet("background-color: #7030a1")
        self.pink_button = QPushButton("")
        self.pink_button.setStyleSheet("background-color: #c900c8")
        self.deepred_button = QPushButton("")
        self.deepred_button.setStyleSheet("background-color: #982600")
        self.red_button = QPushButton("")
        self.red_button.setStyleSheet("background-color: #fe0100")
        self.yellow_button = QPushButton("")
        self.yellow_button.setStyleSheet("background-color: #ffff00")
        self.green_button = QPushButton("")
        self.green_button.setStyleSheet("background-color: #01ff03")
        self.lightgreen_button = QPushButton("")
        self.lightgreen_button.setStyleSheet("background-color: #3fedab")

        color_row1.addWidget(self.deepblue_button)
        color_row1.addWidget(self.blue_button)
        color_row1.addWidget(self.lightblue_button)
        color_row1.addWidget(self.purple_button)
        color_row1.addWidget(self.pink_button)
        color_row2.addWidget(self.deepred_button)
        color_row2.addWidget(self.red_button)
        color_row2.addWidget(self.yellow_button)
        color_row2.addWidget(self.green_button)
        color_row2.addWidget(self.lightgreen_button)


        layout1.addLayout(color_row1)
        layout1.addLayout(color_row2)

        layout1.addWidget(QHLine())

        name_label = QLabel("Name")
        name_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        name_label.setMaximumHeight(20)
        self.name_edit = QLineEdit(parent = self)
        self.name_edit.setMaximumWidth(250)

        layout1.addWidget(name_label)
        layout1.addWidget(self.name_edit)
        
        layout1.addWidget(QHLine())
        
        size_label = QLabel("Size")
        size_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        size_label.setMaximumHeight(20)
        
        layout1.addWidget(size_label)       
        
        size_layout = QHBoxLayout()
        self.size_slider = QSlider(Qt.Orientation.Horizontal)
        self.size_slider.setRange(1,25)
        self.size_result = QLabel("1")
        self.size_result.setMinimumWidth(50)
        self.size_result.setMaximumWidth(50)
        self.size_result.setAlignment(Qt.AlignmentFlag.AlignCenter)
        size_layout.addWidget(self.size_slider)
        size_layout.addWidget(self.size_result)
        
        layout1.addLayout(size_layout)

        layout4 = QVBoxLayout()

        layout4.setContentsMargins(0, 0, 0, 0)
        layout4.setSpacing(00)

        function_label = QLabel("Functions")
        function_label.setMaximumHeight(20)
        function_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        function_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.create_button = QPushButton("Create")
        self.rename_button = QPushButton("Rename")
        self.resize_button = QPushButton("Resize")
        self.mirror_button = QPushButton("Mirror")
        self.replace_button = QPushButton("Replace")
        self.draw_on_top_button = QPushButton("Always Draw on Top")

        layout4.addWidget(function_label)
        layout4.addWidget(self.create_button)
        layout4.addWidget(self.rename_button)
        layout4.addWidget(self.replace_button)
        layout4.addWidget(self.resize_button)
        layout4.addWidget(self.mirror_button)
        layout4.addWidget(self.draw_on_top_button)

        main_layout.addLayout(layout1, 0, 0)
        main_layout.addLayout(layout4, 0, 1, -1, 1)

        widget = QWidget()
        widget.setLayout(main_layout)
        self.setCentralWidget(widget)

        # signals/slots
        self.cube_button.setCheckable(True)
        self.cube_button.setChecked(False)
        self.cube_button.clicked.connect(self.on_cube_clicked)

        self.sphere_button.setCheckable(True)
        self.sphere_button.setChecked(False)
        self.sphere_button.clicked.connect(self.on_sphere_clicked)

        self.square_button.setCheckable(True)
        self.square_button.setChecked(False)
        self.square_button.clicked.connect(self.on_square_clicked)

        self.triangle_button.setCheckable(True)
        self.triangle_button.setChecked(False)
        self.triangle_button.clicked.connect(self.on_triangle_clicked)

        self.stick_button.setCheckable(True)
        self.stick_button.setChecked(False)
        self.stick_button.clicked.connect(self.on_stick_clicked)

        self.plus_button.setCheckable(True)
        self.plus_button.setChecked(False)
        self.plus_button.clicked.connect(self.on_plus_clicked)

        self.single_arrow_button.setCheckable(True)
        self.single_arrow_button.setChecked(False)
        self.single_arrow_button.clicked.connect(self.on_single_arrow_clicked)

        self.cross_arrow_button.setCheckable(True)
        self.cross_arrow_button.setChecked(False)
        self.cross_arrow_button.clicked.connect(self.on_cross_arrow_clicked)

        self.create_button.clicked.connect(self.on_create_button_clicked)
        self.mirror_button.clicked.connect(self.on_mirror_clicked)
        self.replace_button.clicked.connect(self.on_replace_clicked)
        self.draw_on_top_button.clicked.connect(self.on_draw_on_top_clicked)
        self.rename_button.clicked.connect(self.on_rename_clicked)
        self.resize_button.clicked.connect(self.on_resized_clicked)        

        self.deepblue_button.clicked.connect(self.on_deepblue_button_clicked)
        self.blue_button.clicked.connect(self.on_blue_button_clicked)
        self.lightblue_button.clicked.connect(self.on_lightblue_button_clicked)
        self.purple_button.clicked.connect(self.on_purple_button_clicked)
        self.pink_button.clicked.connect(self.on_pink_button_clicked)
        self.deepred_button.clicked.connect(self.on_deepred_button_clicked)
        self.red_button.clicked.connect(self.on_red_button_clicked)
        self.yellow_button.clicked.connect(self.on_yellow_button_clicked)
        self.green_button.clicked.connect(self.on_green_button_clicked)
        self.lightgreen_button.clicked.connect(self.on_lightgreen_button_clicked)
        
        self.size_slider.valueChanged.connect(self.update_size_result)

        # When return is pressed the text typed in the line edit goes to the typed_name function
        self.name_edit.returnPressed.connect(self.typed_name)

    def on_cube_clicked(self):
        if self.cube_button.isChecked() :
            return True

    def on_sphere_clicked(self):
        if self.sphere_button.isChecked() :
            return True

    def on_square_clicked(self):
        if self.square_button.isChecked() :
            return True

    def on_triangle_clicked(self):
        if self.triangle_button.isChecked() :
            return True

    def on_stick_clicked(self):
        if self.stick_button.isChecked() :
            return True

    def on_plus_clicked(self):
        if self.plus_button.isChecked() :
            return True

    def on_single_arrow_clicked(self):
        if self.single_arrow_button.isChecked() :
            return True

    def on_cross_arrow_clicked(self):
        if self.cross_arrow_button.isChecked() :
            return True

    def selected_shape(self):
        cube = self.on_cube_clicked()
        sphere = self.on_sphere_clicked()
        square = self.on_square_clicked()
        triangle = self.on_triangle_clicked()
        stick = self.on_stick_clicked()
        plus = self.on_plus_clicked()
        single_arrow = self.on_single_arrow_clicked()
        cross_arrow = self.on_cross_arrow_clicked()
        if cube == True :
            new_shape = cube_shape
            self.cube_button.setChecked(False)
        elif sphere == True :
            new_shape = sphere_shape
            self.sphere_button.setChecked(False)
        elif square == True :
            new_shape = square_shape
            self.square_button.setChecked(False)
        elif triangle == True :
            new_shape = triangle_shape
            self.triangle_button.setChecked(False)
        elif stick == True :
            new_shape = stick_shape
            self.stick_button.setChecked(False)
        elif plus == True :
            new_shape = plus_shape
            self.plus_button.setChecked(False)
        elif single_arrow == True:
            new_shape = single_arrow_shape
            self.single_arrow_button.setChecked(False)
        elif cross_arrow == True:
            new_shape = cross_arrow_shape
            self.cross_arrow_button.setChecked(False)
        else:
            new_shape = "No shape selected"
        print (new_shape)
        return new_shape

    def typed_name(self):
        #query the inside of the text box
        new_name = self.name_edit.text()
        print(new_name)
        return new_name


    def on_create_button_clicked(self):
        queried_shape = self.selected_shape()
        queried_name = self.typed_name()
        queried_size = self.size_result.text()
        print(queried_shape, queried_name, queried_size)
        ZR_makeControlerSelection(queried_shape, queried_name, float(queried_size))

    def on_mirror_clicked(self):
        ZR_mirror_selection()

    def on_replace_clicked(self):
        queried_shape = self.selected_shape()
        ZR_change_shape_selection(queried_shape)

    def on_draw_on_top_clicked(self):
        ZR_draw_on_top_selection()

    def on_rename_clicked(self):
        queried_name = self.typed_name()
        ZR_rename_selection(queried_name)
        
    def on_resized_clicked(self):
        new_size = self.size_value
        new_size = self.size_result.text()
        print(new_size)
        ZR_resize_ctl(float(new_size))

    def on_deepblue_button_clicked(self):
        new_color = 5
        ZR_change_selection_color(new_color)

    def on_blue_button_clicked(self):
        new_color = 6
        ZR_change_selection_color(new_color)

    def on_lightblue_button_clicked(self):
        new_color = 18
        ZR_change_selection_color(new_color)

    def on_purple_button_clicked(self):
        new_color = 30
        ZR_change_selection_color(new_color)

    def on_pink_button_clicked(self):
        new_color = 9
        ZR_change_selection_color(new_color)

    def on_deepred_button_clicked(self):
        new_color = 4
        ZR_change_selection_color(new_color)

    def on_red_button_clicked(self):
        new_color = 13
        ZR_change_selection_color(new_color)

    def on_yellow_button_clicked(self):
        new_color = 17
        ZR_change_selection_color(new_color)

    def on_green_button_clicked(self):
        new_color = 14
        ZR_change_selection_color(new_color)

    def on_lightgreen_button_clicked(self):
        new_color = 19
        ZR_change_selection_color(new_color)
        
    def update_size_result(self, new_size):
        self.size_value = new_size
        self.size_result.setText(str(new_size))
        

if __name__ == "__main__":
    window = MainWindow()
    window.show()
