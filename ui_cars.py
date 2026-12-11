# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'cars.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDialog,
    QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QSizePolicy, QTabWidget, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(725, 500)
        Dialog.setMaximumSize(QSize(750, 550))
        self.tabWidget = QTabWidget(Dialog)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(10, 20, 701, 471))
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.titleLabel = QLabel(self.tab)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setGeometry(QRect(300, 10, 81, 16))
        self.brandsTable = QTableWidget(self.tab)
        if (self.brandsTable.columnCount() < 3):
            self.brandsTable.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.brandsTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.brandsTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.brandsTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.brandsTable.setObjectName(u"brandsTable")
        self.brandsTable.setGeometry(QRect(0, 40, 571, 192))
        self.brandsTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.brandsTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.modelsTable = QTableWidget(self.tab)
        if (self.modelsTable.columnCount() < 5):
            self.modelsTable.setColumnCount(5)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.modelsTable.setHorizontalHeaderItem(0, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.modelsTable.setHorizontalHeaderItem(1, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.modelsTable.setHorizontalHeaderItem(2, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.modelsTable.setHorizontalHeaderItem(3, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.modelsTable.setHorizontalHeaderItem(4, __qtablewidgetitem7)
        self.modelsTable.setObjectName(u"modelsTable")
        self.modelsTable.setGeometry(QRect(0, 240, 571, 192))
        self.modelsTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.modelsTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.layoutWidget = QWidget(self.tab)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(580, 170, 111, 56))
        self.verticalLayout_2 = QVBoxLayout(self.layoutWidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.addBrandButton = QPushButton(self.layoutWidget)
        self.addBrandButton.setObjectName(u"addBrandButton")

        self.verticalLayout_2.addWidget(self.addBrandButton)

        self.deleteBrandButton = QPushButton(self.layoutWidget)
        self.deleteBrandButton.setObjectName(u"deleteBrandButton")

        self.verticalLayout_2.addWidget(self.deleteBrandButton)

        self.layoutWidget1 = QWidget(self.tab)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(580, 370, 107, 56))
        self.verticalLayout_3 = QVBoxLayout(self.layoutWidget1)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.addModelButton = QPushButton(self.layoutWidget1)
        self.addModelButton.setObjectName(u"addModelButton")

        self.verticalLayout_3.addWidget(self.addModelButton)

        self.deleteModelButton = QPushButton(self.layoutWidget1)
        self.deleteModelButton.setObjectName(u"deleteModelButton")

        self.verticalLayout_3.addWidget(self.deleteModelButton)

        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.compatibilityTable = QTableWidget(self.tab_2)
        if (self.compatibilityTable.columnCount() < 4):
            self.compatibilityTable.setColumnCount(4)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.compatibilityTable.setHorizontalHeaderItem(0, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.compatibilityTable.setHorizontalHeaderItem(1, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.compatibilityTable.setHorizontalHeaderItem(2, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.compatibilityTable.setHorizontalHeaderItem(3, __qtablewidgetitem11)
        self.compatibilityTable.setObjectName(u"compatibilityTable")
        self.compatibilityTable.setGeometry(QRect(10, 120, 671, 281))
        self.compatibilityTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.compatibilityTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.deleteCompatibilityButton = QPushButton(self.tab_2)
        self.deleteCompatibilityButton.setObjectName(u"deleteCompatibilityButton")
        self.deleteCompatibilityButton.setGeometry(QRect(540, 410, 141, 24))
        self.layoutWidget2 = QWidget(self.tab_2)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(10, 20, 681, 91))
        self.verticalLayout = QVBoxLayout(self.layoutWidget2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.partLabel = QLabel(self.layoutWidget2)
        self.partLabel.setObjectName(u"partLabel")

        self.horizontalLayout.addWidget(self.partLabel)

        self.partComboBox = QComboBox(self.layoutWidget2)
        self.partComboBox.setObjectName(u"partComboBox")

        self.horizontalLayout.addWidget(self.partComboBox)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.modelLabel = QLabel(self.layoutWidget2)
        self.modelLabel.setObjectName(u"modelLabel")

        self.horizontalLayout_2.addWidget(self.modelLabel)

        self.modelComboBox = QComboBox(self.layoutWidget2)
        self.modelComboBox.setObjectName(u"modelComboBox")

        self.horizontalLayout_2.addWidget(self.modelComboBox)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.addCompatibilityButton = QPushButton(self.layoutWidget2)
        self.addCompatibilityButton.setObjectName(u"addCompatibilityButton")

        self.verticalLayout.addWidget(self.addCompatibilityButton)

        self.tabWidget.addTab(self.tab_2, "")

        self.retranslateUi(Dialog)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"\u0410\u0432\u0442\u043e\u0437\u0430\u043f\u0447\u0430\u0441\u0442\u0438 - \u0410\u0432\u0442\u043e\u043c\u043e\u0431\u0438\u043b\u0438 \u0438 \u0441\u043e\u0432\u043c\u0435\u0441\u0442\u0438\u043c\u043e\u0441\u0442\u044c", None))
        self.titleLabel.setText(QCoreApplication.translate("Dialog", u"\u0410\u0432\u0442\u043e\u043c\u043e\u0431\u0438\u043b\u0438", None))
        ___qtablewidgetitem = self.brandsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Dialog", u"ID", None))
        ___qtablewidgetitem1 = self.brandsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Dialog", u"\u041c\u0430\u0440\u043a\u0430", None))
        ___qtablewidgetitem2 = self.brandsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Dialog", u"\u0421\u0442\u0440\u0430\u043d\u0430", None))
        ___qtablewidgetitem3 = self.modelsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Dialog", u"ID", None))
        ___qtablewidgetitem4 = self.modelsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Dialog", u"\u041c\u043e\u0434\u0435\u043b\u044c", None))
        ___qtablewidgetitem5 = self.modelsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Dialog", u"\u0413\u043e\u0434 \u043d\u0430\u0447\u0430\u043b\u0430", None))
        ___qtablewidgetitem6 = self.modelsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Dialog", u"\u0413\u043e\u0434 \u043e\u043a\u043e\u043d\u0447\u0430\u043d\u0438\u044f", None))
        ___qtablewidgetitem7 = self.modelsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("Dialog", u"\u041c\u0430\u0440\u043a\u0430", None))
        self.addBrandButton.setText(QCoreApplication.translate("Dialog", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043c\u0430\u0440\u043a\u0443", None))
        self.deleteBrandButton.setText(QCoreApplication.translate("Dialog", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u043c\u0430\u0440\u043a\u0443", None))
        self.addModelButton.setText(QCoreApplication.translate("Dialog", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043c\u043e\u0434\u0435\u043b\u044c", None))
        self.deleteModelButton.setText(QCoreApplication.translate("Dialog", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u043c\u043e\u0434\u0435\u043b\u044c", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("Dialog", u"\u041c\u0430\u0440\u043a\u0438 \u0438 \u043c\u043e\u0434\u0435\u043b\u0438", None))
        ___qtablewidgetitem8 = self.compatibilityTable.horizontalHeaderItem(0)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("Dialog", u"\u0410\u0440\u0442\u0438\u043a\u0443\u043b", None))
        ___qtablewidgetitem9 = self.compatibilityTable.horizontalHeaderItem(1)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("Dialog", u"\u0417\u0430\u043f\u0447\u0430\u0441\u0442\u044c", None))
        ___qtablewidgetitem10 = self.compatibilityTable.horizontalHeaderItem(2)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("Dialog", u"\u041c\u0430\u0440\u043a\u0430", None))
        ___qtablewidgetitem11 = self.compatibilityTable.horizontalHeaderItem(3)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("Dialog", u"\u041c\u043e\u0434\u0435\u043b\u044c", None))
        self.deleteCompatibilityButton.setText(QCoreApplication.translate("Dialog", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0441\u043e\u0432\u043c\u0435\u0441\u0442\u0438\u043c\u043e\u0441\u0442\u044c", None))
        self.partLabel.setText(QCoreApplication.translate("Dialog", u"\u0417\u0430\u043f\u0447\u0430\u0441\u0442\u044c", None))
        self.modelLabel.setText(QCoreApplication.translate("Dialog", u"\u041c\u043e\u0434\u0435\u043b\u044c \u0430\u0432\u0442\u043e\u043c\u043e\u0431\u0438\u043b\u044f", None))
        self.addCompatibilityButton.setText(QCoreApplication.translate("Dialog", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0441\u043e\u0432\u043c\u0435\u0441\u0442\u0438\u043c\u043e\u0441\u0442\u044c", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("Dialog", u"\u0421\u043e\u0432\u043c\u0435\u0441\u0442\u0438\u043c\u043e\u0441\u0442\u044c", None))
    # retranslateUi

