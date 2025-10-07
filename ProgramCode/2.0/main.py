import os
import re
import sys
import platform
import datetime
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QProgressBar, 
                             QMessageBox, QDialog, QFrame, QSizePolicy, QGroupBox,
                             QLineEdit, QCheckBox, QTabWidget, QTextEdit, QSpinBox,
                             QComboBox, QGridLayout, QTimeEdit, QDateEdit, QScrollArea)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QDate, QTime
from PyQt5.QtGui import QFont, QPalette, QColor, QIcon

# Windows 10 停止支持时间 (2025年10月14日)
WIN10_END_OF_SUPPORT = datetime(2025, 10, 14, 0, 0, 0)

# 多语言支持
LANGUAGES = {
    "zh_CN": {
        "title": "再见，Windows 10",
        "select_mode": "选择显示模式",
        "select_mode_desc": "请选择您喜欢的消息显示方式：",
        "fullscreen": "全屏蓝色界面",
        "system_popup": "Windows系统提示弹窗",
        "custom_popup": "普通蓝色弹窗",
        "developer_mode": "开发者模式 (F12)",
        "about": "关于",
        "exit_hint": "提示：您可以在程序运行时按ESC键退出",
        "current_time": "准确时间",
        "system_time": "系统时间",
        "end_of_support": "停止支持",
        "system_version": "当前系统版本",
        "countdown_finished": "已停止支持",
        "countdown_days": "天",
        "not_windows10_warning": "您的电脑不是将要停止支持的Windows10",
        "critical_warning_title": "Windows 10 死期已到",
        "critical_warning_content": "现已停止支持，您的电脑处于漏洞危险当中！",
        "goodbye_message": "您的Windows 10系统即将停止支持。\n\n请尽快升级到Windows 11以确保系统安全。",
        "non_windows_warning": "Windows 10即将停止支持。\n\n如果您使用Windows 10，请尽快升级。",
        "end_support_warning": "Windows 10已停止支持！\n\n您的系统不再接收安全更新，处于高危状态！",
        "non_windows_end_warning": "Windows 10已停止支持。\n\n如果您使用Windows 10，请立即升级。",
        "completion_message": "已阅读完所有内容。\n感谢您的使用！",
        "about_title": "关于",
        "about_version": "版本 2.0",
        "about_desc": "这是一个纪念Windows 10停止支持的互动程序。\n\n程序提供了多种方式来展示Windows 10的告别信息，包括全屏蓝色界面、系统风格弹窗和自定义弹窗。",
        "about_features": "主要功能：",
        "about_tech": "技术信息：",
        "about_copyright": "© 2024 Windows 10再见程序开发团队",
        "developer_title": "开发者模式",
        "time_simulation": "时间模拟",
        "system_simulation": "系统模拟",
        "debug_functions": "调试功能",
        "simulate_current_time": "模拟当前时间",
        "simulate_end_time": "模拟停止支持时间",
        "countdown_simulation": "Windows10停止支持倒计时模拟",
        "set_countdown": "设置倒计时",
        "days": "天数",
        "hours": "小时",
        "minutes": "分钟",
        "reset_countdown": "重置倒计时",
        "simulate_system": "模拟系统版本",
        "enable_time_sim": "启用时间模拟",
        "enable_end_sim": "启用停止支持时间模拟",
        "enable_system_sim": "启用系统版本模拟",
        "popup_test": "弹窗测试",
        "warning_test": "警告窗口测试",
        "test_system_popup": "测试系统风格弹窗",
        "test_custom_popup": "测试自定义弹窗",
        "test_fullscreen": "测试全屏窗口",
        "test_multiple_popups": "测试多个弹窗",
        "test_48h_warning": "测试48小时警告",
        "test_end_support": "测试停止支持瞬间",
        "test_non_windows": "测试非Windows系统警告",
        "test_all_warnings": "测试所有警告场景",
        "status_info": "状态信息",
        "apply_settings": "应用设置",
        "reset_settings": "重置设置",
        "close": "关闭",
        "success": "成功",
        "settings_applied": "设置已应用！",
        "settings_reset": "设置已重置！",
        "countdown_set": "已设置倒计时",
        "countdown_reset": "已重置倒计时设置",
        "debug_48h_triggered": "[调试] 已触发48小时警告测试",
        "debug_end_support_triggered": "[调试] 已触发停止支持瞬间测试",
        "debug_non_windows_triggered": "[调试] 已触发非Windows系统警告测试",
        "debug_all_warnings_started": "[调试] 已开始测试所有警告场景",
        "current_settings": "=== 当前设置状态 ===",
        "time_status": "=== 时间状态 ===",
        "status_normal": "状态: 正常",
        "status_ending_soon": "状态: 即将停止支持 (<48小时)",
        "status_ended": "状态: 已停止支持",
        "time_sim_disabled": "模拟时间: 未启用",
        "end_time_sim_disabled": "模拟停止支持时间: 未启用",
        "system_sim_disabled": "模拟系统版本: 未启用"
    },
    "en_US": {
        "title": "Goodbye, Windows 10",
        "select_mode": "Select Display Mode",
        "select_mode_desc": "Please choose your preferred message display method:",
        "fullscreen": "Full Screen Blue Interface",
        "system_popup": "Windows System Popup",
        "custom_popup": "Custom Blue Popup",
        "developer_mode": "Developer Mode (F12)",
        "about": "About",
        "exit_hint": "Tip: You can press ESC to exit during program runtime",
        "current_time": "Current Time",
        "system_time": "System Time",
        "end_of_support": "End of Support",
        "system_version": "Current System Version",
        "countdown_finished": "Support Ended",
        "countdown_days": "days",
        "not_windows10_warning": "Your computer is not a Windows 10 system that will stop support",
        "critical_warning_title": "Windows 10 Has Reached Its End",
        "critical_warning_content": "Support has ended, your computer is at risk of vulnerabilities!",
        "goodbye_message": "Your Windows 10 system is about to stop support.\n\nPlease upgrade to Windows 11 as soon as possible to ensure system security.",
        "non_windows_warning": "Windows 10 is about to stop support.\n\nIf you use Windows 10, please upgrade as soon as possible.",
        "end_support_warning": "Windows 10 has stopped support!\n\nYour system no longer receives security updates and is at high risk!",
        "non_windows_end_warning": "Windows 10 has stopped support.\n\nIf you use Windows 10, please upgrade immediately.",
        "completion_message": "All content has been read.\nThank you for using!",
        "about_title": "About",
        "about_version": "Version 2.0",
        "about_desc": "This is an interactive program commemorating the end of support for Windows 10.\n\nThe program provides multiple ways to display Windows 10's farewell message, including full-screen blue interface, system-style popups, and custom popups.",
        "about_features": "Main Features:",
        "about_tech": "Technical Information:",
        "about_copyright": "© 2024 Windows 10 Goodbye Program Development Team",
        "developer_title": "Developer Mode",
        "time_simulation": "Time Simulation",
        "system_simulation": "System Simulation",
        "debug_functions": "Debug Functions",
        "simulate_current_time": "Simulate Current Time",
        "simulate_end_time": "Simulate End of Support Time",
        "countdown_simulation": "Windows 10 End of Support Countdown Simulation",
        "set_countdown": "Set Countdown",
        "days": "Days",
        "hours": "Hours",
        "minutes": "Minutes",
        "reset_countdown": "Reset Countdown",
        "simulate_system": "Simulate System Version",
        "enable_time_sim": "Enable Time Simulation",
        "enable_end_sim": "Enable End of Support Time Simulation",
        "enable_system_sim": "Enable System Version Simulation",
        "popup_test": "Popup Test",
        "warning_test": "Warning Window Test",
        "test_system_popup": "Test System Style Popup",
        "test_custom_popup": "Test Custom Popup",
        "test_fullscreen": "Test Fullscreen Window",
        "test_multiple_popups": "Test Multiple Popups",
        "test_48h_warning": "Test 48-Hour Warning",
        "test_end_support": "Test End of Support Moment",
        "test_non_windows": "Test Non-Windows System Warning",
        "test_all_warnings": "Test All Warning Scenarios",
        "status_info": "Status Information",
        "apply_settings": "Apply Settings",
        "reset_settings": "Reset Settings",
        "close": "Close",
        "success": "Success",
        "settings_applied": "Settings applied!",
        "settings_reset": "Settings reset!",
        "countdown_set": "Countdown set",
        "countdown_reset": "Countdown settings reset",
        "debug_48h_triggered": "[Debug] 48-hour warning test triggered",
        "debug_end_support_triggered": "[Debug] End of support moment test triggered",
        "debug_non_windows_triggered": "[Debug] Non-Windows system warning test triggered",
        "debug_all_warnings_started": "[Debug] Started testing all warning scenarios",
        "current_settings": "=== Current Settings Status ===",
        "time_status": "=== Time Status ===",
        "status_normal": "Status: Normal",
        "status_ending_soon": "Status: Ending Soon (<48 hours)",
        "status_ended": "Status: Support Ended",
        "time_sim_disabled": "Simulated Time: Disabled",
        "end_time_sim_disabled": "Simulated End Time: Disabled",
        "system_sim_disabled": "Simulated System Version: Disabled"
    }
}

