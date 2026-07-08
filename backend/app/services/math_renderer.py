"""数学公式渲染服务 — MathML → SVG/PNG"""


class MathRenderer:
    """公式渲染器，将 MathML 转为可视格式"""

    @staticmethod
    def mathml_to_html(mathml_str: str) -> str:
        """将 MathML 包裹为 MathJax/KaTeX 可渲染的 HTML"""
        return f'<math xmlns="http://www.w3.org/1998/Math/MathML">{mathml_str}</math>'

    @staticmethod
    def render_mathjax_script() -> str:
        """返回 MathJax CDN 脚本标签"""
        return (
            '<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/'
            'tex-mml-chtml.js"></script>'
        )
