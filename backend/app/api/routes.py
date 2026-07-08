"""API 路由 — 定义所有 REST 接口"""
from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import FileResponse
from typing import Optional

router = APIRouter()


@router.post("/upload")
async def upload_jats_xml(file: UploadFile = File(...)):
    """上传 JATS XML 文件，返回解析后的结构数据"""
    # TODO: 解析 JATS XML，提取文章结构
    content = await file.read()
    return {
        "filename": file.filename,
        "status": "parsed",
        "metadata": {},
        "sections": [],
    }


@router.post("/generate")
async def generate_pdf(
    file: UploadFile = File(...),
    columns: int = Form(1),  # 1=单栏, 2=双栏
    font_size: int = Form(10),
):
    """根据 JATS XML 生成 PDF"""
    # TODO: 调用 PDF 生成引擎
    content = await file.read()
    return {
        "status": "generated",
        "download_url": "/api/download/sample.pdf",
        "columns": columns,
    }


@router.get("/download/{filename}")
async def download_pdf(filename: str):
    """下载生成的 PDF 文件"""
    # TODO: 返回实际生成的 PDF
    return {"message": f"Download {filename}"}


@router.get("/preview")
async def preview_config():
    """获取排版预览配置"""
    return {
        "columns": [1, 2],
        "font_sizes": [9, 10, 11, 12],
        "page_sizes": ["A4", "Letter"],
        "default": {
            "columns": 1,
            "font_size": 10,
            "page_size": "A4",
        },
    }
