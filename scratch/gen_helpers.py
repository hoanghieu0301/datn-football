import os
from playwright.sync_api import sync_playwright

output_dir = "scratch/generated_diagrams"
os.makedirs(output_dir, exist_ok=True)

def render_svg_to_png(svg_str, filename, width=950, height=800):
    filepath = os.path.join(output_dir, filename)
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ margin: 0; padding: 20px; background: #ffffff; display: flex; justify-content: center; align-items: center; }}
</style>
</head>
<body>
{svg_str}
</body>
</html>"""
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge")
        page = browser.new_page(viewport={"width": width + 40, "height": height + 40})
        page.set_content(html)
        svg_el = page.locator("svg")
        svg_el.screenshot(path=filepath)
        browser.close()
    print(f"Generated: {filepath}")

# Helper: Robustness Sequence Diagram (Exact style of user image 1)
def gen_robustness_seq(actor_name, ui_name, ctrl_name, entity_name, steps, filename, width=920):
    # steps is a list of tuples:
    # ('msg', from_col, to_col, text)
    # ('ret', from_col, to_col, text)
    # ('self', col, text)
    cols = [actor_name, ui_name, ctrl_name, entity_name]
    n_cols = len(cols)
    col_x = [120 + i * int((width - 240) / (n_cols - 1)) for i in range(n_cols)]
    
    step_height = 36
    header_height = 140
    total_height = header_height + len(steps) * step_height + 60
    
    svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{total_height}" viewBox="0 0 {width} {total_height}" style="background:#ffffff; font-family: Arial, sans-serif;">"""]
    
    # Draw Col 0: Actor
    ax = col_x[0]
    svg.append(f"""
      <g transform="translate({ax - 20}, 40)">
        <circle cx="20" cy="15" r="10" stroke="#7A8B99" stroke-width="2" fill="#EBF2F7"/>
        <line x1="20" y1="25" x2="20" y2="50" stroke="#7A8B99" stroke-width="2"/>
        <line x1="5" y1="35" x2="35" y2="35" stroke="#7A8B99" stroke-width="2"/>
        <line x1="20" y1="50" x2="8" y2="70" stroke="#7A8B99" stroke-width="2"/>
        <line x1="20" y1="50" x2="32" y2="70" stroke="#7A8B99" stroke-width="2"/>
        <text x="20" y="90" font-size="13" font-weight="bold" text-anchor="middle" fill="#000000">{actor_name}</text>
      </g>
      <line x1="{ax}" y1="{header_height}" x2="{ax}" y2="{total_height - 30}" stroke="#A0A0A0" stroke-width="1.5" stroke-dasharray="4,4"/>
    """)
    
    # Draw Col 1: Boundary UI
    bx = col_x[1]
    svg.append(f"""
      <g transform="translate({bx - 30}, 40)">
        <line x1="0" y1="20" x2="0" y2="50" stroke="#7A8B99" stroke-width="2.5"/>
        <line x1="0" y1="35" x2="15" y2="35" stroke="#7A8B99" stroke-width="2.5"/>
        <circle cx="30" cy="35" r="15" stroke="#7A8B99" stroke-width="2" fill="#EBF2F7"/>
        <text x="30" y="90" font-size="13" font-weight="bold" text-anchor="middle" fill="#000000">{ui_name}</text>
      </g>
      <line x1="{bx}" y1="{header_height}" x2="{bx}" y2="{total_height - 30}" stroke="#A0A0A0" stroke-width="1.5" stroke-dasharray="4,4"/>
    """)
    
    # Draw Col 2: Control
    cx = col_x[2]
    svg.append(f"""
      <g transform="translate({cx - 25}, 40)">
        <circle cx="25" cy="35" r="15" stroke="#7A8B99" stroke-width="2" fill="#EBF2F7"/>
        <path d="M 25 20 A 15 15 0 0 1 40 35" fill="none" stroke="#7A8B99" stroke-width="2"/>
        <polygon points="23,16 28,21 21,24" fill="#7A8B99"/>
        <text x="25" y="90" font-size="13" font-weight="bold" text-anchor="middle" fill="#000000">{ctrl_name}</text>
      </g>
      <line x1="{cx}" y1="{header_height}" x2="{cx}" y2="{total_height - 30}" stroke="#A0A0A0" stroke-width="1.5" stroke-dasharray="4,4"/>
    """)
    
    # Draw Col 3: Entity
    ex = col_x[3]
    svg.append(f"""
      <g transform="translate({ex - 25}, 40)">
        <circle cx="25" cy="35" r="15" stroke="#7A8B99" stroke-width="2" fill="#EBF2F7"/>
        <line x1="10" y1="52" x2="40" y2="52" stroke="#7A8B99" stroke-width="2.5"/>
        <text x="25" y="90" font-size="13" font-weight="bold" text-anchor="middle" fill="#000000">{entity_name}</text>
      </g>
      <line x1="{ex}" y1="{header_height}" x2="{ex}" y2="{total_height - 30}" stroke="#A0A0A0" stroke-width="1.5" stroke-dasharray="4,4"/>
    """)
    
    # Draw steps
    curr_y = header_height + 25
    for s in steps:
        stype = s[0]
        if stype == 'msg':
            f_idx, t_idx, text = s[1], s[2], s[3]
            x1, x2 = col_x[f_idx], col_x[t_idx]
            dir_right = x2 > x1
            arrow_x = x2 - 5 if dir_right else x2 + 5
            svg.append(f"""
              <line x1="{x1}" y1="{curr_y}" x2="{x2}" y2="{curr_y}" stroke="#000000" stroke-width="1.5"/>
              <polygon points="{x2},{curr_y} {arrow_x},{curr_y-4} {arrow_x},{curr_y+4}" fill="#000000"/>
              <text x="{min(x1, x2) + 15}" y="{curr_y - 6}" font-size="12" fill="#000000">{text}</text>
            """)
        elif stype == 'ret':
            f_idx, t_idx, text = s[1], s[2], s[3]
            x1, x2 = col_x[f_idx], col_x[t_idx]
            dir_right = x2 > x1
            arrow_x = x2 - 8 if dir_right else x2 + 8
            svg.append(f"""
              <line x1="{x1}" y1="{curr_y}" x2="{x2}" y2="{curr_y}" stroke="#000000" stroke-width="1.5" stroke-dasharray="4,3"/>
              <polyline points="{arrow_x},{curr_y-4} {x2},{curr_y} {arrow_x},{curr_y+4}" fill="none" stroke="#000000" stroke-width="1.5"/>
              <text x="{min(x1, x2) + 15}" y="{curr_y - 6}" font-size="12" fill="#000000">{text}</text>
            """)
        elif stype == 'self':
            idx, text = s[1], s[2]
            x = col_x[idx]
            svg.append(f"""
              <path d="M {x} {curr_y-5} L {x+45} {curr_y-5} L {x+45} {curr_y+15} L {x+5} {curr_y+15}" fill="none" stroke="#000000" stroke-width="1.5"/>
              <polygon points="{x},{curr_y+15} {x+8},{curr_y+11} {x+8},{curr_y+19}" fill="#000000"/>
              <text x="{x + 10}" y="{curr_y - 9}" font-size="12" fill="#000000">{text}</text>
            """)
            curr_y += 10
        curr_y += step_height
        
    svg.append("</svg>")
    render_svg_to_png("\n".join(svg), filename, width, total_height)

