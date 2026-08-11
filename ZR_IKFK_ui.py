# --------------------------------------------------------------#
#                        ZR IKFK UI     		                #
#                     Author : ZeeliA                           #
#                	  v.2026-07-24-001                		    #
# --------------------------------------------------------------#

# Import modules

import sys

from PySide6 import QtWidgets, QtCore

from PySide6.QtWidgets import *
from PySide6.QtCore import Qt

from ZR_IKFK import *
from ZR_reverse_foot import *


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        self.setWindowTitle('ZR IKFK')
        self.setWindowFlags(Qt.WindowStaysOnTopHint)
        self.ribbon_01 = 5
        self.ribbon_02 = 5
        self.tilt_in_loc = ""
        self.tilt_out_loc = ""
        self.mirror = 0
        self.reverse_foot = 0
        self.ribbon = 0

        layout = QtWidgets.QVBoxLayout(self)

        central_widget = QtWidgets.QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        self.param_groupbox = QtWidgets.QGroupBox('Parameters')
        param_layout = QtWidgets.QVBoxLayout(self)
        self.param_groupbox.setLayout(param_layout)
        side_layout = QtWidgets.QHBoxLayout(self)

        self.left_button = QtWidgets.QRadioButton('Left')
        self.left_button.setChecked(True)
        self.right_button = QtWidgets.QRadioButton('Right')
        self.mirror_button = QtWidgets.QCheckBox('Mirror')
        self.arm_button = QtWidgets.QRadioButton('Arm')
        self.arm_button.setChecked(True)
        self.leg_button = QtWidgets.QRadioButton('Leg')

        side_layout.addWidget(self.left_button, alignment=Qt.AlignmentFlag.AlignLeft)
        side_layout.addWidget(self.right_button, alignment=Qt.AlignmentFlag.AlignRight)
        param_layout.addLayout(side_layout)
        param_layout.addWidget(self.mirror_button, alignment=Qt.AlignmentFlag.AlignHCenter)

        limb_groupbox = QtWidgets.QGroupBox('Limb Type')
        limb_layout = QtWidgets.QHBoxLayout(self)
        limb_groupbox.setLayout(limb_layout)

        limb_layout.addWidget(self.arm_button, alignment=Qt.AlignmentFlag.AlignLeft)
        limb_layout.addWidget(self.leg_button, alignment=Qt.AlignmentFlag.AlignRight)

        features_groupbox = QtWidgets.QGroupBox('Features')
        features_layout = QtWidgets.QVBoxLayout(self)
        features_groupbox.setLayout(features_layout)

        self.reverse_foot_button = QtWidgets.QCheckBox('Reverse Foot')
        self.reverse_foot_button.setCheckable(False)
        self.reverse_foot_button.setToolTip("Reverse foot can only be checked if the limb is a leg")
        self.reverse_foot_button.setStyleSheet("color:grey")
        self.ribbon_button = QtWidgets.QCheckBox('Ribbon')
        options_button = QtWidgets.QPushButton('Options')

        features_layout.addWidget(self.reverse_foot_button)
        features_layout.addWidget(self.ribbon_button)
        features_layout.addWidget(options_button, alignment=Qt.AlignmentFlag.AlignRight)

        confirm_layout = QtWidgets.QHBoxLayout()

        apply_button = QtWidgets.QPushButton('Apply')
        cancel_button = QtWidgets.QPushButton('Cancel')
        confirm_layout.addWidget(apply_button)
        confirm_layout.addWidget(cancel_button)

        layout.addWidget(self.param_groupbox)
        layout.addWidget(limb_groupbox)
        layout.addWidget(features_groupbox)

        layout.addLayout(confirm_layout)

        self.left_button.toggled.connect(self.chosen_side)
        self.right_button.toggled.connect(self.chosen_side)

        self.arm_button.toggled.connect(self.chosen_limb)
        self.leg_button.toggled.connect(self.chosen_limb)

        self.reverse_foot_button.stateChanged.connect(self.features_list)
        self.ribbon_button.stateChanged.connect(self.features_list)
        self.mirror_button.stateChanged.connect(self.features_list)

        options_button.clicked.connect(self.features_options)
        apply_button.clicked.connect(self.on_apply_clicked)
        cancel_button.clicked.connect(self.close)

        # show the window
        self.show()

    def chosen_side(self):

        if self.left_button.isChecked():
            side = "left"

        elif self.right_button.isChecked():
            side = "right"

        return(side)

    def chosen_limb(self):

        if self.arm_button.isChecked():
            limb_type = "arm"
            self.reverse_foot_button.setCheckable(False)
            self.reverse_foot_button.setStyleSheet("color:grey")

        if self.leg_button.isChecked():
            limb_type = "leg"
            self.reverse_foot_button.setCheckable(True)
            self.reverse_foot_button.setStyleSheet("color:#C8C8C8")
            
        return(limb_type)

    def features_list(self):
        mirror_check = self.mirror_button.isChecked()
        if mirror_check:
            self.mirror = 1

        else:
            self.mirror = 0

        reverse_check = self.reverse_foot_button.isChecked()
        if reverse_check:
            self.reverse_foot = 1

        else:
            self.reverse_foot = 0

        ribbon_check = self.ribbon_button.isChecked()
        if ribbon_check:
            self.ribbon = 1

        else:
            self.ribbon = 0
        
    def on_apply_clicked(self):
        print("IKFK loading")
        self.features_list()
        mirror_value = self.mirror
        ribbon_value = self.ribbon
        reverse_value = self.reverse_foot

        ribbon_01_number = self.ribbon_01
        ribbon_02_number = self.ribbon_02

        temp_locators = [self.tilt_in_loc, self.tilt_out_loc]

        side = self.chosen_side()
        limb_type = self.chosen_limb()

        print(side, limb_type, mirror_value, reverse_value, ribbon_value, ribbon_01_number, ribbon_02_number, temp_locators)
        ZR_IKFK(side, limb_type, mirror_value, reverse_value, ribbon_value, ribbon_01_number, ribbon_02_number, temp_locators)
        print("IKFK created")

    def update_data(self):
        print("Number of joints on first ribbon is {}".format(self.ribbon_01))
        print("Number of joints on first ribbon is {}".format(self.ribbon_02))
        print("Tilt In locator is {}".format(self.tilt_in_loc))
        print("Tilt Out locator is {}".format(self.tilt_out_loc))

    def features_options(self):
        dialog = FeaturesOptionsDlg(self)
        side = self.chosen_side()
        dialog.limb_side = side
        print(dialog.limb_side)
        dialog.ribbon_01_SpinBox.setValue(self.ribbon_01)
        dialog.ribbon_02_SpinBox.setValue(self.ribbon_02)
        if dialog.exec():
            self.ribbon_01 = dialog.ribbon_01_SpinBox.value()
            self.ribbon_02 = dialog.ribbon_02_SpinBox.value()
            self.tilt_in_loc = dialog.tilt_in_line.text()
            self.tilt_out_loc = dialog.tilt_out_line.text()
            self.update_data()