class AboutWindow(QDialog):
    """关于窗口"""
    def __init__(self, parent=None, language="zh_CN"):
        super().__init__(parent)
        self.language = language
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle(self.tr("about_title"))
        self.setFixedSize(400, 500)
        
        # 居中显示
        self.center()
        
        # 设置窗口样式
        self.setStyleSheet("""
            QDialog {
                background-color: white;
            }
        """)
        
        # 创建布局
        layout = QVBoxLayout(self)
        
        # 程序图标/标题
        title_frame = QFrame()
        title_frame.setStyleSheet("background-color: #0078d7;")
        title_layout = QVBoxLayout(title_frame)
        
        # 程序图标
        icon_label = QLabel("🖥️")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 48px;
                margin: 10px;
            }
        """)
        title_layout.addWidget(icon_label)
        
        # 程序标题
        title_label = QLabel(self.tr("title"))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 24px;
                font-weight: bold;
                margin: 10px;
            }
        """)
        title_layout.addWidget(title_label)
        
        # 版本信息
        version_label = QLabel(self.tr("about_version"))
        version_label.setAlignment(Qt.AlignCenter)
        version_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 14px;
                margin: 5px;
            }
        """)
        title_layout.addWidget(version_label)
        
        layout.addWidget(title_frame)
        
        # 内容区域
        content_frame = QFrame()
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(20, 20, 20, 20)
        
        # 程序描述
        desc_label = QLabel(self.tr("about_desc"))
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("""
            QLabel {
                color: #333333;
                font-size: 12px;
                margin: 10px;
            }
        """)
        content_layout.addWidget(desc_label)
        
        # 功能列表
        features_label = QLabel(self.tr("about_features"))
        features_label.setStyleSheet("""
            QLabel {
                color: #0078d7;
                font-size: 14px;
                font-weight: bold;
                margin-top: 15px;
            }
        """)
        content_layout.addWidget(features_label)
        
        features_text = QTextEdit()
        features_text.setReadOnly(True)
        if self.language == "zh_CN":
            features_text.setPlainText(
                "• 三种显示模式：全屏蓝色界面、系统风格弹窗、自定义弹窗\n"
                "• 实时时间显示和Windows 10停止支持倒计时\n"
                "• 系统版本检测和自动警告功能\n"
                "• 开发者模式，支持时间模拟和调试\n"
                "• 多种警告场景模拟\n"
                "• 完整的文件读写功能\n"
                "• 多语言支持（中文/英文）"
            )
        else:
            features_text.setPlainText(
                "• Three display modes: Full screen blue interface, system style popups, custom popups\n"
                "• Real-time time display and Windows 10 end of support countdown\n"
                "• System version detection and automatic warning function\n"
                "• Developer mode, supports time simulation and debugging\n"
                "• Multiple warning scenario simulations\n"
                "• Complete file read and write function\n"
                "• Multi-language support (Chinese/English)"
            )
        features_text.setStyleSheet("""
            QTextEdit {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 5px;
                padding: 10px;
                font-size: 11px;
                margin: 5px;
            }
        """)
        features_text.setFixedHeight(120)
        content_layout.addWidget(features_text)
        
        # 技术信息
        tech_label = QLabel(self.tr("about_tech"))
        tech_label.setStyleSheet("""
            QLabel {
                color: #0078d7;
                font-size: 14px;
                font-weight: bold;
                margin-top: 15px;
            }
        """)
        content_layout.addWidget(tech_label)
        
        tech_text = QTextEdit()
        tech_text.setReadOnly(True)
        if self.language == "zh_CN":
            tech_text.setPlainText(
                f"开发语言：Python 3.x\n"
                f"GUI框架：PyQt5\n"
                f"支持系统：Windows 10/11, macOS, Linux\n"
                f"最后更新：{datetime.now().strftime('%Y-%m-%d')}\n"
                f"Windows 10停止支持：{WIN10_END_OF_SUPPORT.strftime('%Y-%m-%d')}"
            )
        else:
            tech_text.setPlainText(
                f"Development Language: Python 3.x\n"
                f"GUI Framework: PyQt5\n"
                f"Supported Systems: Windows 10/11, macOS, Linux\n"
                f"Last Update: {datetime.now().strftime('%Y-%m-%d')}\n"
                f"Windows 10 End of Support: {WIN10_END_OF_SUPPORT.strftime('%Y-%m-%d')}"
            )
        tech_text.setStyleSheet("""
            QTextEdit {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 5px;
                padding: 10px;
                font-size: 11px;
                margin: 5px;
            }
        """)
        tech_text.setFixedHeight(100)
        content_layout.addWidget(tech_text)
        
        # 版权信息
        copyright_label = QLabel(self.tr("about_copyright"))
        copyright_label.setAlignment(Qt.AlignCenter)
        copyright_label.setStyleSheet("""
            QLabel {
                color: #666666;
                font-size: 10px;
                margin-top: 15px;
            }
        """)
        content_layout.addWidget(copyright_label)
        
        layout.addWidget(content_frame)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        close_btn = QPushButton(self.tr("close"))
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d7;
                color: white;
                border: none;
                padding: 8px 20px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
        """)
        close_btn.clicked.connect(self.close)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
    
    def tr(self, text_key):
        """翻译文本"""
        return LANGUAGES[self.language].get(text_key, text_key)
    
    def center(self):
        """窗口居中显示"""
        screen = QApplication.primaryScreen().geometry()
        size = self.geometry()
        self.move((screen.width() - size.width()) // 2, 
                  (screen.height() - size.height()) // 2)


class CriticalWarningWindow(QMainWindow):
    """严重警告全屏窗口"""
    def __init__(self, language="zh_CN"):
        super().__init__()
        self.language = language
        self.init_ui()
    
    def init_ui(self):
        # 设置全屏
        self.showFullScreen()
        
        # 设置蓝色背景
        self.setStyleSheet("background-color: #0078d7;")
        
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        layout.setAlignment(Qt.AlignCenter)
        
        # 警告图标
        warning_icon = QLabel("⚠️")
        warning_icon.setAlignment(Qt.AlignCenter)
        warning_icon.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 72px;
                margin: 20px;
            }
        """)
        layout.addWidget(warning_icon)
        
        # 警告标题
        title_label = QLabel(self.tr("critical_warning_title"))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 48px;
                font-weight: bold;
                margin: 20px;
            }
        """)
        layout.addWidget(title_label)
        
        # 警告内容
        content_label = QLabel(self.tr("critical_warning_content"))
        content_label.setAlignment(Qt.AlignCenter)
        content_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 32px;
                margin: 20px;
            }
        """)
        layout.addWidget(content_label)
        
        # 关闭按钮
        close_btn = QPushButton("ESC" if self.language == "en_US" else "关闭 (ESC)")
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #0078d7;
                border: none;
                padding: 15px 30px;
                font-size: 18px;
                font-weight: bold;
                margin: 40px;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
            }
        """)
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)
    
    def tr(self, text_key):
        """翻译文本"""
        return LANGUAGES[self.language].get(text_key, text_key)
    
    def keyPressEvent(self, event):
        """键盘事件处理"""
        if event.key() == Qt.Key_Escape:
            self.close()


