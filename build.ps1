# PDF页码提取工具 - 打包脚本
# 此脚本用于将应用程序打包成可执行文件

# 设置错误处理
$ErrorActionPreference = "Stop"

Write-Host "==================================" -ForegroundColor Green
Write-Host "  PDF提取工具打包脚本" -ForegroundColor Green
Write-Host "==================================" -ForegroundColor Green
Write-Host ""

# 检查是否在虚拟环境中
if (-not $env:VIRTUAL_ENV) {
    Write-Host "警告: 未检测到虚拟环境" -ForegroundColor Yellow
    Write-Host "正在激活虚拟环境..." -ForegroundColor Yellow
    
    $venvPath = ".\pdf_env\Scripts\Activate.ps1"
    if (Test-Path $venvPath) {
        & $venvPath
        Write-Host "虚拟环境已激活" -ForegroundColor Green
    }
    else {
        Write-Host "错误: 找不到虚拟环境，请先创建虚拟环境" -ForegroundColor Red
        exit 1
    }
}

# 检查并安装 PyInstaller
Write-Host "检查 PyInstaller..." -ForegroundColor Cyan
try {
    pip show pyinstaller > $null 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "正在安装 PyInstaller..." -ForegroundColor Yellow
        pip install pyinstaller
    }
    else {
        Write-Host "PyInstaller 已安装" -ForegroundColor Green
    }
}
catch {
    Write-Host "安装 PyInstaller..." -ForegroundColor Yellow
    pip install pyinstaller
}

Write-Host ""

# 清理之前的构建文件
Write-Host "清理旧的构建文件..." -ForegroundColor Cyan
if (Test-Path ".\build") {
    Remove-Item -Path ".\build" -Recurse -Force
    Write-Host "已删除 build 目录" -ForegroundColor Gray
}
if (Test-Path ".\dist") {
    Remove-Item -Path ".\dist" -Recurse -Force
    Write-Host "已删除 dist 目录" -ForegroundColor Gray
}
if (Test-Path ".\*.spec") {
    Remove-Item -Path ".\*.spec" -Force
    Write-Host "已删除旧的 spec 文件" -ForegroundColor Gray
}

Write-Host ""

# 开始打包
Write-Host "开始打包应用程序..." -ForegroundColor Cyan
Write-Host "这可能需要几分钟时间，请耐心等待..." -ForegroundColor Yellow
Write-Host ""

# 切换到 src 目录
Push-Location -Path ".\src"

try {
    # 使用 PyInstaller 打包
    # 参数说明:
    # --name: 指定可执行文件名称
    # --windowed: 不显示控制台窗口(GUI应用)
    # --onefile: 打包成单个可执行文件
    # --icon: 应用图标(如果有的话)
    # --add-data: 添加额外数据文件
    # --hidden-import: 导入可能遗漏的模块
    
    pyinstaller --name="PDF页码提取工具" `
        --windowed `
        --onefile `
        --add-data="../log;log" `
        --hidden-import=PyQt5 `
        --hidden-import=PyQt5.QtCore `
        --hidden-import=PyQt5.QtGui `
        --hidden-import=PyQt5.QtWidgets `
        --hidden-import=PyPDF2 `
        --hidden-import=reportlab `
        --clean `
        pdf_extractor_gui.py
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "==================================" -ForegroundColor Green
        Write-Host "  打包成功!" -ForegroundColor Green
        Write-Host "==================================" -ForegroundColor Green
        Write-Host ""
        Write-Host "可执行文件位置: .\dist\PDF页码提取工具.exe" -ForegroundColor Cyan
        
        # 移动可执行文件到根目录
        if (Test-Path ".\dist\PDF页码提取工具.exe") {
            Move-Item -Path ".\dist\PDF页码提取工具.exe" -Destination "..\PDF页码提取工具.exe" -Force
            Write-Host "已将可执行文件移动到项目根目录" -ForegroundColor Green
        }
        
        Write-Host ""
        Write-Host "提示: 首次运行时,如果遇到杀毒软件拦截,请添加信任" -ForegroundColor Yellow
    }
    else {
        Write-Host ""
        Write-Host "打包失败! 请查看上方错误信息" -ForegroundColor Red
        exit 1
    }
}
catch {
    Write-Host ""
    Write-Host "打包过程中发生错误:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}
finally {
    # 返回原目录
    Pop-Location
}

Write-Host ""
Write-Host "清理临时文件..." -ForegroundColor Cyan
if (Test-Path ".\src\build") {
    Remove-Item -Path ".\src\build" -Recurse -Force
    Write-Host "已清理 build 目录" -ForegroundColor Gray
}
if (Test-Path ".\src\dist") {
    Remove-Item -Path ".\src\dist" -Recurse -Force
    Write-Host "已清理 dist 目录" -ForegroundColor Gray
}

Write-Host ""
Write-Host "完成!" -ForegroundColor Green
