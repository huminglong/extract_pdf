"""
PDF页码提取工具 - PyQt图形界面
允许用户选择PDF文件、输入页码范围并选择输出路径
"""
import sys
import os
from pathlib import Path
import traceback
from datetime import datetime
import logging

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QLineEdit, 
                             QTextEdit, QFileDialog, QMessageBox, QGroupBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont

# 导入我们之前创建的PDF提取功能
from pdf_extractor import extract_pages, parse_page_ranges, validate_pdf_file

# 设置日志记录
log_dir = Path("../log")
log_dir.mkdir(exist_ok=True)

# 创建日志记录器
logger = logging.getLogger('PDFExtractor')
logger.setLevel(logging.INFO)

# 创建文件处理器
log_file = log_dir / f"pdf_extractor_{datetime.now().strftime('%Y%m%d')}.log"
file_handler = logging.FileHandler(log_file, encoding='utf-8')
file_handler.setLevel(logging.INFO)

# 创建控制台处理器
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# 创建格式器
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# 添加处理器到日志记录器
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


class PDFExtractorWorker(QThread):
    """
    在单独线程中执行PDF提取操作，避免界面冻结
    """
    finished = pyqtSignal(bool, str)  # 成功状态, 消息

    def __init__(self, input_path, output_path, page_ranges):
        super().__init__()
        self.input_path = input_path
        self.output_path = output_path
        self.page_ranges = page_ranges

    def run(self):
        try:
            # 记录提取操作开始
            logger.info(f"开始提取PDF: {self.input_path}, 页码范围: {self.page_ranges}, 输出到: {self.output_path}")
            # 执行PDF提取
            extracted_pages = extract_pages(self.input_path, self.output_path, self.page_ranges)
            message = f"成功提取 {len(extracted_pages)} 页到 {self.output_path}"
            logger.info(message)
            self.finished.emit(True, message)
        except Exception as e:
            error_msg = f"错误: {str(e)}"
            logger.error(error_msg)
            self.finished.emit(False, error_msg)


class PDFExtractorGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF页码提取工具")
        self.setGeometry(100, 100, 700, 500)
        
        # 设置整体样式
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f0f0;
            }
            QLabel {
                font-size: 12px;
            }
            QLineEdit {
                padding: 5px;
                border: 1px solid #ccc;
                border-radius: 3px;
                font-size: 12px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                font-size: 12px;
                margin: 4px 2px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QTextEdit {
                border: 1px solid #ccc;
                border-radius: 3px;
                background-color: white;
            }
        """)
        
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)
        
        self.create_input_section()
        self.create_page_range_section()
        self.create_output_section()
        self.create_control_section()
        self.create_log_section()
        
    def create_input_section(self):
        """创建输入文件选择区域"""
        input_group = QGroupBox("输入PDF文件")
        input_layout = QHBoxLayout()
        
        self.input_path_edit = QLineEdit()
        self.input_path_edit.setPlaceholderText("选择要处理的PDF文件")
        input_layout.addWidget(self.input_path_edit)
        
        browse_input_btn = QPushButton("浏览")
        browse_input_btn.clicked.connect(self.browse_input_file)
        input_layout.addWidget(browse_input_btn)
        
        input_group.setLayout(input_layout)
        self.layout.addWidget(input_group)
    
    def create_page_range_section(self):
        """创建页码范围输入区域"""
        page_group = QGroupBox("页码范围")
        page_layout = QHBoxLayout()
        
        self.page_range_edit = QLineEdit()
        self.page_range_edit.setPlaceholderText("输入页码范围，如: 1-4,9-12 或 5 或 1,3,5-7,10")
        page_layout.addWidget(self.page_range_edit)
        
        page_group.setLayout(page_layout)
        self.layout.addWidget(page_group)
    
    def create_output_section(self):
        """创建输出路径选择区域"""
        output_group = QGroupBox("输出PDF文件")
        output_layout = QHBoxLayout()
        
        self.output_path_edit = QLineEdit()
        self.output_path_edit.setPlaceholderText("选择输出PDF文件的路径")
        output_layout.addWidget(self.output_path_edit)
        
        browse_output_btn = QPushButton("浏览")
        browse_output_btn.clicked.connect(self.browse_output_file)
        output_layout.addWidget(browse_output_btn)
        
        output_group.setLayout(output_layout)
        self.layout.addWidget(output_group)
    
    def create_control_section(self):
        """创建控制按钮区域"""
        control_layout = QHBoxLayout()
        
        self.extract_btn = QPushButton("提取页码")
        self.extract_btn.clicked.connect(self.extract_pages)
        self.extract_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                font-weight: bold;
                font-size: 14px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #0b7dda;
            }
            QPushButton:pressed {
                background-color: #095a9d;
            }
        """)
        control_layout.addWidget(self.extract_btn)
        
        self.clear_btn = QPushButton("清空")
        self.clear_btn.clicked.connect(self.clear_fields)
        control_layout.addWidget(self.clear_btn)
        
        self.layout.addLayout(control_layout)
    
    def create_log_section(self):
        """创建日志显示区域"""
        log_group = QGroupBox("操作日志")
        log_layout = QVBoxLayout()
        
        self.log_text = QTextEdit()
        self.log_text.setMaximumHeight(150)
        self.log_text.setReadOnly(True)
        log_layout.addWidget(self.log_text)
        
        log_group.setLayout(log_layout)
        self.layout.addWidget(log_group)
    
    def browse_input_file(self):
        """浏览选择输入PDF文件"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择PDF文件", "", "PDF文件 (*.pdf);;所有文件 (*)"
        )
        if file_path:
            self.input_path_edit.setText(file_path)
            self.log_message(f"已选择输入文件: {file_path}")
            logger.info(f"用户选择了输入PDF文件: {file_path}")
    
    def browse_output_file(self):
        """浏览选择输出PDF文件"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存PDF文件", "", "PDF文件 (*.pdf);;所有文件 (*)"
        )
        if file_path:
            # 如果用户没有输入扩展名，自动添加
            if not file_path.lower().endswith('.pdf'):
                file_path += '.pdf'
            self.output_path_edit.setText(file_path)
            self.log_message(f"已选择输出文件: {file_path}")
            logger.info(f"用户选择了输出PDF文件: {file_path}")
    
    def extract_pages(self):
        """执行页码提取操作"""
        input_path = self.input_path_edit.text().strip()
        page_ranges = self.page_range_edit.text().strip()
        output_path = self.output_path_edit.text().strip()
        
        # 验证输入
        if not input_path:
            QMessageBox.warning(self, "警告", "请选择输入PDF文件")
            logger.warning("用户尝试提取PDF，但未选择输入文件")
            return
        
        if not page_ranges:
            QMessageBox.warning(self, "警告", "请输入页码范围")
            logger.warning("用户尝试提取PDF，但未输入页码范围")
            return
        
        if not output_path:
            QMessageBox.warning(self, "警告", "请选择输出PDF文件路径")
            logger.warning("用户尝试提取PDF，但未指定输出路径")
            return
        
        # 验证输入PDF文件
        try:
            validate_pdf_file(input_path)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"输入PDF文件无效: {str(e)}")
            logger.error(f"输入PDF文件验证失败: {input_path}, 错误: {str(e)}")
            return
        
        # 验证页码范围格式
        try:
            parse_page_ranges(page_ranges)
        except ValueError as e:
            QMessageBox.critical(self, "错误", f"页码范围格式错误: {str(e)}")
            logger.error(f"页码范围格式验证失败: {page_ranges}, 错误: {str(e)}")
            return
        
        # 记录提取操作
        logger.info(f"开始PDF提取操作 - 输入: {input_path}, 页码范围: {page_ranges}, 输出: {output_path}")
        
        # 确认输出路径
        output_dir = Path(output_path).parent
        if not output_dir.exists():
            reply = QMessageBox.question(
                self, "确认", f"输出目录 {output_dir} 不存在，是否创建?",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.No:
                logger.info("用户取消创建输出目录")
                return
        
        # 禁用按钮，防止重复点击
        self.extract_btn.setEnabled(False)
        self.extract_btn.setText("处理中...")
        
        # 创建工作线程
        self.worker = PDFExtractorWorker(input_path, output_path, page_ranges)
        self.worker.finished.connect(self.on_extraction_finished)
        self.worker.start()
    
    def on_extraction_finished(self, success, message):
        """处理提取完成的回调"""
        # 重新启用按钮
        self.extract_btn.setEnabled(True)
        self.extract_btn.setText("提取页码")
        
        if success:
            QMessageBox.information(self, "成功", message)
            self.log_message(f"提取完成: {message}")
        else:
            QMessageBox.critical(self, "错误", message)
            self.log_message(f"提取失败: {message}")
    
    def clear_fields(self):
        """清空所有输入字段"""
        self.input_path_edit.clear()
        self.page_range_edit.clear()
        self.output_path_edit.clear()
        self.log_message("已清空所有字段")
        logger.info("用户清空了所有输入字段")
    
    def log_message(self, message):
        """在日志区域添加消息并记录到日志文件"""
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.append(f"[{timestamp}] {message}")
        # 同时记录到日志文件
        logger.info(message)
    
    def closeEvent(self, event):
        """关闭事件处理"""
        reply = QMessageBox.question(
            self, '确认退出', '确定要退出PDF页码提取工具吗？',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("PDF页码提取工具")
    
    # 设置应用图标和样式
    window = PDFExtractorGUI()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()