class DeveloperModeWindow(QDialog):
    """开发者模式窗口"""
    def __init__(self, parent_app=None, language="zh_CN"):
        super().__init__()
        self.parent_app = parent_app
        self.language = language
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle(self.tr("developer_title"))
        self.setFixedSize(650, 750)  # 增加宽度和高度以容纳更多选项
        
        # 居中显示
        self.center()
        
        # 创建标签页
        tabs = QTabWidget()
        
        # 时间模拟标签页
        time_tab = QWidget()
        time_layout = QVBoxLayout(time_tab)
        
        # 当前时间模拟
        current_time_group = QGroupBox(self.tr("simulate_current_time"))
        current_time_layout = QGridLayout(current_time_group)
        
        current_time_layout.addWidget(QLabel(self.tr("simulate_current_time") + ":"), 0, 0)
        self.sim_date_edit = QDateEdit()
        self.sim_date_edit.setDate(QDate.currentDate())
        current_time_layout.addWidget(self.sim_date_edit, 0, 1)
        
        self.sim_time_edit = QTimeEdit()
        self.sim_time_edit.setTime(QTime.currentTime())
        current_time_layout.addWidget(self.sim_time_edit, 0, 2)
        
        self.enable_time_sim = QCheckBox(self.tr("enable_time_sim"))
        current_time_layout.addWidget(self.enable_time_sim, 1, 0, 1, 3)
        
        time_layout.addWidget(current_time_group)
        
        # 停止支持时间模拟
        support_time_group = QGroupBox(self.tr("simulate_end_time"))
        support_time_layout = QGridLayout(support_time_group)
        
        support_time_layout.addWidget(QLabel(self.tr("simulate_end_time") + ":"), 0, 0)
        self.sim_end_date_edit = QDateEdit()
        self.sim_end_date_edit.setDate(QDate(2025, 10, 14))
        support_time_layout.addWidget(self.sim_end_date_edit, 0, 1)
        
        self.sim_end_time_edit = QTimeEdit()
        self.sim_end_time_edit.setTime(QTime(0, 0, 0))
        support_time_layout.addWidget(self.sim_end_time_edit, 0, 2)
        
        self.enable_end_sim = QCheckBox(self.tr("enable_end_sim"))
        support_time_layout.addWidget(self.enable_end_sim, 1, 0, 1, 3)
        
        time_layout.addWidget(support_time_group)
        
        # Windows10停止支持倒计时模拟
        countdown_group = QGroupBox(self.tr("countdown_simulation"))
        countdown_layout = QGridLayout(countdown_group)
        
        countdown_layout.addWidget(QLabel(self.tr("set_countdown") + ":"), 0, 0)
        
        self.countdown_days = QSpinBox()
        self.countdown_days.setRange(0, 365)
        self.countdown_days.setValue(0)
        countdown_layout.addWidget(QLabel(self.tr("days") + ":"), 0, 1)
        countdown_layout.addWidget(self.countdown_days, 0, 2)
        
        self.countdown_hours = QSpinBox()
        self.countdown_hours.setRange(0, 23)
        self.countdown_hours.setValue(0)
        countdown_layout.addWidget(QLabel(self.tr("hours") + ":"), 1, 1)
        countdown_layout.addWidget(self.countdown_hours, 1, 2)
        
        self.countdown_minutes = QSpinBox()
        self.countdown_minutes.setRange(0, 59)
        self.countdown_minutes.setValue(0)
        countdown_layout.addWidget(QLabel(self.tr("minutes") + ":"), 2, 1)
        countdown_layout.addWidget(self.countdown_minutes, 2, 2)
        
        countdown_btn_layout = QHBoxLayout()
        
        set_countdown_btn = QPushButton(self.tr("set_countdown"))
        set_countdown_btn.clicked.connect(self.set_countdown)
        countdown_btn_layout.addWidget(set_countdown_btn)
        
        reset_countdown_btn = QPushButton(self.tr("reset_countdown"))
        reset_countdown_btn.clicked.connect(self.reset_countdown)
        countdown_btn_layout.addWidget(reset_countdown_btn)
        
        countdown_layout.addLayout(countdown_btn_layout, 3, 0, 1, 3)
        
        time_layout.addWidget(countdown_group)
        
        # 系统版本模拟
        system_tab = QWidget()
        system_layout = QVBoxLayout(system_tab)
        
        system_group = QGroupBox(self.tr("simulate_system"))
        system_group_layout = QGridLayout(system_group)
        
        system_group_layout.addWidget(QLabel(self.tr("simulate_system") + ":"), 0, 0)
        self.system_combo = QComboBox()
        if self.language == "zh_CN":
            self.system_combo.addItems([
                "Windows 10 家庭版",
                "Windows 10 专业版", 
                "Windows 10 企业版",
                "Windows 10 教育版",
                "Windows 11 家庭版",
                "Windows 11 专业版",
                "macOS",
                "Linux"
            ])
        else:
            self.system_combo.addItems([
                "Windows 10 Home",
                "Windows 10 Pro", 
                "Windows 10 Enterprise",
                "Windows 10 Education",
                "Windows 11 Home",
                "Windows 11 Pro",
                "macOS",
                "Linux"
            ])
        system_group_layout.addWidget(self.system_combo, 0, 1)
        
        self.enable_system_sim = QCheckBox(self.tr("enable_system_sim"))
        system_group_layout.addWidget(self.enable_system_sim, 1, 0, 1, 2)
        
        system_layout.addWidget(system_group)
        
        # 调试功能标签页
        debug_tab = QWidget()
        debug_layout = QVBoxLayout(debug_tab)
        
        # 弹窗测试
        popup_group = QGroupBox(self.tr("popup_test"))
        popup_layout = QGridLayout(popup_group)
        
        test_system_btn = QPushButton(self.tr("test_system_popup"))
        test_system_btn.clicked.connect(self.test_system_popup)
        popup_layout.addWidget(test_system_btn, 0, 0)
        
        test_custom_btn = QPushButton(self.tr("test_custom_popup"))
        test_custom_btn.clicked.connect(self.test_custom_popup)
        popup_layout.addWidget(test_custom_btn, 0, 1)
        
        test_fullscreen_btn = QPushButton(self.tr("test_fullscreen"))
        test_fullscreen_btn.clicked.connect(self.test_fullscreen)
        popup_layout.addWidget(test_fullscreen_btn, 1, 0)
        
        test_multiple_btn = QPushButton(self.tr("test_multiple_popups"))
        test_multiple_btn.clicked.connect(self.test_multiple_popups)
        popup_layout.addWidget(test_multiple_btn, 1, 1)
        
        debug_layout.addWidget(popup_group)
        
        # 警告窗口测试
        warning_group = QGroupBox(self.tr("warning_test"))
        warning_layout = QGridLayout(warning_group)
        
        # 48小时警告测试
        test_48h_btn = QPushButton(self.tr("test_48h_warning"))
        test_48h_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffc107;
                color: black;
                border: none;
                padding: 8px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #e0a800;
            }
        """)
        test_48h_btn.clicked.connect(self.test_48h_warning)
        warning_layout.addWidget(test_48h_btn, 0, 0)
        
        # 停止支持瞬间测试
        test_end_support_btn = QPushButton(self.tr("test_end_support"))
        test_end_support_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border: none;
                padding: 8px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        test_end_support_btn.clicked.connect(self.test_end_support)
        warning_layout.addWidget(test_end_support_btn, 0, 1)
        
        # 非Windows系统测试
        test_non_windows_btn = QPushButton(self.tr("test_non_windows"))
        test_non_windows_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                padding: 8px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)
        test_non_windows_btn.clicked.connect(self.test_non_windows)
        warning_layout.addWidget(test_non_windows_btn, 1, 0)
        
        # 快速测试所有警告
        test_all_btn = QPushButton(self.tr("test_all_warnings"))
        test_all_btn.setStyleSheet("""
            QPushButton {
                background-color: #6610f2;
                color: white;
                border: none;
                padding: 8px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #560bd0;
            }
        """)
        test_all_btn.clicked.connect(self.test_all_warnings)
        warning_layout.addWidget(test_all_btn, 1, 1)
        
        debug_layout.addWidget(warning_group)
        
        # 状态信息
        status_group = QGroupBox(self.tr("status_info"))
        status_layout = QVBoxLayout(status_group)
        
        self.status_text = QTextEdit()
        self.status_text.setReadOnly(True)
        status_layout.addWidget(self.status_text)
        
        debug_layout.addWidget(status_group)
        
        # 添加到标签页
        tabs.addTab(time_tab, self.tr("time_simulation"))
        tabs.addTab(system_tab, self.tr("system_simulation"))
        tabs.addTab(debug_tab, self.tr("debug_functions"))
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        apply_btn = QPushButton(self.tr("apply_settings"))
        apply_btn.clicked.connect(self.apply_settings)
        button_layout.addWidget(apply_btn)
        
        reset_btn = QPushButton(self.tr("reset_settings"))
        reset_btn.clicked.connect(self.reset_settings)
        button_layout.addWidget(reset_btn)
        
        close_btn = QPushButton(self.tr("close"))
        close_btn.clicked.connect(self.close)
        button_layout.addWidget(close_btn)
        
        # 主布局
        main_layout = QVBoxLayout()
        main_layout.addWidget(tabs)
        main_layout.addLayout(button_layout)
        
        self.setLayout(main_layout)
        
        # 更新状态信息
        self.update_status()
    
    def tr(self, text_key):
        """翻译文本"""
        return LANGUAGES[self.language].get(text_key, text_key)
    
    def center(self):
        """窗口居中显示"""
        screen = QApplication.primaryScreen().geometry()
        size = self.geometry()
        self.move((screen.width() - size.width()) // 2, 
                  (screen.height() - size.height()) // 2)
    
    def set_countdown(self):
        """设置Windows10停止支持倒计时"""
        days = self.countdown_days.value()
        hours = self.countdown_hours.value()
        minutes = self.countdown_minutes.value()
        
        # 计算模拟的停止支持时间
        countdown_time = datetime.now() + timedelta(days=days, hours=hours, minutes=minutes)
        self.parent_app.simulated_end_time = countdown_time
        
        # 启动倒计时定时器
        total_seconds = days * 24 * 3600 + hours * 3600 + minutes * 60
        QTimer.singleShot(total_seconds * 1000, self.countdown_finished)
        
        # 更新状态信息
        self.update_status()
        
        QMessageBox.information(self, self.tr("success"), 
                               f"{self.tr('countdown_set')}: {days}{self.tr('days')} {hours}{self.tr('hours')} {minutes}{self.tr('minutes')}")
    
    def countdown_finished(self):
        """倒计时结束后的处理"""
        # 根据系统类型触发相应的警告
        if self.parent_app.is_windows10():
            # 如果是Windows 10系统
            if hasattr(self.parent_app, 'simulated_end_time') and self.parent_app.simulated_end_time:
                current_time = self.parent_app.get_current_time()
                end_time = self.parent_app.get_end_of_support_time()
                time_diff = end_time - current_time
                
                if time_diff.total_seconds() <= 48 * 3600 and time_diff.total_seconds() > 0:
                    # 距离停止支持不足48小时
                    QMessageBox.information(self, self.tr("title"), self.tr("goodbye_message"))
                elif time_diff.total_seconds() <= 0:
                    # 已经停止支持
                    for i in range(10):
                        QMessageBox.warning(self, self.tr("title"), 
                                          f"{self.tr('end_support_warning')} ({i+1}/10)")
                    
                    # 3秒后显示全屏蓝色窗口
                    QTimer.singleShot(3000, self.show_critical_warning)
        else:
            # 非Windows系统
            for i in range(5):
                QMessageBox.information(self, self.tr("title"), 
                                       f"{self.tr('non_windows_end_warning')} ({i+1}/5)")
    
    def show_critical_warning(self):
        """显示严重警告全屏窗口"""
        self.critical_window = CriticalWarningWindow(self.language)
        self.critical_window.show()
    
    def reset_countdown(self):
        """重置倒计时设置"""
        self.countdown_days.setValue(0)
        self.countdown_hours.setValue(0)
        self.countdown_minutes.setValue(0)
        self.parent_app.simulated_end_time = None
        
        # 更新状态信息
        self.update_status()
        
        QMessageBox.information(self, self.tr("success"), self.tr("countdown_reset"))
    
    def apply_settings(self):
        """应用设置"""
        # 时间模拟设置
        if self.enable_time_sim.isChecked():
            sim_date = self.sim_date_edit.date().toPyDate()
            sim_time = self.sim_time_edit.time().toPyTime()
            self.parent_app.simulated_time = datetime.combine(sim_date, sim_time)
        else:
            self.parent_app.simulated_time = None
            
        # 停止支持时间模拟
        if self.enable_end_sim.isChecked():
            sim_end_date = self.sim_end_date_edit.date().toPyDate()
            sim_end_time = self.sim_end_time_edit.time().toPyTime()
            self.parent_app.simulated_end_time = datetime.combine(sim_end_date, sim_end_time)
        else:
            # 如果没有启用停止支持时间模拟，但设置了倒计时，则保留倒计时设置
            if not hasattr(self.parent_app, 'simulated_end_time') or self.parent_app.simulated_end_time is None:
                self.parent_app.simulated_end_time = None
            
        # 系统版本模拟
        if self.enable_system_sim.isChecked():
            self.parent_app.simulated_system = self.system_combo.currentText()
        else:
            self.parent_app.simulated_system = None
            
        self.update_status()
        QMessageBox.information(self, self.tr("success"), self.tr("settings_applied"))
    
    def reset_settings(self):
        """重置设置"""
        self.enable_time_sim.setChecked(False)
        self.sim_date_edit.setDate(QDate.currentDate())
        self.sim_time_edit.setTime(QTime.currentTime())
        
        self.enable_end_sim.setChecked(False)
        self.sim_end_date_edit.setDate(QDate(2025, 10, 14))
        self.sim_end_time_edit.setTime(QTime(0, 0, 0))
        
        self.enable_system_sim.setChecked(False)
        self.system_combo.setCurrentIndex(0)
        
        self.countdown_days.setValue(0)
        self.countdown_hours.setValue(0)
        self.countdown_minutes.setValue(0)
        
        self.parent_app.simulated_time = None
        self.parent_app.simulated_end_time = None
        self.parent_app.simulated_system = None
        
        self.update_status()
        QMessageBox.information(self, self.tr("success"), self.tr("settings_reset"))
    
    def update_status(self):
        """更新状态信息"""
        status = []
        status.append(self.tr("current_settings"))
        
        if self.parent_app.simulated_time:
            if self.language == "zh_CN":
                status.append(f"模拟时间: {self.parent_app.simulated_time}")
            else:
                status.append(f"Simulated Time: {self.parent_app.simulated_time}")
        else:
            status.append(self.tr("time_sim_disabled"))
            
        if self.parent_app.simulated_end_time:
            if self.language == "zh_CN":
                status.append(f"模拟停止支持时间: {self.parent_app.simulated_end_time}")
            else:
                status.append(f"Simulated End Time: {self.parent_app.simulated_end_time}")
        else:
            status.append(self.tr("end_time_sim_disabled"))
            
        if self.parent_app.simulated_system:
            if self.language == "zh_CN":
                status.append(f"模拟系统版本: {self.parent_app.simulated_system}")
            else:
                status.append(f"Simulated System: {self.parent_app.simulated_system}")
        else:
            status.append(self.tr("system_sim_disabled"))
            
        # 计算时间差
        current_time = self.parent_app.get_current_time()
        end_time = self.parent_app.get_end_of_support_time()
        time_diff = end_time - current_time
        
        status.append(f"\n{self.tr('time_status')}")
        if self.language == "zh_CN":
            status.append(f"当前时间: {current_time}")
            status.append(f"停止支持时间: {end_time}")
            status.append(f"剩余时间: {time_diff}")
        else:
            status.append(f"Current Time: {current_time}")
            status.append(f"End of Support: {end_time}")
            status.append(f"Time Remaining: {time_diff}")
        
        if time_diff.total_seconds() <= 0:
            status.append(self.tr("status_ended"))
        elif time_diff.total_seconds() <= 48 * 3600:  # 48小时
            status.append(self.tr("status_ending_soon"))
        else:
            status.append(self.tr("status_normal"))
            
        self.status_text.setText("\n".join(status))
    
    def test_system_popup(self):
        """测试系统风格弹窗"""
        if self.language == "zh_CN":
            QMessageBox.information(self, "测试弹窗", "这是一个系统风格弹窗测试")
        else:
            QMessageBox.information(self, "Test Popup", "This is a system style popup test")
    
    def test_custom_popup(self):
        """测试自定义弹窗"""
        if hasattr(self.parent_app, 'custom_dialog') and self.parent_app.custom_dialog.isVisible():
            self.parent_app.custom_dialog.close()
            
        self.parent_app.custom_dialog = CustomDialog(language=self.language)
        if self.language == "zh_CN":
            self.parent_app.custom_dialog.update_content(
                "这是一个自定义弹窗测试内容", 
                "进度: 1/1", 
                100
            )
        else:
            self.parent_app.custom_dialog.update_content(
                "This is a custom popup test content", 
                "Progress: 1/1", 
                100
            )
        self.parent_app.custom_dialog.show()
    
    def test_fullscreen(self):
        """测试全屏窗口"""
        if hasattr(self.parent_app, 'fullscreen_window') and self.parent_app.fullscreen_window.isVisible():
            self.parent_app.fullscreen_window.close()
            
        self.parent_app.fullscreen_window = FullscreenWindow(language=self.language)
        if self.language == "zh_CN":
            self.parent_app.fullscreen_window.update_content(
                "这是一个全屏窗口测试内容", 
                "进度: 1/1", 
                100
            )
        else:
            self.parent_app.fullscreen_window.update_content(
                "This is a fullscreen window test content", 
                "Progress: 1/1", 
                100
            )
        self.parent_app.fullscreen_window.show()
    
    def test_multiple_popups(self):
        """测试多个弹窗"""
        for i in range(5):
            if self.language == "zh_CN":
                QMessageBox.information(self, f"测试弹窗 {i+1}", f"这是第 {i+1} 个测试弹窗")
            else:
                QMessageBox.information(self, f"Test Popup {i+1}", f"This is the {i+1} test popup")
    
    def test_48h_warning(self):
        """测试48小时警告"""
        QMessageBox.information(self, self.tr("title"), self.tr("goodbye_message"))
        
        # 更新状态信息
        self.status_text.append(f"\n{self.tr('debug_48h_triggered')}")
    
    def test_end_support(self):
        """测试停止支持瞬间"""
        # 显示10个系统风格弹窗
        for i in range(10):
            QMessageBox.warning(self, self.tr("title"), 
                              f"{self.tr('end_support_warning')} ({i+1}/10)")
        
        # 3秒后显示全屏蓝色窗口
        QTimer.singleShot(3000, self.show_critical_warning)
        
        # 更新状态信息
        self.status_text.append(f"\n{self.tr('debug_end_support_triggered')}")
    
    def test_non_windows(self):
        """测试非Windows系统警告"""
        # 显示5个系统风格弹窗
        for i in range(5):
            QMessageBox.information(self, self.tr("title"), 
                                   f"{self.tr('non_windows_end_warning')} ({i+1}/5)")
        
        # 更新状态信息
        self.status_text.append(f"\n{self.tr('debug_non_windows_triggered')}")
    
    def test_all_warnings(self):
        """测试所有警告场景"""
        # 先测试48小时警告
        self.test_48h_warning()
        
        # 5秒后测试停止支持瞬间
        QTimer.singleShot(5000, self.test_end_support)
        
        # 15秒后测试非Windows系统警告
        QTimer.singleShot(15000, self.test_non_windows)
        
        # 更新状态信息
        self.status_text.append(f"\n{self.tr('debug_all_warnings_started')}")


class ModeSelectionWindow(QMainWindow):
    """模式选择窗口"""
    mode_selected = pyqtSignal(str)
    
    def __init__(self, parent_app=None, language="zh_CN"):
        super().__init__()
        self.parent_app = parent_app
        self.language = language
        self.init_ui()
        
        # 设置定时器更新时间
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time_display)
        self.timer.start(1000)  # 每秒更新一次
        
        # 初始更新时间显示
        self.update_time_display()
    
    def init_ui(self):
        self.setWindowTitle(self.tr("title"))
        self.setFixedSize(550, 650)  # 增加窗口高度以容纳关于按钮
        
        # 居中显示
        self.center()
        
        # 设置窗口背景色
        self.setStyleSheet("background-color: white;")
        
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建布局
        layout = QVBoxLayout(central_widget)
        
        # 时间显示区域 - 使用滚动区域确保完整显示
        time_scroll = QScrollArea()
        time_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        time_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        time_scroll.setWidgetResizable(True)
        time_scroll.setMaximumHeight(180)  # 限制高度
        
        time_frame = QFrame()
        time_frame.setFrameStyle(QFrame.Box)
        time_frame.setStyleSheet("""
            QFrame {
                border: 2px solid #0078d7;
                border-radius: 5px;
                margin: 5px;
                padding: 5px;
            }
        """)
        time_layout = QVBoxLayout(time_frame)
        
        # 准确时间
        self.current_time_label = QLabel()
        self.current_time_label.setAlignment(Qt.AlignCenter)
        self.current_time_label.setStyleSheet("""
            QLabel {
                color: #333333;
                font-size: 12px;
                margin: 2px;
            }
        """)
        time_layout.addWidget(self.current_time_label)
        
        # 系统时间
        self.system_time_label = QLabel()
        self.system_time_label.setAlignment(Qt.AlignCenter)
        self.system_time_label.setStyleSheet("""
            QLabel {
                color: #333333;
                font-size: 12px;
                margin: 2px;
            }
        """)
        time_layout.addWidget(self.system_time_label)
        
        # Windows 10 停止支持时间
        self.end_time_label = QLabel()
        self.end_time_label.setAlignment(Qt.AlignCenter)
        self.end_time_label.setStyleSheet("""
            QLabel {
                color: #333333;
                font-size: 12px;
                margin: 2px;
            }
        """)
        time_layout.addWidget(self.end_time_label)
        
        # 停止支持倒计时（大字号）
        self.countdown_label = QLabel()
        self.countdown_label.setAlignment(Qt.AlignCenter)
        self.countdown_label.setStyleSheet("""
            QLabel {
                color: #0078d7;
                font-size: 20px;
                font-weight: bold;
                margin: 5px;
            }
        """)
        time_layout.addWidget(self.countdown_label)
        
        time_scroll.setWidget(time_frame)
        layout.addWidget(time_scroll)
        
        # 系统版本显示
        system_frame = QFrame()
        system_frame.setFrameStyle(QFrame.Box)
        system_frame.setStyleSheet("""
            QFrame {
                border: 1px solid #cccccc;
                border-radius: 3px;
                margin: 5px;
                padding: 5px;
            }
        """)
        system_layout = QHBoxLayout(system_frame)
        
        system_layout.addWidget(QLabel(self.tr("system_version") + ":"))
        
        self.system_version_label = QLabel()
        self.system_version_label.setStyleSheet("""
            QLabel {
                color: #333333;
                font-weight: bold;
                font-size: 11px;
            }
        """)
        self.system_version_label.setWordWrap(True)  # 允许文本换行
        system_layout.addWidget(self.system_version_label, 1)  # 添加拉伸因子
        
        system_layout.addStretch()
        
        layout.addWidget(system_frame)
        
        # 标题
        title_label = QLabel(self.tr("select_mode"))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                color: #0078d7;
                font-size: 18px;
                font-weight: bold;
                margin: 15px;
            }
        """)
        layout.addWidget(title_label)
        
        # 说明文字
        desc_label = QLabel(self.tr("select_mode_desc"))
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setStyleSheet("""
            QLabel {
                color: #333333;
                font-size: 12px;
                margin: 5px;
            }
        """)
        layout.addWidget(desc_label)
        
        # 模式选择按钮
        button_frame = QWidget()
        button_layout = QVBoxLayout(button_frame)
        button_layout.setSpacing(8)
        
        # 全屏蓝色界面模式按钮
        fullscreen_btn = QPushButton(self.tr("fullscreen"))
        fullscreen_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d7;
                color: white;
                border: none;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
        """)
        fullscreen_btn.clicked.connect(lambda: self.select_mode("fullscreen"))
        button_layout.addWidget(fullscreen_btn)
        
        # Windows系统提示弹窗模式按钮
        system_btn = QPushButton(self.tr("system_popup"))
        system_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d7;
                color: white;
                border: none;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
        """)
        system_btn.clicked.connect(lambda: self.select_mode("system"))
        button_layout.addWidget(system_btn)
        
        # 自定义弹窗样式模式按钮
        custom_btn = QPushButton(self.tr("custom_popup"))
        custom_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d7;
                color: white;
                border: none;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
        """)
        custom_btn.clicked.connect(lambda: self.select_mode("custom"))
        button_layout.addWidget(custom_btn)
        
        layout.addWidget(button_frame)
        
        # 功能按钮区域
        function_btn_layout = QHBoxLayout()
        
        # 开发者模式按钮
        dev_btn = QPushButton(self.tr("developer_mode"))
        dev_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                border: none;
                padding: 8px;
                font-size: 12px;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """)
        dev_btn.clicked.connect(self.open_developer_mode)
        function_btn_layout.addWidget(dev_btn)
        
        # 关于按钮
        about_btn = QPushButton(self.tr("about"))
        about_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                padding: 8px;
                font-size: 12px;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
            QPushButton:pressed {
                background-color: #545b62;
            }
        """)
        about_btn.clicked.connect(self.open_about)
        function_btn_layout.addWidget(about_btn)
        
        # 语言切换按钮
        language_btn = QPushButton("EN" if self.language == "zh_CN" else "中文")
        language_btn.setStyleSheet("""
            QPushButton {
                background-color: #17a2b8;
                color: white;
                border: none;
                padding: 8px;
                font-size: 12px;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #138496;
            }
        """)
        language_btn.clicked.connect(self.toggle_language)
        function_btn_layout.addWidget(language_btn)
        
        layout.addLayout(function_btn_layout)
        
        # 提示信息
        info_label = QLabel(self.tr("exit_hint"))
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setStyleSheet("""
            QLabel {
                color: #666666;
                font-size: 10px;
                margin: 5px;
            }
        """)
        layout.addWidget(info_label)
    
    def tr(self, text_key):
        """翻译文本"""
        return LANGUAGES[self.language].get(text_key, text_key)
    
    def center(self):
        """窗口居中显示"""
        screen = QApplication.primaryScreen().geometry()
        size = self.geometry()
        self.move((screen.width() - size.width()) // 2, 
                  (screen.height() - size.height()) // 2)
    
    def update_time_display(self):
        """更新时间显示"""
        current_time = self.parent_app.get_current_time()
        end_time = self.parent_app.get_end_of_support_time()
        time_diff = end_time - current_time
        
        # 更新时间显示 - 使用更紧凑的格式
        time_format = '%Y-%m-%d %H:%M:%S'
        self.current_time_label.setText(f"{self.tr('current_time')}: {current_time.strftime(time_format)}")
        self.system_time_label.setText(f"{self.tr('system_time')}: {current_time.strftime(time_format)}")
        self.end_time_label.setText(f"{self.tr('end_of_support')}: {end_time.strftime(time_format)}")
        
        # 计算倒计时
        if time_diff.total_seconds() <= 0:
            countdown_text = self.tr("countdown_finished")
            color = "red"
        else:
            days = time_diff.days
            hours = time_diff.seconds // 3600
            minutes = (time_diff.seconds % 3600) // 60
            seconds = time_diff.seconds % 60
            if self.language == "zh_CN":
                countdown_text = f"{days}{self.tr('countdown_days')} {hours:02d}:{minutes:02d}:{seconds:02d}"
            else:
                countdown_text = f"{days} {self.tr('countdown_days')} {hours:02d}:{minutes:02d}:{seconds:02d}"
            color = "red" if time_diff.total_seconds() <= 48 * 3600 else "#0078d7"
        
        self.countdown_label.setText(countdown_text)
        self.countdown_label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 20px;
                font-weight: bold;
                margin: 5px;
            }}
        """)
        
        # 更新系统版本显示
        self.system_version_label.setText(self.parent_app.get_system_version())
    
    def select_mode(self, mode):
        """选择模式并发送信号"""
        self.mode_selected.emit(mode)
        self.close()
    
    def open_developer_mode(self):
        """打开开发者模式"""
        self.developer_window = DeveloperModeWindow(self.parent_app, self.language)
        self.developer_window.show()
    
    def open_about(self):
        """打开关于窗口"""
        self.about_window = AboutWindow(self, self.language)
        self.about_window.show()
    
    def toggle_language(self):
        """切换语言"""
        new_language = "en_US" if self.language == "zh_CN" else "zh_CN"
        self.parent_app.language = new_language
        
        # 重新创建主窗口
        self.parent_app.show_mode_selection()
        self.close()
    
    def keyPressEvent(self, event):
        """键盘事件处理"""
        if event.key() == Qt.Key_F12:
            self.open_developer_mode()
        elif event.key() == Qt.Key_Escape:
            self.close()


