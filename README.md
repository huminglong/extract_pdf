# PDF 页码提取工具

一个功能完善的 PDF 页面提取工具，支持从 PDF 文件中提取指定页码并生成新的 PDF 文件。提供命令行工具、PyQt5 图形界面以及独立可执行文件三种使用方式。

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

---

## ✨ 主要功能

- 📄 **灵活的页码提取**：支持单页、页码范围、多段组合（如 `1-4,9-12,15`）
- 🖥️ **多种使用方式**：命令行工具、图形界面、独立可执行文件
- ⚡ **快速打包**：一键生成 Windows 可执行文件，无需 Python 环境
- 📝 **完善的日志**：自动记录操作日志到 `log/` 目录
- 🎯 **输入验证**：智能验证 PDF 文件和页码范围
- 🧵 **多线程处理**：GUI 使用后台线程，避免界面冻结

---

## 📁 项目结构

```
extract_pdf/
├── src/                          # 源代码目录
│   ├── pdf_extractor.py         # 核心提取逻辑与命令行工具
│   ├── pdf_extractor_gui.py     # PyQt5 图形界面
│   └── PDF页码提取工具.spec      # PyInstaller 打包配置文件
├── docs/                         # 文档目录
│   └── PdfPageExtractor_PRD.md  # 产品需求文档
├── log/                          # 日志文件目录
├── pdf_env/                      # Python 虚拟环境
│   ├── Scripts/                 # 虚拟环境脚本（Windows）
│   ├── Lib/                     # 已安装的依赖包
│   └── pyvenv.cfg               # 虚拟环境配置
├── build.ps1                     # 完整版打包脚本（推荐）
├── build_simple.ps1              # 简化版打包脚本
├── requirements.txt              # Python 依赖列表
├── README.md                     # 项目说明文档
├── .gitignore                    # Git 忽略配置
└── PDF页码提取工具.exe            # 打包后的可执行文件
```

---

## 🚀 快速开始

### 方式一：直接使用可执行文件（推荐）

**无需安装 Python 环境！**

1. 下载或运行打包脚本生成 `PDF页码提取工具.exe`
2. 双击运行即可使用图形界面

```powershell
# 使用打包脚本生成可执行文件
.\build.ps1
```

### 方式二：使用 Python 环境

#### 前置要求

- Python 3.7+
- Windows PowerShell（推荐）

#### 安装步骤

```powershell
# 1. 克隆或下载项目
git clone <repository_url>
cd extract_pdf

# 2. 激活虚拟环境
.\pdf_env\Scripts\Activate.ps1

# 3. 安装依赖（如果需要）
pip install -r requirements.txt
```

> [!TIP]
> 如果虚拟环境不存在，可以创建新的：
>
> ```powershell
> python -m venv pdf_env
> .\pdf_env\Scripts\Activate.ps1
> pip install -r requirements.txt
> ```

---

## 💻 使用说明

### 1️⃣ 图形界面（GUI）

**启动方式：**

```powershell
# 使用 Python 启动
python src\pdf_extractor_gui.py

# 或直接运行可执行文件
.\PDF页码提取工具.exe
```

**功能特点：**

- 📂 浏览选择输入 PDF 文件
- 📝 输入页码范围（支持多种格式）
- 💾 选择输出文件路径
- 📊 实时显示操作日志
- ⚙️ 自动创建不存在的输出目录
- 🔄 后台处理，界面不卡顿

**页码范围示例：**

- `5` → 提取第 5 页
- `1-4` → 提取第 1-4 页
- `1-4,9-12` → 提取第 1-4 页和第 9-12 页
- `1,3,5-7,10` → 提取第 1、3、5-7、10 页

### 2️⃣ 命令行工具（CLI）

**基本用法：**

```powershell
python src\pdf_extractor.py -i <输入文件> -p <页码范围> -o <输出文件>
```

**参数说明：**

- `-i, --input`：源 PDF 文件路径（必选）
- `-p, --pages`：页码范围（必选）
- `-o, --output`：输出文件路径（可选，默认自动生成）
- `-h, --help`：显示帮助信息

**使用示例：**

```powershell
# 提取第 1-4 页和第 9-12 页
python src\pdf_extractor.py -i document.pdf -p "1-4,9-12" -o extracted.pdf

# 提取单页
python src\pdf_extractor.py -i document.pdf -p "5" -o page5.pdf

# 提取多个不连续页面
python src\pdf_extractor.py -i document.pdf -p "1,3,5-7,10"

# 自动生成输出文件名
python src\pdf_extractor.py -i document.pdf -p "1-10"
```