# Helper: Analysis Class Diagram (Exact style of sample image7.png)
def gen_bce_class(boundary_methods, ctrl_methods, entity_name, entity_attrs, entity_methods, filename, width=900, height=520):
    svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" style="background:#ffffff; font-family: Arial, sans-serif;">"""]
    
    # Boundary Class box
    b_y = 40
    b_h = 45 + len(boundary_methods) * 22
    svg.append(f"""
      <rect x="40" y="{b_y}" width="250" height="{b_h}" fill="#FDFDFD" stroke="#000000" stroke-width="1.5"/>
      <line x1="40" y1="{b_y + 35}" x2="290" y2="{b_y + 35}" stroke="#000000" stroke-width="1"/>
      <text x="165" y="{b_y + 18}" font-size="11" font-style="italic" text-anchor="middle">&lt;&lt;boundary&gt;&gt;</text>
      <text x="165" y="{b_y + 30}" font-size="13" font-weight="bold" text-anchor="middle">UI Boundary</text>
    """)
    for i, m in enumerate(boundary_methods):
        svg.append(f"""<text x="50" y="{b_y + 55 + i * 22}" font-size="11" fill="#000000">+ {m}</text>""")
        
    # Controller Class box
    c_x = 330
    c_y = 40
    c_h = 45 + len(ctrl_methods) * 22
    svg.append(f"""
      <rect x="{c_x}" y="{c_y}" width="260" height="{c_h}" fill="#FDFDFD" stroke="#000000" stroke-width="1.5"/>
      <line x1="{c_x}" y1="{c_y + 35}" x2="{c_x + 260}" y2="{c_y + 35}" stroke="#000000" stroke-width="1"/>
      <text x="{c_x + 130}" y="{c_y + 18}" font-size="11" font-style="italic" text-anchor="middle">&lt;&lt;control&gt;&gt;</text>
      <text x="{c_x + 130}" y="{c_y + 30}" font-size="13" font-weight="bold" text-anchor="middle">Controller</text>
    """)
    for i, m in enumerate(ctrl_methods):
        svg.append(f"""<text x="{c_x + 12}" y="{c_y + 55 + i * 22}" font-size="11" fill="#000000">+ {m}</text>""")

    # Entity Class box
    e_x = 630
    e_y = 40
    attr_h = len(entity_attrs) * 20
    meth_h = len(entity_methods) * 20
    e_h = 45 + attr_h + meth_h + 15
    svg.append(f"""
      <rect x="{e_x}" y="{e_y}" width="240" height="{e_h}" fill="#FDFDFD" stroke="#000000" stroke-width="1.5"/>
      <line x1="{e_x}" y1="{e_y + 35}" x2="{e_x + 240}" y2="{e_y + 35}" stroke="#000000" stroke-width="1"/>
      <text x="{e_x + 120}" y="{e_y + 18}" font-size="11" font-style="italic" text-anchor="middle">&lt;&lt;entity&gt;&gt;</text>
      <text x="{e_x + 120}" y="{e_y + 30}" font-size="13" font-weight="bold" text-anchor="middle">{entity_name}</text>
    """)
    for i, a in enumerate(entity_attrs):
        svg.append(f"""<text x="{e_x + 12}" y="{e_y + 53 + i * 20}" font-size="11" fill="#000000">- {a}</text>""")
    
    div_y = e_y + 45 + attr_h + 5
    svg.append(f"""<line x1="{e_x}" y1="{div_y}" x2="{e_x + 240}" y2="{div_y}" stroke="#000000" stroke-width="1"/>""")
    for i, m in enumerate(entity_methods):
        svg.append(f"""<text x="{e_x + 12}" y="{div_y + 18 + i * 20}" font-size="11" fill="#000000">+ {m}</text>""")
        
    # Connectors between Boundary -> Control -> Entity
    mid_b = b_y + 50
    mid_c = c_y + 50
    svg.append(f"""
      <line x1="290" y1="{mid_b}" x2="{c_x}" y2="{mid_c}" stroke="#000000" stroke-width="1.5"/>
      <polygon points="{c_x},{mid_c} {c_x-8},{mid_c-4} {c_x-8},{mid_c+4}" fill="#000000"/>
      <line x1="{c_x + 260}" y1="{mid_c}" x2="{e_x}" y2="{mid_c}" stroke="#000000" stroke-width="1.5"/>
      <polygon points="{e_x},{mid_c} {e_x-8},{mid_c-4} {e_x-8},{mid_c+4}" fill="#000000"/>
    """)
    
    svg.append("</svg>")
    render_svg_to_png("\n".join(svg), filename, width, max(height, e_h + 80))

print("Helper functions defined successfully!")