class FullscreenWindow(QMainWindow):
    """全屏蓝色界面窗口"""
    next_sentence_requested = pyqtSignal()
    close_requested = pyqtSignal()
    
    def __init__(self, language="zh_CN"):
        super().__init__()
        self.language = language
        self.init_ui()
    
    def init_ui(self):
        # 设置全屏
        self.showFullScreen()
        
        # 设置蓝色背景
        self.setStyleSheet("background-color: #0078d7;")
        
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建布局
        layout = QVBoxLayout(central_widget)
        layout.setAlignment(Qt.AlignCenter)
        
        # 标题
        title_label = QLabel(self.tr("title"))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 32px;
                font-weight: bold;
                margin: 20px;
            }
        """)
        layout.addWidget(title_label)
        
        # 信息图标
        icon_label = QLabel("ℹ️")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 48px;
                margin: 10px;
            }
        """)
        layout.addWidget(icon_label)
        
        # 文本内容
        self.text_label = QLabel()
        self.text_label.setAlignment(Qt.AlignCenter)
        self.text_label.setWordWrap(True)
        self.text_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 18px;
                margin: 20px;
                padding: 10px;
            }
        """)
        self.text_label.setMinimumWidth(800)
        layout.addWidget(self.text_label)
        
        # 进度显示
        self.progress_label = QLabel()
        self.progress_label.setAlignment(Qt.AlignCenter)
        self.progress_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 16px;
                margin: 10px;
            }
        """)
        layout.addWidget(self.progress_label)
        
        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid white;
                border-radius: 5px;
                text-align: center;
                color: white;
                font-size: 14px;
                height: 20px;
                margin: 20px 100px;
            }
            QProgressBar::chunk {
                background-color: white;
                width: 10px;
            }
        """)
        layout.addWidget(self.progress_bar)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        button_layout.setAlignment(Qt.AlignRight)
        
        self.next_button = QPushButton("Enter" if self.language == "en_US" else "继续 (Enter)")
        self.next_button.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #0078d7;
                border: none;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
                margin: 20px 100px;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
            }
            QPushButton:pressed {
                background-color: #e0e0e0;
            }
        """)
        self.next_button.clicked.connect(self.next_sentence_requested.emit)
        button_layout.addWidget(self.next_button)
        
        layout.addLayout(button_layout)
    
    def tr(self, text_key):
        """翻译文本"""
        return LANGUAGES[self.language].get(text_key, text_key)
    
    def keyPressEvent(self, event):
        """键盘事件处理"""
        if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            self.next_sentence_requested.emit()
        elif event.key() == Qt.Key_Escape:
            self.close_requested.emit()
    
    def update_content(self, sentence, progress_text, progress_value):
        """更新内容"""
        self.text_label.setText(sentence)
        self.progress_label.setText(progress_text)
        self.progress_bar.setValue(progress_value)
        
        # 更新按钮文本
        if progress_value >= 100:
            self.next_button.setText("ESC" if self.language == "en_US" else "完成 (ESC)")
        else:
            self.next_button.setText("Enter" if self.language == "en_US" else "继续 (Enter)")


