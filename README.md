# Crazy Power PDF SEO Optimizer

使用 Python 自动为 PDF 文件添加 Google 友好的 SEO 元数据。  
该工具可以为 PDF 注入 **Title、Subject、Description、Keywords、Author、Copyright、Website URL** 等字段，让你的 PDF 像网页一样具备 SEO 排名能力（包含 GEO 定向能力）。

> 特别适合希望将 PDF 说明书、课程讲义、白皮书、模板等内容转化为「可以在 Google 上获得自然流量」的独立站 / Shopify / Amazon 卖家与内容创作者。

---

## ✨ 功能特点

- ✅ 添加 / 更新 PDF 的 **Title / Subject / Description / Keywords / Author**
- ✅ 支持添加 **版权声明** 和 **品牌官网 URL**
- ✅ 自动控制标题与描述长度，更符合 SEO 标准
- ✅ 基于 `pypdf` 或 `PyPDF2`，不改变原始页面内容
- ✅ 专为 **ChatGPT Code Interpreter / MyGPT** 优化整合
- ✅ 支持提取 PDF 文本片段，自动生成元数据
- ✅ Sample: https://www.anergyacademy.com/blog/amazon-haul-bazaar-guide/ 
---

## 🧱 项目结构

- `pdf_seo.py`（建议文件名）  
  包含核心函数：
  - `add_pdf_metadata(...)`
  - `process_pdf_for_seo(...)`
  - `extract_pdf_text_preview(...)`

你可以在自己的项目中引用，也可以在开启 Code Interpreter 的 MyGPT 里直接使用。

---

## 🛠 环境要求

- Python 3.9+
- [`pypdf`](https://pypi.org/project/pypdf/)（或 `PyPDF2`）

安装方法：

```bash
pip install pypdf
# 或
pip install PyPDF2
