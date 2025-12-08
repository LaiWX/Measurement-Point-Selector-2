import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTabWidget, QListView
from PySide6.QtCore import QStringListModel

class CategoryBrowser(QWidget):
    def __init__(self, categories: dict[str, list[str]], parent=None):
        super().__init__(parent)

        self.setWindowTitle("分类 + 列表示例")

        layout = QVBoxLayout(self)
        tab_widget = QTabWidget()
        layout.addWidget(tab_widget)

        # 为每个分类创建一个独立的 QListView + QStringListModel
        self.models: dict[str, QStringListModel] = {}
        for category, items in categories.items():
            view = QListView()
            model = QStringListModel(items)
            view.setModel(model)

            self.models[category] = model
            tab_widget.addTab(view, category)

if __name__ == "__main__":
    app = QApplication(sys.argv)

    data = {
        "水果": ["苹果", "香蕉", "葡萄", "火龙果"],
        "饮料": ["可乐", "雪碧", "咖啡", "椰汁", "橙汁"],
        "零食": ["薯片", "坚果"],
    }

    w = CategoryBrowser(data)
    w.resize(400, 300)
    w.show()

    sys.exit(app.exec())