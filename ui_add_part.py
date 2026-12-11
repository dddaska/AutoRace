# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'add_part.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpinBox, QTextEdit, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(365, 529)
        MainWindow.setMaximumSize(QSize(450, 600))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.titleLabel = QLabel(self.centralwidget)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setGeometry(QRect(20, 10, 101, 16))
        self.layoutWidget = QWidget(self.centralwidget)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(10, 30, 341, 45))
        self.verticalLayout = QVBoxLayout(self.layoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.nameLabel = QLabel(self.layoutWidget)
        self.nameLabel.setObjectName(u"nameLabel")

        self.verticalLayout.addWidget(self.nameLabel)

        self.nameEdit = QLineEdit(self.layoutWidget)
        self.nameEdit.setObjectName(u"nameEdit")

        self.verticalLayout.addWidget(self.nameEdit)

        self.layoutWidget1 = QWidget(self.centralwidget)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(10, 80, 341, 45))
        self.verticalLayout_2 = QVBoxLayout(self.layoutWidget1)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.articleLabel = QLabel(self.layoutWidget1)
        self.articleLabel.setObjectName(u"articleLabel")

        self.verticalLayout_2.addWidget(self.articleLabel)

        self.articleEdit = QLineEdit(self.layoutWidget1)
        self.articleEdit.setObjectName(u"articleEdit")

        self.verticalLayout_2.addWidget(self.articleEdit)

        self.layoutWidget2 = QWidget(self.centralwidget)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(10, 130, 341, 45))
        self.verticalLayout_3 = QVBoxLayout(self.layoutWidget2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.categoryLabel = QLabel(self.layoutWidget2)
        self.categoryLabel.setObjectName(u"categoryLabel")

        self.verticalLayout_3.addWidget(self.categoryLabel)

        self.categoryComboBox = QComboBox(self.layoutWidget2)
        self.categoryComboBox.setObjectName(u"categoryComboBox")

        self.verticalLayout_3.addWidget(self.categoryComboBox)

        self.layoutWidget3 = QWidget(self.centralwidget)
        self.layoutWidget3.setObjectName(u"layoutWidget3")
        self.layoutWidget3.setGeometry(QRect(10, 180, 341, 45))
        self.verticalLayout_4 = QVBoxLayout(self.layoutWidget3)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.manufacturerLabel = QLabel(self.layoutWidget3)
        self.manufacturerLabel.setObjectName(u"manufacturerLabel")

        self.verticalLayout_4.addWidget(self.manufacturerLabel)

        self.manufacturerComboBox = QComboBox(self.layoutWidget3)
        self.manufacturerComboBox.setObjectName(u"manufacturerComboBox")

        self.verticalLayout_4.addWidget(self.manufacturerComboBox)

        self.layoutWidget4 = QWidget(self.centralwidget)
        self.layoutWidget4.setObjectName(u"layoutWidget4")
        self.layoutWidget4.setGeometry(QRect(10, 230, 341, 45))
        self.verticalLayout_5 = QVBoxLayout(self.layoutWidget4)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.priceLable = QLabel(self.layoutWidget4)
        self.priceLable.setObjectName(u"priceLable")

        self.verticalLayout_5.addWidget(self.priceLable)

        self.priceSpinBox = QSpinBox(self.layoutWidget4)
        self.priceSpinBox.setObjectName(u"priceSpinBox")
        self.priceSpinBox.setMaximum(1000000)

        self.verticalLayout_5.addWidget(self.priceSpinBox)

        self.layoutWidget5 = QWidget(self.centralwidget)
        self.layoutWidget5.setObjectName(u"layoutWidget5")
        self.layoutWidget5.setGeometry(QRect(10, 280, 341, 45))
        self.verticalLayout_6 = QVBoxLayout(self.layoutWidget5)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.quantityLabel = QLabel(self.layoutWidget5)
        self.quantityLabel.setObjectName(u"quantityLabel")

        self.verticalLayout_6.addWidget(self.quantityLabel)

        self.quantitySpinBox = QSpinBox(self.layoutWidget5)
        self.quantitySpinBox.setObjectName(u"quantitySpinBox")
        self.quantitySpinBox.setMaximum(100000)

        self.verticalLayout_6.addWidget(self.quantitySpinBox)

        self.layoutWidget6 = QWidget(self.centralwidget)
        self.layoutWidget6.setObjectName(u"layoutWidget6")
        self.layoutWidget6.setGeometry(QRect(10, 430, 341, 45))
        self.verticalLayout_8 = QVBoxLayout(self.layoutWidget6)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.imageLabel = QLabel(self.layoutWidget6)
        self.imageLabel.setObjectName(u"imageLabel")

        self.verticalLayout_8.addWidget(self.imageLabel)

        self.imageEdit = QLineEdit(self.layoutWidget6)
        self.imageEdit.setObjectName(u"imageEdit")

        self.verticalLayout_8.addWidget(self.imageEdit)

        self.layoutWidget7 = QWidget(self.centralwidget)
        self.layoutWidget7.setObjectName(u"layoutWidget7")
        self.layoutWidget7.setGeometry(QRect(10, 480, 341, 31))
        self.horizontalLayout = QHBoxLayout(self.layoutWidget7)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.imageButton = QPushButton(self.layoutWidget7)
        self.imageButton.setObjectName(u"imageButton")

        self.horizontalLayout.addWidget(self.imageButton)

        self.saveButton = QPushButton(self.layoutWidget7)
        self.saveButton.setObjectName(u"saveButton")

        self.horizontalLayout.addWidget(self.saveButton)

        self.cancelButton = QPushButton(self.layoutWidget7)
        self.cancelButton.setObjectName(u"cancelButton")

        self.horizontalLayout.addWidget(self.cancelButton)

        self.layoutWidget8 = QWidget(self.centralwidget)
        self.layoutWidget8.setObjectName(u"layoutWidget8")
        self.layoutWidget8.setGeometry(QRect(10, 330, 341, 94))
        self.verticalLayout_7 = QVBoxLayout(self.layoutWidget8)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.descriptionLabel = QLabel(self.layoutWidget8)
        self.descriptionLabel.setObjectName(u"descriptionLabel")

        self.verticalLayout_7.addWidget(self.descriptionLabel)

        self.descriptionEdit = QTextEdit(self.layoutWidget8)
        self.descriptionEdit.setObjectName(u"descriptionEdit")
        self.descriptionEdit.setMaximumSize(QSize(16777215, 70))

        self.verticalLayout_7.addWidget(self.descriptionEdit)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u0437\u0430\u043f\u0447\u0430\u0441\u0442\u0438 - \u0434\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0438\u0435 \u0437\u0430\u043f\u0447\u0430\u0441\u0442\u0438", None))
        self.titleLabel.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0430\u043d\u043d\u044b\u0435 \u0437\u0430\u043f\u0447\u0430\u0441\u0442\u0438", None))
        self.nameLabel.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.articleLabel.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0440\u0442\u0438\u043a\u0443\u043b", None))
        self.categoryLabel.setText(QCoreApplication.translate("MainWindow", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f", None))
        self.manufacturerLabel.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u043e\u0438\u0437\u0432\u043e\u0434\u0438\u0442\u0435\u043b\u044c", None))
        self.priceLable.setText(QCoreApplication.translate("MainWindow", u"\u0426\u0435\u043d\u0430", None))
        self.quantityLabel.setText(QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.imageLabel.setText(QCoreApplication.translate("MainWindow", u"\u0418\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435", None))
        self.imageButton.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u0437\u043e\u0440", None))
        self.saveButton.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.cancelButton.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
        self.descriptionLabel.setText(QCoreApplication.translate("MainWindow", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
    # retranslateUi

