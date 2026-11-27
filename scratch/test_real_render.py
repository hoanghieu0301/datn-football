import os, re
import http.server
import socketserver
import threading
from playwright.sync_api import sync_playwright

TEMPLATE_DIR = os.path.abspath("src/main/resources/templates")
STATIC_DIR = os.path.abspath("src/main/resources/static")
OUT_DIR = os.path.abspath("scratch/real_rendered_pages")
os.makedirs(OUT_DIR, exist_ok=True)

# Read fragment files
def get_frag(frag_name):
    frag_path = os.path.join(TEMPLATE_DIR, frag_name + ".html")
    if os.path.exists(frag_path):
        with open(frag_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

def process_template(template_rel_path):
    full_path = os.path.join(TEMPLATE_DIR, template_rel_path)
    with open(full_path, "r", encoding="utf-8") as f:
        html = f.read()

    # Replace fragments
    # 1. headClient
    if "fragment/client/headClient" in html:
        head_content = get_frag("fragment/client/headClient")
        html = re.sub(r'<head\s+th:replace="~\{fragment/client/headClient[^"]*"[^>]*></head>', head_content, html)
    # 2. head
    if "fragment/head" in html:
        head_content = get_frag("fragment/head")
        html = re.sub(r'<head\s+th:replace="~\{fragment/head[^"]*"[^>]*></head>', head_content, html)

    # 3. headerClient
    if "fragment/client/headerClient" in html or "headerClient" in html:
        header_content = get_frag("fragment/client/headerClient")
        html = re.sub(r'<header[^>]*th:replace="~\{fragment/client/headerClient[^"]*"[^>]*></header>', header_content, html)
        html = re.sub(r'<div[^>]*th:replace="~\{fragment/client/headerClient[^"]*"[^>]*></div>', header_content, html)

    # 4. footerClient
    if "fragment/client/footerClient" in html:
        footer_content = get_frag("fragment/client/footerClient")
        html = re.sub(r'<footer[^>]*th:replace="~\{fragment/client/footerClient[^"]*"[^>]*></footer>', footer_content, html)

    # 5. navbar
    if "fragment/navbar" in html:
        navbar_content = get_frag("fragment/navbar")
        html = re.sub(r'<div[^>]*th:replace="~\{fragment/navbar[^"]*"[^>]*></div>', navbar_content, html)

    # 6. sidebar
    if "fragment/sidebar" in html:
        sidebar_content = get_frag("fragment/sidebar")
        html = re.sub(r'<div[^>]*th:replace="~\{fragment/sidebar[^"]*"[^>]*></div>', sidebar_content, html)

    # Fix static URLs: th:href="@{/css/...}" -> href="/static/css/..."
    html = re.sub(r'th:href="@\{/([^}]+)\}"', r'href="/static/\1"', html)
    html = re.sub(r'th:src="@\{/([^}]+)\}"', r'src="/static/\1"', html)
    html = re.sub(r'th:src="@\{([^}]+)\}"', r'src="/static/\1"', html)
    html = re.sub(r'href="/css/', r'href="/static/css/', html)
    html = re.sub(r'src="/js/', r'src="/static/js/', html)
    html = re.sub(r'href="/client/', r'href="/static/client/', html)
    html = re.sub(r'src="/client/', r'src="/static/client/', html)
    html = re.sub(r'href="/img/', r'href="/static/img/', html)
    html = re.sub(r'src="/img/', r'src="/static/img/', html)

    # Force visible body & hide preloader
    override_style = """
    <style>
        body { visibility: visible !important; opacity: 1 !important; display: block !important; }
        #preloader { display: none !important; }
        .sidebar { position: fixed; top: 0; left: 0; bottom: 0; width: 250px; }
        .main-content { margin-left: 250px; }
    </style>
    """
    html = html.replace("</head>", override_style + "\n</head>")

    out_name = os.path.basename(template_rel_path)
    out_file = os.path.join(OUT_DIR, out_name)
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html)
    return out_file

f1 = process_template("client/khach-hang-index.html")
f2 = process_template("list/quan-ly-san-bong3.html")
print("Processed:", f1, f2)