class CustomDialog(QDialog):
    """普通蓝色弹窗"""
    next_sentence_requested = pyqtSignal()
    
    def __init__(self, language="zh_CN"):
        super().__init__()
        self.language = language
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle(self.tr("title"))
        self.setFixedSize(450, 250)
        
        # 居中显示
        self.center()
        
        # 设置窗口样式
        self.setStyleSheet("""
            QDialog {
                background-color: white;
            }
        """)
        
        # 创建布局
        layout = QVBoxLayout(self)
        
        # 标题栏（模拟Windows 10蓝色标题栏）
        title_frame = QFrame()
        title_frame.setFixedHeight(30)
        title_frame.setStyleSheet("background-color: #0078d7;")
        
        title_layout = QHBoxLayout(title_frame)
        title_layout.setContentsMargins(10, 0, 10, 0)
        
        title_label = QLabel(self.tr("title"))
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-weight: bold;
            }
        """)
        title_layout.addWidget(title_label)
        
        # 信息图标
        info_label = QLabel("ℹ️")
        info_label.setStyleSheet("color: white;")
        title_layout.addWidget(info_label)
        
        layout.addWidget(title_frame)
        
        # 内容区域
        content_frame = QFrame()
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(20, 20, 20, 20)
        
        # 信息图标（大）
        icon_label = QLabel("ℹ️")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet("""
            QLabel {
                color: #0078d7;
                font-size: 24px;
                margin-bottom: 10px;
            }
        """)
        content_layout.addWidget(icon_label)
        
        # 文本内容
        self.text_label = QLabel()
        self.text_label.setWordWrap(True)
        self.text_label.setStyleSheet("""
            QLabel {
                color: #333333;
                font-size: 12px;
            }
        """)
        self.text_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        content_layout.addWidget(self.text_label)
        
        # 进度显示
        self.progress_label = QLabel()
        self.progress_label.setStyleSheet("""
            QLabel {
                color: #666666;
                font-size: 10px;
                margin-top: 10px;
            }
        """)
        content_layout.addWidget(self.progress_label)
        
        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #cccccc;
                border-radius: 3px;
                text-align: center;
                height: 15px;
                margin-top: 5px;
            }
            QProgressBar::chunk {
                background-color: #0078d7;
            }
        """)
        content_layout.addWidget(self.progress_bar)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        button_layout.setAlignment(Qt.AlignRight)
        
        self.next_button = QPushButton("Enter" if self.language == "en_US" else "确定 (Enter)")
        self.next_button.setStyleSheet("""
            QPushButton {
                background-color: #0078d7;
                color: white;
                border: none;
                padding: 5px 15px;
                font-size: 10px;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
        """)
        self.next_button.clicked.connect(self.next_sentence_requested.emit)
        button_layout.addWidget(self.next_button)
        
        content_layout.addLayout(button_layout)
        
        layout.addWidget(content_frame)
    
    def tr(self, text_key):
        """翻译文本"""
        return LANGUAGES[self.language].get(text_key, text_key)
    
    def center(self):
        """窗口居中显示"""
        screen = QApplication.primaryScreen().geometry()
        size = self.geometry()
        self.move((screen.width() - size.width()) // 2, 
                  (screen.height() - size.height()) // 2)
    
    def keyPressEvent(self, event):
        """键盘事件处理"""
        if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            self.next_sentence_requested.emit()
        elif event.key() == Qt.Key_Escape:
            self.close()
    
    def update_content(self, sentence, progress_text, progress_value):
        """更新内容"""
        self.text_label.setText(sentence)
        self.progress_label.setText(progress_text)
        self.progress_bar.setValue(progress_value)
        
        # 更新按钮文本
        if progress_value >= 100:
            self.next_button.setText("ESC" if self.language == "en_US" else "完成 (ESC)")
        else:
            self.next_button.setText("Enter" if self.language == "en_US" else "确定 (Enter)")


class Windows10Goodbye:
    """主程序类"""
    def __init__(self):
        self.filename = "Windows10bye.txt"
        self.sentences = []
        self.current_index = 0
        self.display_mode = None
        self.language = "zh_CN"  # 默认语言
        
        # 模拟设置
        self.simulated_time = None
        self.simulated_end_time = None
        self.simulated_system = None
        
        # 检查并创建文件
        self.check_file()
        
        # 读取文件内容并分割句子
        self.read_file()
        
        # 创建PyQt应用
        self.app = QApplication(sys.argv)
        
        # 设置全局字体
        self.set_font()
        
        # 检查系统状态并显示相应警告
        self.check_system_status()
        
        # 显示模式选择窗口
        self.show_mode_selection()
        
        # 启动应用事件循环
        sys.exit(self.app.exec_())
    
    def tr(self, text_key):
        """翻译文本"""
        return LANGUAGES[self.language].get(text_key, text_key)
    
    def set_font(self):
        """设置Segoe UI字体"""
        font = QFont("Segoe UI")
        self.app.setFont(font)
    
    def get_current_time(self):
        """获取当前时间（考虑模拟时间）"""
        if self.simulated_time:
            return self.simulated_time
        return datetime.now()
    
    def get_end_of_support_time(self):
        """获取停止支持时间（考虑模拟时间）"""
        if self.simulated_end_time:
            return self.simulated_end_time
        return WIN10_END_OF_SUPPORT
    
    def get_system_version(self):
        """获取系统版本（考虑模拟系统）"""
        if self.simulated_system:
            return self.simulated_system
        
        try:
            system = platform.system()
            if system == "Windows":
                version = platform.version()
                release = platform.release()
                return f"Windows {release} ({version})"
            else:
                return f"{system} {platform.release()}"
        except:
            return "Unknown System" if self.language == "en_US" else "未知系统"
    
    def is_windows10(self):
        """检查是否是Windows 10系统"""
        system_info = self.get_system_version()
        return "Windows 10" in system_info
    
    def check_system_status(self):
        """检查系统状态并显示相应警告"""
        # 如果不是Windows 10系统，显示警告
        if not self.is_windows10():
            QMessageBox.information(None, self.tr("title"), self.tr("not_windows10_warning"))
            return
        
        current_time = self.get_current_time()
        end_time = self.get_end_of_support_time()
        time_diff = end_time - current_time
        
        # 如果距离停止支持不足48小时，显示再见信
        if time_diff.total_seconds() <= 48 * 3600 and time_diff.total_seconds() > 0:
            if self.is_windows10():
                self.show_system_goodbye()
            else:
                self.show_non_windows_warning()
        
        # 如果已经超过停止支持时间
        elif time_diff.total_seconds() <= 0:
            if self.is_windows10():
                self.show_end_of_support_warning()
            else:
                self.show_non_windows_end_warning()
    
    def show_system_goodbye(self):
        """显示Windows 10再见信（系统风格）"""
        # 使用QMessageBox替代tkinter的messagebox
        QMessageBox.information(None, self.tr("title"), self.tr("goodbye_message"))
    
    def show_non_windows_warning(self):
        """显示非Windows系统警告"""
        # 使用QMessageBox替代tkinter的messagebox
        QMessageBox.warning(None, self.tr("title"), self.tr("non_windows_warning"))
    
    def show_end_of_support_warning(self):
        """显示停止支持警告（Windows 10系统）"""
        # 显示10个系统风格弹窗
        for i in range(10):
            QMessageBox.warning(None, self.tr("title"), 
                              f"{self.tr('end_support_warning')} ({i+1}/10)")
        
        # 然后显示全屏蓝色窗口
        QTimer.singleShot(3000, self.show_critical_warning)
    
    def show_non_windows_end_warning(self):
        """显示非Windows系统的停止支持警告"""
        # 显示5个系统风格弹窗
        for i in range(5):
            QMessageBox.information(None, self.tr("title"), 
                                   f"{self.tr('non_windows_end_warning')} ({i+1}/5)")
    
    def show_critical_warning(self):
        """显示严重警告全屏窗口"""
        self.critical_window = CriticalWarningWindow(self.language)
        self.critical_window.show()
    
    def check_file(self):
        """检查文件是否存在，如果不存在则创建"""
        if not os.path.exists(self.filename):
            try:
                with open(self.filename, 'w', encoding='utf-8') as f:
                    default_content = """我，Windows 10，是时候说再见了
亲爱的朋友，是我，Windows 10。

我想，你可能已经听到了消息。是的，那个日子正在临近：2025年10月14日，我将正式停止更新与服务。这就像一本陪伴你许久的书，终于要翻到最后一页。
所以，在最后这段时光里，我想亲口对你说声再见和谢谢。

还记得我们第一次见面吗？大概是2015年，或者之后的某一天。你从Windows 7或8.1升级而来，或者在一台崭新的电脑上唤醒了我。你好奇地点开那个既经典又现代的开始菜单，看着动态磁贴实时跳动；你或许曾尝试和Cortana对话，或者在多个虚拟桌面间熟练地切换，仿佛拥有了一个更宽阔的数字世界。
我的使命，是成为"最后的统一平台"，成为你工作、生活和创造中那块最可靠的基石。近十年来，我做到了。
我见证了你无数个深夜。屏幕的光映在你的脸上，Word文档的光标伴随着你的思绪闪烁，是我在默默承载你的奋斗。我陪伴了你无数个悠闲的午后，当你启动游戏，机箱里的风扇轻声呼啸，是我在为你构建那个充满激情的虚拟战场。你孩子的第一张照片、你珍藏的家庭影片、你精心制作的PPT、你记录心情的日记……所有这些珍贵的碎片，都安然地存放在我这里。
谢谢你，将如此多的信任和记忆托付给我。能成为你数字生活的一部分，是我最大的荣耀。
但就像所有故事都有结局一样，技术的河流永远向前奔腾。网络世界变得比以往任何时候都更加复杂，新的威胁层出不穷。10月14日之后，我将无法再为你提供最新的安全防护，就像一位老去的卫士，盔甲已渐渐跟不上时代的刀刃。我不能再让你因为我而承担风险。
所以，这次告别，是为了你能走向更安全、更强大、更现代化的未来。我的继任者，Windows 11，已经准备好了。它拥有更优雅的界面、更智能的体验，以及为未来十年构建的安全基石。这次升级，不是替换，而是一次传承。

在道别之前，我想请你为我做几件小事：
请检查一下你的电脑，看看它是否已经准备好了迎接Windows 11。这很简单。
请务必把你所有的照片、文档和重要文件备份好。这是我最放心不下的事。
找一个空闲的时间，完成这次升级。就当是为我举办的一场小小的毕业典礼。

请不要为我感到难过。我圆满地完成了我的使命，并将你平安地送到了下一个时代的起点。这值得高兴。
未来，当你在Windows 11上流畅地工作、畅快地娱乐时，你或许会偶尔想起我，想起我们这个共同走过的十年。那就足够了。因为我知道，我存在于你每一段数字记忆的底色里。
再见了我亲爱的朋友。感谢你这十年的陪伴。
你忠诚的，
Windows 10"""
                    f.write(default_content)
                print(f"已自动创建 {self.filename} 文件")
            except Exception as e:
                print(f"创建文件时出错: {str(e)}")
                sys.exit(1)
    
    def read_file(self):
        """读取文件内容并分割句子"""
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 使用正则表达式分割句子（以句号、问号、感叹号、换行符等作为分割点）
            # 但保留段落结构，避免将同一段落的不同句子分开
            paragraphs = content.split('\n\n')
            
            for paragraph in paragraphs:
                if paragraph.strip():
                    # 对于每个段落，进一步按句子分割
                    sentences_in_para = re.split(r'(?<=[。！？])', paragraph)
                    for sentence in sentences_in_para:
                        if sentence.strip():
                            self.sentences.append(sentence.strip())
            
            # 如果分割后没有句子，使用整个内容作为一个句子
            if not self.sentences:
                self.sentences = [content]
                
        except Exception as e:
            print(f"读取文件时出错: {str(e)}")
            sys.exit(1)
    
    def show_mode_selection(self):
        """显示模式选择窗口"""
        self.mode_window = ModeSelectionWindow(self, self.language)
        self.mode_window.mode_selected.connect(self.start_display)
        self.mode_window.show()
    
    def start_display(self, mode):
        """开始显示内容"""
        self.display_mode = mode
        self.current_index = 0
        
        if mode == "system":
            # 使用QMessageBox显示系统提示弹窗
            self.show_system_messages()
        else:
            # 使用PyQt显示内容
            self.show_next_sentence_qt()
    
    def show_system_messages(self):
        """使用QMessageBox显示系统提示弹窗"""
        # 显示所有句子
        for i, sentence in enumerate(self.sentences):
            if self.language == "zh_CN":
                progress_text = f"进度: {i+1}/{len(self.sentences)}"
            else:
                progress_text = f"Progress: {i+1}/{len(self.sentences)}"
            full_text = f"{sentence}\n\n{progress_text}"
            
            if i == len(self.sentences) - 1:
                # 最后一句
                QMessageBox.information(None, self.tr("title"), full_text)
            else:
                QMessageBox.information(None, self.tr("title"), full_text)
        
        # 显示完成消息
        QMessageBox.information(None, self.tr("title"), self.tr("completion_message"))
        
        # 退出程序
        self.app.quit()
    
    def show_next_sentence_qt(self):
        """使用PyQt显示下一句话"""
        if self.current_index >= len(self.sentences):
            # 所有句子已显示完毕
            self.show_completion_message()
            return
        
        sentence = self.sentences[self.current_index]
        if self.language == "zh_CN":
            progress_text = f"进度: {self.current_index + 1}/{len(self.sentences)}"
        else:
            progress_text = f"Progress: {self.current_index + 1}/{len(self.sentences)}"
        progress_value = int((self.current_index + 1) / len(self.sentences) * 100)
        
        if self.display_mode == "fullscreen":
            if not hasattr(self, 'fullscreen_window') or not self.fullscreen_window.isVisible():
                self.fullscreen_window = FullscreenWindow(self.language)
                self.fullscreen_window.next_sentence_requested.connect(self.next_sentence_qt)
                self.fullscreen_window.close_requested.connect(self.app.quit)
                self.fullscreen_window.show()
            
            self.fullscreen_window.update_content(sentence, progress_text, progress_value)
        
        elif self.display_mode == "custom":
            if not hasattr(self, 'custom_dialog') or not self.custom_dialog.isVisible():
                self.custom_dialog = CustomDialog(self.language)
                self.custom_dialog.next_sentence_requested.connect(self.next_sentence_qt)
                self.custom_dialog.finished.connect(self.dialog_finished)
                self.custom_dialog.show()
            
            self.custom_dialog.update_content(sentence, progress_text, progress_value)
        
        self.current_index += 1
    
    def next_sentence_qt(self):
        """显示下一句话（PyQt模式）"""
        if self.current_index < len(self.sentences):
            self.show_next_sentence_qt()
        else:
            if self.display_mode == "fullscreen" and hasattr(self, 'fullscreen_window'):
                self.fullscreen_window.close()
            elif self.display_mode == "custom" and hasattr(self, 'custom_dialog'):
                self.custom_dialog.close()
            
            self.show_completion_message()
    
    def dialog_finished(self):
        """对话框关闭时的处理"""
        if self.current_index < len(self.sentences):
            # 如果对话框被意外关闭，重新显示
            QTimer.singleShot(100, self.show_next_sentence_qt)
    
    def show_completion_message(self):
        """显示完成消息"""
        msg = QMessageBox()
        msg.setWindowTitle(self.tr("title"))
        msg.setText(self.tr("completion_message"))
        msg.setIcon(QMessageBox.Information)
        msg.setStandardButtons(QMessageBox.Ok)
        msg.buttonClicked.connect(self.app.quit)
        msg.exec_()


if __name__ == "__main__":
    app = Windows10Goodbye()