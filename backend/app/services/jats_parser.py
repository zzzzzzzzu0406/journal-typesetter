"""JATS XML 解析服务 — 提取文章结构化数据"""
# JATS = Journal Article Tag Suite (https://jats.nlm.nih.gov/)
#
# 典型 JATS XML 结构:
# <article>
#   <front>
#     <article-meta>
#       <title-group><article-title>...</article-title></title-group>
#       <contrib-group>...</contrib-group>    <!-- 作者/单位 -->
#       <abstract>...</abstract>
#       <kwd-group>...</kwd-group>            <!-- 关键词 -->
#     </article-meta>
#   </front>
#   <body>
#     <sec><title>...</title><p>...</p></sec> <!-- 章节 -->
#     <fig>...</fig>                          <!-- 图片 -->
#     <table-wrap>...</table-wrap>            <!-- 表格 -->
#     <disp-formula>...</disp-formula>        <!-- 公式 -->
#   </body>
#   <back>
#     <ref-list>...</ref-list>               <!-- 参考文献 -->
#   </back>
# </article>

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Author:
    name: str
    affiliation: Optional[str] = None
    orcid: Optional[str] = None


@dataclass
class Section:
    title: str
    level: int  # 1-6
    paragraphs: list[str] = field(default_factory=list)
    figures: list[dict] = field(default_factory=list)
    tables: list[dict] = field(default_factory=list)
    formulas: list[dict] = field(default_factory=list)


@dataclass
class Article:
    title: str = ""
    authors: list[Author] = field(default_factory=list)
    abstract: str = ""
    keywords: list[str] = field(default_factory=list)
    sections: list[Section] = field(default_factory=list)
    references: list[dict] = field(default_factory=list)


def parse_jats_xml(xml_content: str) -> Article:
    """解析 JATS XML 字符串，返回 Article 对象"""
    # TODO: 使用 lxml 实现完整的 JATS XML 解析
    article = Article()
    # 解析 front → 标题、作者、摘要、关键词
    # 解析 body → 章节、图表、公式
    # 解析 back → 参考文献
    return article