---

## 🔧 打包为可执行文件

项目提供两个打包脚本，可将应用打包为独立的 Windows 可执行文件。

### 完整版打包（推荐）

```powershell
.\build.ps1
```

**功能包括：**

- ✅ 自动检测并激活虚拟环境
- ✅ 自动安装 PyInstaller
- ✅ 清理旧的构建文件
- ✅ 详细的进度提示
- ✅ 错误处理和日志输出
- ✅ 自动移动可执行文件到根目录
- ✅ 清理临时文件

### 简化版打包

```powershell
.\build_simple.ps1
```

**打包参数说明：**

- `--name`：指定可执行文件名称
- `--windowed`：GUI 模式，不显示控制台窗口
- `--onefile`：打包成单个 exe 文件
- `--clean`：清理缓存，确保干净构建

打包完成后，`PDF页码提取工具.exe` 可在任何 Windows 系统上运行，无需安装 Python。

---

## 📦 依赖项

```
charset-normalizer==3.4.4
pillow==10.4.0
pycryptodome==3.23.0
pypdf2==3.0.1
PyQt5==5.15.11
PyQt5-Qt5==5.15.2
PyQt5-sip==12.15.0
reportlab==4.4.3
typing-extensions==4.13.2
```

**核心依赖：**

- **PyPDF2**：PDF 文件读取和写入
- **PyQt5**：图形界面框架
- **reportlab**：PDF 生成支持
- **Pillow**：图像处理支持

---

## 📖 核心模块说明

### `pdf_extractor.py`

**核心功能模块**，提供：

- `parse_page_ranges(pages_str)` - 页码范围解析
- `validate_pdf_file(file_path)` - PDF 文件验证
- `extract_pages(input_path, pages, output_path)` - 页面提取

**技术实现：**

- 使用 `PyPDF2.PdfReader` 读取 PDF
- 使用 `PyPDF2.PdfWriter` 写入新 PDF
- 正则表达式验证页码格式
- 完善的错误处理和日志记录

### `pdf_extractor_gui.py`

**PyQt5 图形界面**，特点：

- 使用 `QThread` 实现后台处理
- 实时日志显示
- 友好的错误提示
- 自动创建输出目录
- 进度反馈

---

## 🛠️ 开发指南

### 代码规范

- ✅ 函数职责单一，保持简洁
- ✅ 使用早返回减少嵌套
- ✅ 关键代码添加中文注释
- ✅ 遵循 PEP 8 代码风格

### 日志系统

日志文件自动保存在 `log/` 目录，按日期命名：

- **CLI 日志**：`pdf_extractor_cli_YYYYMMDD.log`
- **GUI 日志**：`pdf_extractor_gui_YYYYMMDD.log`

### 调试建议

```powershell
# 激活虚拟环境
.\pdf_env\Scripts\Activate.ps1

# 运行 GUI（开发模式）
python src\pdf_extractor_gui.py

# 运行 CLI 测试
python src\pdf_extractor.py -i test.pdf -p "1-3" -o output.pdf
```

---

## ⚠️ 注意事项

> [!WARNING]
>
> - 首次运行可执行文件时，杀毒软件可能会拦截，请添加信任
> - 页码从 1 开始计数（非 0）
> - 确保有足够的磁盘空间用于输出文件
> - 不支持加密的 PDF 文件

> [!TIP]
>
> - 推荐使用虚拟环境隔离依赖
> - 大文件处理时请耐心等待
> - 查看日志文件可获取详细的错误信息

---

## 📚 相关文档

- [产品需求文档 (PRD)](docs/PdfPageExtractor_PRD.md) - 完整的产品需求和设计说明
- [依赖列表](requirements.txt) - Python 依赖包详情

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

本项目采用 MIT 许可证。详见 LICENSE 文件。

---

## 📧 联系方式

如有问题或建议，请通过 Issue 反馈。

---

**祝使用愉快！** 🎉

## 常见问题（FAQ）

- Q: 页码范围格式错误怎么办？
  - A: 请确认表达式只由数字、逗号与连字符组成，并且所有页码为正整数。例如 `1,3-5,7`。

- Q: 输出文件路径不存在？
  - A: CLI 会在必要时自动创建输出目录；GUI 会提示是否创建缺失的目录。
