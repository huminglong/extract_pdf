# PDF页码提取工具 - 简化打包脚本
# 快速打包为可执行文件

# 激活虚拟环境
.\pdf_env\Scripts\Activate.ps1

# 安装 PyInstaller (如果还没安装)
pip install pyinstaller

# 进入 src 目录并打包
cd src
pyinstaller --name="PDF页码提取工具" --windowed --onefile --clean pdf_extractor_gui.py

# 移动可执行文件到根目录
Move-Item -Path ".\dist\PDF页码提取工具.exe" -Destination "..\PDF页码提取工具.exe" -Force

# 返回根目录
cd ..

Write-Host "打包完成! 可执行文件: PDF页码提取工具.exe" -ForegroundColor Green
