"""应用配置"""
import os


class Config:
    PROJECT_NAME = "Journal Typesetter"
    VERSION = "0.1.0"
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
    SAMPLES_DIR = os.path.join(DATA_DIR, "samples")
    OUTPUT_DIR = os.path.join(DATA_DIR, "output")
    TEMPLATE_DIR = os.path.join(BASE_DIR, "app", "templates")

    # PDF 默认配置
    PDF_DEFAULT_COLUMNS = 1
    PDF_DEFAULT_FONT_SIZE = 10
    PDF_DEFAULT_PAGE_SIZE = "A4"
