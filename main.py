import os
import sys
import tempfile
import win32event
import win32api
import winerror
from PySide6.QtWidgets import QApplication, QMessageBox

def main():
    # 创建 Qt 应用
    app = QApplication(sys.argv)

    # 显示主窗口
    main_window.show()

    # 处理 NUITKA 启动画面反馈
    handle_nuitka_splash_feedback()

    # 创建互斥锁
    mutex_name = "Measurement_Point_Selector_Mutex"
    mutex = win32event.CreateMutex(None, False, mutex_name)
    if win32api.GetLastError() == winerror.ERROR_ALREADY_EXISTS:
        # 如果互斥锁已存在，说明程序已经在运行
        QMessageBox.warning(None, "警告", "程序已经在运行中！\n请不要同时运行多个实例。")
        return

    # 运行应用程序主循环
    sys.exit(app.exec())


def handle_nuitka_splash_feedback():
    """处理 NUITKA 启动画面反馈文件"""
    if "NUITKA_ONEFILE_PARENT" in os.environ:
        splash_filename = os.path.join(
            tempfile.gettempdir(),
            f"onefile_{os.environ['NUITKA_ONEFILE_PARENT']}_splash_feedback.tmp",
        )

        if os.path.exists(splash_filename):
            os.unlink(splash_filename)


if __name__ == "__main__":
    main()
