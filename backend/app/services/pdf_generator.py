"""PDF 生成引擎 — JATS 数据 + Jinja2 模板 → PDF"""

from weasyprint import HTML
from jinja2 import Environment, FileSystemLoader
import os


class PDFGenerator:
    """PDF 生成器，负责将文章数据渲染为 PDF"""

    def __init__(self, template_dir: str):
        self.env = Environment(loader=FileSystemLoader(template_dir))

    def render_html(self, article, config: dict) -> str:
        """将 Article 对象 + 排版配置渲染为 HTML 字符串"""
        template = self.env.get_template("article.html")
        return template.render(
            article=article,
            columns=config.get("columns", 1),
            font_size=config.get("font_size", 10),
            page_size=config.get("page_size", "A4"),
        )

    def generate_pdf(self, article, output_path: str, config: dict = None):
        """生成 PDF 文件"""
        if config is None:
            config = {}

        html_str = self.render_html(article, config)
        HTML(string=html_str).write_pdf(output_path)

    def generate_pdf_bytes(self, article, config: dict = None) -> bytes:
        """生成 PDF 并返回 bytes（用于 HTTP 响应）"""
        if config is None:
            config = {}

        html_str = self.render_html(article, config)
        return HTML(string=html_str).write_pdf()