class FeaturesOptionsDlg(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super(FeaturesOptionsDlg, self).__init__(parent)

        self.setWindowTitle('IKFK Options')
        
        self.limb_side = "left"

        joint_number_groupbox = QtWidgets.QGroupBox('Joint Number')
        joint_number_layout = QtWidgets.QGridLayout(self)
        joint_number_groupbox.setLayout(joint_number_layout)

        ribbon_01_label = QtWidgets.QLabel("&First ribbon :")
        self.ribbon_01_SpinBox = QtWidgets.QSpinBox()
        ribbon_01_label.setBuddy(self.ribbon_01_SpinBox)
        self.ribbon_01_SpinBox.setAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
        self.ribbon_01_SpinBox.setRange(0, 20)
        ribbon_02_label = QtWidgets.QLabel("&Second ribbon :")
        self.ribbon_02_SpinBox = QtWidgets.QSpinBox()
        ribbon_02_label.setBuddy(self.ribbon_02_SpinBox)
        self.ribbon_02_SpinBox.setAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
        self.ribbon_02_SpinBox.setRange(0, 20)

        reverse_groupbox = QtWidgets.QGroupBox('Reverse Foot Setup')
        reverse_layout = QtWidgets.QGridLayout(self)
        reverse_groupbox.setLayout(reverse_layout)

        self.tilt_in_label = QtWidgets.QLabel('&Tilt In :')
        self.tilt_in_line = QtWidgets.QLineEdit()
        self.tilt_in_label.setBuddy(self.tilt_in_line)
        self.tilt_out_label = QtWidgets.QLabel('&Tilt Out :')
        self.tilt_out_line = QtWidgets.QLineEdit()
        self.tilt_out_label.setBuddy(self.tilt_out_line)
        self.create_loc_button = QtWidgets.QPushButton('Create Locators')
        self.mirror_loc_button = QtWidgets.QPushButton('Mirror Locators')

        self.create_loc_button.clicked.connect(self.on_create_clicked)
        self.mirror_loc_button.clicked.connect(self.on_mirror_loc_clicked)

        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)

        button_layout = QtWidgets.QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(button_box, alignment=Qt.AlignmentFlag.AlignCenter)
        options_layout = QtWidgets.QVBoxLayout()
        joint_number_layout.addWidget(ribbon_01_label, 0, 0)
        joint_number_layout.addWidget(self.ribbon_01_SpinBox, 0, 1)
        joint_number_layout.addWidget(ribbon_02_label, 1, 0)
        joint_number_layout.addWidget(self.ribbon_02_SpinBox, 1, 1)
        options_layout.addWidget(joint_number_groupbox)
        reverse_layout.addWidget(self.tilt_in_label, 0, 0)
        reverse_layout.addWidget(self.tilt_in_line, 0, 1)
        reverse_layout.addWidget(self.tilt_out_label, 1, 0)
        reverse_layout.addWidget(self.tilt_out_line, 1, 1)
        reverse_layout.addWidget(self.create_loc_button, 2, 0)
        reverse_layout.addWidget(self.mirror_loc_button, 2, 1)
        options_layout.addWidget(reverse_groupbox)
        options_layout.addLayout(button_layout)
        self.setLayout(options_layout)
        
    def on_create_clicked(self):
        temp_locators = ZR_temp_loc(self.limb_side)
        tilt_in = temp_locators[0]
        tilt_out = temp_locators[1]
        self.tilt_in_line.setText(f"{tilt_in}")
        self.tilt_out_line.setText(f"{tilt_out}")
        
    def on_mirror_loc_clicked(self):
        temp_locators = ZR_mirror_loc(self.limb_side)
        tilt_in = temp_locators[0]
        tilt_out = temp_locators[1]
        self.tilt_in_line.setText(f"{tilt_in}")
        self.tilt_out_line.setText(f"{tilt_out}")
        


#app = QtWidgets.QApplication(sys.argv)
window = MainWindow()
#sys.exit(app.exec())