# PDF 页码提取工具

一个用于从 PDF 中提取指定页码并生成新 PDF 的小型 Python 工具。仓库包含命令行工具和基于 PyQt5 的图形界面。

> [!NOTE]
> 本 README 提供快速安装与使用指南；完整产品需求与设计请参阅 `docs/PdfPageExtractor_PRD.md`。

---

## 主要功能

- 支持使用逗号分隔的页码表达式（如 `1-4,9-12`）提取单页或页码范围。
- 命令行工具适用于脚本化和自动化（见 `src/pdf_extractor.py`）。
- 基于 `PyQt5` 的图形界面（见 `src/pdf_extractor_gui.py`），便于交互操作。
- 基本输入校验与日志记录（日志输出到 `log/` 目录）。

---

## 快速开始

### 前提

- Python 3.7+
- 推荐在虚拟环境中运行（仓库包含 `pdf_env` 示例）

#### Windows PowerShell 激活与依赖安装

```powershell
# 如果你使用仓库里的虚拟环境
.\pdf_env\Scripts\Activate.ps1

# 或者创建并使用新的 venv
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1

# 安装依赖
pip install PyPDF2 PyQt5
```

> [!TIP]
> 在 Linux / macOS 下可使用 `source .venv/bin/activate` 来激活虚拟环境。

---

## 命令行工具（CLI）

用法示例：

```powershell
# 提取第1-4页和第9-12页
py -3 src\pdf_extractor.py -i sample.pdf -p "1-4,9-12" -o extracted.pdf

# 提取单页
py -3 src\pdf_extractor.py -i sample.pdf -p "5" -o page5.pdf
```

参数说明：

- `-i, --input`：源 PDF 文件路径（必选）
- `-p, --pages`：页码范围（必选），支持组合，如 `1-3,7,10-12`。
- `-o, --output`：输出文件路径（可选）。

---

## 图形界面（GUI）

使用方法：

```powershell
py -3 src\pdf_extractor_gui.py
```

界面功能：

- 浏览并选择输入 PDF 文件。
- 输入页码范围（与 CLI 规则一致）。
- 选择输出文件路径；若输出目录不存在，GUI 会询问是否创建。
- 操作日志显示在界面底部，并同时写入 `log/` 目录。

---

## 设计与实现要点

- `src/pdf_extractor.py`：提供核心功能：页码解析（`parse_page_ranges`）、PDF 校验（`validate_pdf_file`）以及页面提取（`extract_pages`）。使用 `PyPDF2.PdfReader`/`PdfWriter`。
- `src/pdf_extractor_gui.py`：基于 `PyQt5` 的桌面界面，使用后台线程避免阻塞主线程。
- 日志默认写入 `log/` 目录，按日期分割日志文件。

---

## 开发与调试建议

- 代码风格：保持函数职责单一，尽早返回以减少嵌套，遵循仓库 `docs` 中 PRD 描述。
- 关键函数：`parse_page_ranges`、`validate_pdf_file`、`extract_pages`。
- 在 Windows PowerShell 中注意路径分隔符和虚拟环境激活方式，示例已在上文给出。

> [!WARNING]
> 若遇到 `PyPDF2` 兼容性问题，可尝试升级或改用 `pypdf`（社区维护的 fork）。

---

## 常见问题（FAQ）

- Q: 页码范围格式错误怎么办？
  - A: 请确认表达式只由数字、逗号与连字符组成，并且所有页码为正整数。例如 `1,3-5,7`。

- Q: 输出文件路径不存在？
  - A: CLI 会在必要时自动创建输出目录；GUI 会提示是否创建缺失的目录。
