# API 接口文档

## 基础地址

- 开发环境：`http://localhost:8000/api`

## 接口列表

### 1. 上传 & 解析 JATS XML

```
POST /api/upload
Content-Type: multipart/form-data

file: <JATS XML 文件>
```

**响应示例：**

```json
{
  "filename": "article.xml",
  "status": "parsed",
  "metadata": {
    "title": "论文标题",
    "authors": [{"name": "张三", "orcid": "0000-0001-2345-6789"}],
    "abstract": "摘要内容...",
    "keywords": ["关键词1", "关键词2"]
  },
  "sections": [
    {
      "title": "引言",
      "level": 1,
      "paragraphs": ["段落1", "段落2"],
      "figures": [],
      "tables": [],
      "formulas": []
    }
  ]
}
```

### 2. 生成 PDF

```
POST /api/generate
Content-Type: multipart/form-data

file: <JATS XML 文件>
columns: 1 | 2        （可选，默认 1）
font_size: 9-12       （可选，默认 10）
```

**响应示例：**

```json
{
  "status": "generated",
  "download_url": "/api/download/output_20260708.pdf"
}
```

### 3. 下载 PDF

```
GET /api/download/{filename}
```

### 4. 获取排版配置选项

```
GET /api/preview
```
