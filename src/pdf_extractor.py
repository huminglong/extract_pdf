"""
PDF页码提取工具
从指定的PDF文件中提取指定页码范围，并生成一个新的PDF文件
支持逗号分隔的页码范围，如"1-4,9-12"
"""

import argparse
import os
import re
from pathlib import Path
from datetime import datetime
import logging

try:
    import PyPDF2
except ImportError:
    print("错误: 未找到PyPDF2库，请先安装: pip install PyPDF2")
    exit(1)

# 设置日志记录
log_dir = Path("../log")
log_dir.mkdir(exist_ok=True)

# 创建日志记录器
logger = logging.getLogger('PDFExtractorCLI')
logger.setLevel(logging.INFO)

# 创建文件处理器
log_file = log_dir / f"pdf_extractor_cli_{datetime.now().strftime('%Y%m%d')}.log"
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


def parse_page_ranges(pages_str):
    """
    解析页码范围字符串，支持格式如"1-4,9-12,15"
    返回页码列表（从0开始的索引）
    """
    if not pages_str:
        raise ValueError("页码范围不能为空")
    
    # 验证输入格式
    if not re.match(r'^[\d,-]+$', pages_str):
        raise ValueError(f"页码格式错误: {pages_str}")
    
    page_ranges = pages_str.split(',')
    page_list = []
    
    for range_str in page_ranges:
        range_str = range_str.strip()
        if not range_str:
            continue
            
        # 检查是否是范围格式 (如 "3-7")
        if '-' in range_str:
            parts = range_str.split('-')
            if len(parts) != 2:
                raise ValueError(f"页码范围格式错误: {range_str}")
            
            try:
                start = int(parts[0])
                end = int(parts[1])
            except ValueError:
                raise ValueError(f"页码必须是数字: {range_str}")
            
            if start <= 0 or end <= 0:
                raise ValueError(f"页码必须是正整数: {range_str}")
            
            if start > end:
                raise ValueError(f"起始页码不能大于结束页码: {range_str}")
            
            # 添加范围内的所有页码（转换为从0开始的索引）
            for page_num in range(start, end + 1):
                page_list.append(page_num - 1)  # 转换为0索引
        else:
            # 单个页码格式 (如 "5")
            try:
                page_num = int(range_str)
                if page_num <= 0:
                    raise ValueError(f"页码必须是正整数: {range_str}")
                page_list.append(page_num - 1)  # 转换为0索引
            except ValueError:
                raise ValueError(f"页码必须是数字: {range_str}")
    
    # 去重并排序
    page_list = sorted(list(set(page_list)))
    
    if not page_list:
        raise ValueError("未找到有效的页码")
    
    return page_list


def validate_pdf_file(file_path):
    """
    验证PDF文件是否存在且可读
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"文件不存在: {file_path}")
    
    if not path.is_file():
        raise ValueError(f"不是有效的文件: {file_path}")
    
    if path.suffix.lower() != '.pdf':
        raise ValueError(f"文件不是PDF格式: {file_path}")
    
    if not os.access(file_path, os.R_OK):
        raise PermissionError(f"没有读取文件的权限: {file_path}")
    
    return True


def get_pdf_page_count(pdf_path):
    """
    获取PDF文件的总页数
    """
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        return len(reader.pages) if hasattr(reader, 'pages') else 0


def extract_pages(input_path, output_path, page_ranges):
    """
    从输入PDF中提取指定页码范围，生成输出PDF
    """
    logger.info(f"开始提取PDF: {input_path}, 页码范围: {page_ranges}, 输出到: {output_path}")
    
    # 验证输入文件
    validate_pdf_file(input_path)
    
    # 解析页码范围
    page_indices = parse_page_ranges(page_ranges)
    logger.info(f"解析得到页码索引: {[i+1 for i in page_indices]}")
    
    # 获取PDF总页数
    with open(input_path, 'rb') as input_file:
        reader = PyPDF2.PdfReader(input_file)
        total_pages = len(reader.pages)
    
    # 验证页码范围不超过总页数
    for idx in page_indices:
        if idx >= total_pages:
            error_msg = f"页码超出范围，PDF总页数为 {total_pages}，请求页码索引 {idx + 1}"
            logger.error(error_msg)
            raise ValueError(error_msg)
    
    # 创建PDF写入器
    writer = PyPDF2.PdfWriter()
    
    # 读取输入PDF
    with open(input_path, 'rb') as input_file:
        reader = PyPDF2.PdfReader(input_file)
        
        # 添加指定的页面
        for page_idx in page_indices:
            writer.add_page(reader.pages[page_idx])
    
    # 确保输出目录存在
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 写入输出PDF
    with open(output_path, 'wb') as output_file:
        writer.write(output_file)
    
    success_msg = f"成功提取 {len(page_indices)} 页到 {output_path}"
    print(success_msg)
    logger.info(success_msg)
    return page_indices


def main():
    """
    主函数，处理命令行参数
    """
    logger.info("PDF提取工具启动")
    parser = argparse.ArgumentParser(
        description="PDF页码提取工具 - 从PDF文件中提取指定页码范围",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  %(prog)s -i document.pdf -p "1-4,9-12" -o extracted.pdf
  %(prog)s -i document.pdf -p "5" -o page5.pdf
  %(prog)s -i document.pdf -p "1,3,5-7,10" -o selected_pages.pdf
        """
    )
    
    parser.add_argument('-i', '--input', required=True, 
                        help='源PDF文件路径')
    parser.add_argument('-p', '--pages', required=True,
                        help='页码范围（逗号分隔），如 "1-4,9-12" 或 "5"')
    parser.add_argument('-o', '--output', 
                        help='输出PDF文件路径（可选，默认为input_extracted.pdf）')
    parser.add_argument('--version', action='version', version='PDF Extractor 1.0')
    
    args = parser.parse_args()
    
    try:
        # 如果未指定输出文件，生成默认名称
        if not args.output:
            input_path = Path(args.input)
            output_name = f"{input_path.stem}_extracted{input_path.suffix}"
            args.output = output_name
            logger.info(f"输出文件未指定，使用默认名称: {output_name}")
        else:
            logger.info(f"输出文件指定为: {args.output}")
        
        # 执行提取操作
        logger.info(f"开始处理 - 输入: {args.input}, 页码范围: {args.pages}, 输出: {args.output}")
        extracted_pages = extract_pages(args.input, args.output, args.pages)
        
        result_msg = f"提取完成！提取的页码: {[p+1 for p in extracted_pages]}"
        print(result_msg)
        logger.info(result_msg)
        logger.info("PDF提取工具执行完成")
        
    except FileNotFoundError as e:
        error_msg = f"错误: {e}"
        print(error_msg)
        logger.error(error_msg)
        exit(1)
    except ValueError as e:
        error_msg = f"错误: {e}"
        print(error_msg)
        logger.error(error_msg)
        exit(1)
    except PermissionError as e:
        error_msg = f"错误: {e}"
        print(error_msg)
        logger.error(error_msg)
        exit(1)
    except Exception as e:
        error_msg = f"发生未知错误: {e}"
        print(error_msg)
        logger.error(error_msg)
        exit(1)


if __name__ == "__main__":
    main()