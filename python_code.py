from pypdf import PdfReader, PdfWriter
from io import BytesIO
from datetime import datetime

def add_pdf_metadata(pdf_bytes, title, subject, description, keywords, author, copyright_notice, website_url=None):
    """
    为 PDF 添加完整的 SEO 元数据
    
    参数:
    - pdf_bytes: 原始 PDF 的字节流
    - title: 文档标题 (40-70 字符)
    - subject: 主题/分类
    - description: 详细描述 (150-200 字符)
    - keywords: 关键词,用逗号分隔
    - author: 作者/品牌名
    - copyright_notice: 版权声明
    - website_url: 官网链接 (可选)
    
    返回: (新 PDF 字节流, 错误信息)
    """
    try:
        # 读取原始 PDF
        reader = PdfReader(BytesIO(pdf_bytes))
        writer = PdfWriter()

        # 复制所有页面
        for page in reader.pages:
            writer.add_page(page)

        # 构建完整元数据字典
        # Info Dictionary (PDF 1.0 标准,兼容性好)
        metadata = {
            "/Title": title[:70],  # 强制限制 70 字符
            "/Author": author,
            "/Subject": subject,
            "/Keywords": keywords,
            "/Creator": f"{author} - Crazy Power PDF SEO Optimizer",
            "/Producer": "Anergy Academy PDF SEO Tool",
            "/CreationDate": datetime.now().strftime("D:%Y%m%d%H%M%S"),
            "/ModDate": datetime.now().strftime("D:%Y%m%d%H%M%S")
        }
        
        # 添加可选字段
        if copyright_notice:
            metadata["/Copyright"] = copyright_notice
        
        if website_url:
            metadata["/WebStatement"] = website_url
        
        # 添加自定义字段(Description)
        if description:
            metadata["/Description"] = description[:200]
        
        # 写入元数据
        writer.add_metadata(metadata)

        # 生成新 PDF
        output = BytesIO()
        writer.write(output)
        output.seek(0)
        
        return output.getvalue(), None
    
    except Exception as e:
        return None, f"❌ PDF 处理失败: {str(e)}"


# 使用示例 (在 Code Interpreter 中执行)
def process_pdf_for_seo(uploaded_file_path, metadata_dict):
    """
    完整处理流程
    """
    try:
        # 1. 读取上传的 PDF
        with open(uploaded_file_path, "rb") as f:
            pdf_bytes = f.read()
        
        # 2. 添加元数据
        new_pdf_bytes, error = add_pdf_metadata(
            pdf_bytes=pdf_bytes,
            title=metadata_dict['title'],
            subject=metadata_dict['subject'],
            description=metadata_dict['description'],
            keywords=metadata_dict['keywords'],
            author=metadata_dict['author'],
            copyright_notice=metadata_dict['copyright'],
            website_url=metadata_dict.get('website')
        )
        
        if error:
            return None, error
        
        # 3. 生成新文件名
        original_name = uploaded_file_path.split('/')[-1].replace('.pdf', '')
        today = datetime.now().strftime("%Y%m%d")
        new_filename = f"{original_name}_SEO优化版_{today}.pdf"
        
        # 4. 保存新文件
        with open(new_filename, "wb") as f:
            f.write(new_pdf_bytes)
        
        return new_filename, None
    
    except Exception as e:
        return None, f"❌ 处理失败: {str(e)}"


# 文本提取辅助函数
def extract_pdf_text_preview(pdf_path, max_pages=10):
    """
    提取 PDF 前几页文本用于分析
    """
    try:
        reader = PdfReader(pdf_path)
        text = ""
        
        # 只读取前 max_pages 页
        for i, page in enumerate(reader.pages[:max_pages]):
            text += page.extract_text() + "\n\n"
        
        return text[:5000], None  # 返回前 5000 字符
    
    except Exception as e:
        return None, f"❌ 无法提取文本: {str(e)}"
