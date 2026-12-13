import sys
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from PyQt5.QtWebEngineWidgets import *

class Browser(QMainWindow):
    def __init__(self):
        super().__init__()

        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("http://www.google.com"))

        self.setCentralWidget(self.browser)

        # Navigation Bar
        navbar = QToolBar()
        self.addToolBar(navbar)

        # Back Button
        back_btn = QAction('Back', self)
        back_btn.setStatusTip('Back to previous page')
        back_btn.triggered.connect(self.browser.back)
        navbar.addAction(back_btn)

        # Forward Button
        forward_btn = QAction('Forward', self)
        forward_btn.setStatusTip('Forward to next page')
        forward_btn.triggered.connect(self.browser.forward)
        navbar.addAction(forward_btn)

        # Reload Button
        reload_btn = QAction('Reload', self)
        reload_btn.setStatusTip('Reload page')
        reload_btn.triggered.connect(self.browser.reload)
        navbar.addAction(reload_btn)

        # Home Button
        home_btn = QAction('Home', self)
        home_btn.setStatusTip('Go home')
        home_btn.triggered.connect(self.navigate_home)
        navbar.addAction(home_btn)

        # URL Bar
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        navbar.addWidget(self.url_bar)

        # Updating URL bar
        self.browser.urlChanged.connect(self.update_urlbar)

        # Stop Button
        stop_btn = QAction('Stop', self)
        stop_btn.setStatusTip('Stop loading current page')
        stop_btn.triggered.connect(self.browser.stop)
        navbar.addAction(stop_btn)

        # Create "File" menu
        file_menu = self.menuBar().addMenu('File')

        # Add "New Tab" action
        new_tab_action = QAction('New Tab', self)
        new_tab_action.setStatusTip('Open a new tab')
        new_tab_action.triggered.connect(self.add_new_tab)
        file_menu.addAction(new_tab_action)

        # Add "Close Tab" action
        close_tab_action = QAction('Close Tab', self)
        close_tab_action.setStatusTip('Close the current tab')
        close_tab_action.triggered.connect(self.close_current_tab)
        file_menu.addAction(close_tab_action)

        # Add "Exit" action
        exit_action = QAction('Exit', self)
        exit_action.setStatusTip('Exit the application')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Create "Tabs" toolbar
        tabs_toolbar = QToolBar('Tabs')
        self.addToolBar(Qt.BottomToolBarArea, tabs_toolbar)

        # Add tab-related actions to the "Tabs" toolbar
        tabs_toolbar.addAction(new_tab_action)
        tabs_toolbar.addAction(close_tab_action)

        # Set main window properties
        self.setWindowTitle("Python Browser")
        self.setGeometry(100, 100, 800, 600)

    def navigate_home(self):
        self.browser.setUrl(QUrl("http://www.google.com"))

    def navigate_to_url(self):
        q = QUrl(self.url_bar.text())
        if q.scheme() == "":
            q.setScheme("http")

        self.browser.setUrl(q)

    def update_urlbar(self, q):
        self.url_bar.setText(q.toString())
        self.url_bar.setCursorPosition(0)

    def add_new_tab(self):
        new_tab = Browser()
        self.tabs.addTab(new_tab, "New Tab")
        self.tabs.setCurrentIndex(self.tabs.currentIndex() + 1)

    def close_current_tab(self):
        if self.tabs.count() > 1:
            self.tabs.removeTab(self.tabs.currentIndex())
        else:
            self.close()

app = QApplication(sys.argv)
QApplication.setApplicationName("Python Browser")

window = Browser()
window.show()

app.exec_()
