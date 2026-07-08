# 学术期刊文章排版生成系统

> JATS XML → PDF 自动排版系统 | 选题二

## 项目简介

将 JATS（Journal Article Tag Suite）XML 结构化数据自动转换为排版精美的 PDF 文档，涵盖学术期刊的完整排版需求。

## 功能模块

- 📄 **元数据渲染** — 标题、作者（含 ORCID）、摘要、关键词
- 📑 **正文排版** — 多级标题结构、段落格式化
- 📊 **图表自动编号** — 图片/表格编号 + 交叉引用
- 🧮 **数学公式渲染** — MathML → 高保真渲染
- 📚 **参考文献** — 格式检查与引用链接
- 📐 **分栏布局** — 单栏/双栏切换
- 📏 **页眉页脚** — 自动生成页眉、页脚、页码

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Vue 3 + Vite |
| 后端 | Python FastAPI |
| PDF 引擎 | WeasyPrint / LaTeX |
| 公式渲染 | MathJax / KaTeX |
| 模板引擎 | Jinja2 |
| XML 解析 | lxml |

## 快速开始

### 后端

```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### 前端

```bash
cd frontend
npm install
npm run dev
```

## 项目结构

```
journal-typesetter/
├── backend/           # Python 后端
│   ├── app/
│   │   ├── api/       # REST API 路由
│   │   ├── core/      # 配置
│   │   ├── services/  # 核心业务逻辑
│   │   ├── templates/ # PDF 布局模板
│   │   └── static/    # 静态资源
│   └── tests/         # 后端测试
├── frontend/          # Vue 前端
│   └── src/
│       ├── components/
│       ├── views/
│       └── api/
├── data/              # 测试数据
│   ├── samples/       # JATS XML 样例
│   └── output/        # 生成的 PDF
└── docs/              # 文档
```

## 团队成员

- [@zzzzzzzzu0406](https://github.com/zzzzzzzzu0406)
- [@cyc110](https://github.com/cyc110)
