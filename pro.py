import gradio as gr
from typing import Dict, List
import traceback

# ----------------------------
# COLOR PALETTE
# ----------------------------

class ColorPaletteGeneratorPro:
    @staticmethod
    def generate_palette(style: str = "modern") -> Dict[str, str]:
        palettes = {
            "modern": {
                "primary": "#3b82f6",
                "secondary": "#8b5cf6",
                "accent": "#ec4899",
                "background": "#0b1120",
                "surface": "#1e293b",
                "text_primary": "#f8fafc",
                "text_secondary": "#cbd5e1",
                "border": "#334155"
            },
            "vibrant": {
                "primary": "#ef4444",
                "secondary": "#f97316",
                "accent": "#f59e0b",
                "background": "#0b1120",
                "surface": "#1e293b",
                "text_primary": "#f8fafc",
                "text_secondary": "#cbd5e1",
                "border": "#334155"
            },
            "neon": {
                "primary": "#00ff9d",
                "secondary": "#00b8ff",
                "accent": "#ff00e5",
                "background": "#0a0a0f",
                "surface": "#1a1a2e",
                "text_primary": "#ffffff",
                "text_secondary": "#a0a0b0",
                "border": "#2a2a3a"
            },
            "corporate": {
                "primary": "#1e3a8a",
                "secondary": "#2563eb",
                "accent": "#3b82f6",
                "background": "#f1f5f9",
                "surface": "#ffffff",
                "text_primary": "#0f172a",
                "text_secondary": "#334155",
                "border": "#cbd5e1"
            }
        }
        return palettes.get(style, palettes["modern"])

# ----------------------------
# PAGE BUILDER
# ----------------------------

class HTMLPageBuilderPro:
    @staticmethod
    def extract_sections(description: str) -> List[str]:
        sections = []
        description_lower = description.lower()
        
        section_keywords = ["hero", "features", "contact", "pricing"]
        
        for keyword in section_keywords:
            if keyword in description_lower:
                sections.append(keyword)
        
        if not sections:
            sections = ["hero", "features", "contact"]
        
        return sections

    @staticmethod
    def generate_section_html(section: str) -> str:
        parts = {
            "hero": """
<section class='hero'>
    <h1>Welcome</h1>
    <p>Build amazing websites</p>
    <button>Get Started</button>
</section>
""",
            "features": """
<section>
    <h2>Features</h2>
    <div class='grid'>
        <div class='card'>Fast</div>
        <div class='card'>Secure</div>
        <div class='card'>Responsive</div>
    </div>
</section>
""",
            "pricing": """
<section>
    <h2>Pricing</h2>
    <div class='grid'>
        <div class='card'>$19 Basic</div>
        <div class='card'>$49 Pro</div>
        <div class='card'>$99 Enterprise</div>
    </div>
</section>
""",
            "contact": """
<section>
    <h2>Contact</h2>
    <form>
        <input placeholder='Name'>
        <input placeholder='Email'>
        <textarea placeholder='Message'></textarea>
        <button>Send</button>
    </form>
</section>
"""
        }
        return parts.get(section, "")

    @staticmethod
    def generate_css(palette: Dict) -> str:
        return f"""
<style>
:root {{
    --primary: {palette['primary']};
    --secondary: {palette['secondary']};
    --accent: {palette['accent']};
    --bg: {palette['background']};
    --surface: {palette['surface']};
    --text: {palette['text_primary']};
    --text-secondary: {palette['text_secondary']};
    --border: {palette['border']};
}}

body {{
    font-family: Arial, sans-serif;
    background: var(--bg);
    color: var(--text);
    padding: 40px;
    margin: 0;
    line-height: 1.6;
}}

h1, h2 {{
    color: var(--text);
}}

.hero {{
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    padding: 60px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 40px;
}}

button {{
    background: var(--accent);
    border: none;
    padding: 12px 20px;
    border-radius: 8px;
    color: white;
    cursor: pointer;
    font-size: 16px;
    transition: opacity 0.3s;
}}

button:hover {{
    opacity: 0.9;
}}

.grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
    margin: 20px 0;
}}

.card {{
    background: var(--surface);
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    border: 1px solid var(--border);
}}

input, textarea {{
    display: block;
    width: 100%;
    margin: 10px 0;
    padding: 10px;
    border: 1px solid var(--border);
    border-radius: 5px;
    background: var(--surface);
    color: var(--text);
    box-sizing: border-box;
}}

section {{
    margin-bottom: 40px;
}}
</style>
"""

# ----------------------------
# GENERATOR FUNCTION
# ----------------------------

def generate_page(description, style):
    try:
        palette = ColorPaletteGeneratorPro.generate_palette(style)
        sections = HTMLPageBuilderPro.extract_sections(description)
        
        html_sections = ""
        for s in sections:
            html_sections += HTMLPageBuilderPro.generate_section_html(s)
        
        css = HTMLPageBuilderPro.generate_css(palette)
        
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Generated Website</title>
    {css}
</head>
<body>
    {html_sections}
</body>
</html>"""
        
        return html
    except Exception as e:
        error_msg = f"Error generating page: {str(e)}<br><br>Traceback:<br>{traceback.format_exc()}"
        return f"<div style='color: red; padding: 20px;'>{error_msg}</div>"

# ----------------------------
# GRADIO APP
# ----------------------------

with gr.Blocks(title="HTML Quick Styler", theme=gr.themes.Soft()) as app:
    gr.Markdown("# 🎨 HTML Website Generator")
    gr.Markdown("Generate beautiful HTML pages with custom color schemes")
    
    with gr.Row():
        with gr.Column(scale=1):
            description = gr.Textbox(
                label="Describe website sections",
                placeholder="Enter keywords like: hero features pricing contact",
                value="hero features contact"
            )
            
            style = gr.Dropdown(
                ["modern", "vibrant", "neon", "corporate"],
                value="modern",
                label="Color Style"
            )
            
            button = gr.Button("Generate Website", variant="primary")
        
        with gr.Column(scale=2):
            output = gr.HTML(label="Generated Website")
    
    button.click(
        fn=generate_page,
        inputs=[description, style],
        outputs=output
    )
    
    gr.Markdown("---\n### Tips:")
    gr.Markdown("- Type 'hero', 'features', 'pricing', or 'contact' in the description")
    gr.Markdown("- Choose different color styles for variety")

# ----------------------------
# RUN APP
# ----------------------------

if __name__ == "__main__":
    print("Starting HTML Quick Styler...")
    print("Access the app at: http://127.0.0.1:7860")
    app.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        debug=True
    )
