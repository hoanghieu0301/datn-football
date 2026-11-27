import os
from playwright.sync_api import sync_playwright

def test_render_diagram():
    # Test rendering an SVG diagram to high-res PNG using Edge/Chrome
    svg_content = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="950" viewBox="0 0 900 950" style="background:#ffffff; font-family: Arial, sans-serif;">
      <!-- Actor Admin -->
      <g transform="translate(100, 40)">
        <circle cx="20" cy="15" r="10" stroke="#7A8B99" stroke-width="2" fill="#EBF2F7"/>
        <line x1="20" y1="25" x2="20" y2="50" stroke="#7A8B99" stroke-width="2"/>
        <line x1="5" y1="35" x2="35" y2="35" stroke="#7A8B99" stroke-width="2"/>
        <line x1="20" y1="50" x2="8" y2="70" stroke="#7A8B99" stroke-width="2"/>
        <line x1="20" y1="50" x2="32" y2="70" stroke="#7A8B99" stroke-width="2"/>
        <text x="20" y="90" font-size="13" text-anchor="middle" fill="#000000">Admin</text>
      </g>
      <!-- Lifeline Admin -->
      <line x1="120" y1="140" x2="120" y2="900" stroke="#A0A0A0" stroke-width="1.5" stroke-dasharray="4,4"/>

      <!-- Boundary QuanLySanBongUI -->
      <g transform="translate(300, 40)">
        <!-- Boundary icon: vertical bar + horizontal connect + circle -->
        <line x1="0" y1="20" x2="0" y2="50" stroke="#7A8B99" stroke-width="2.5"/>
        <line x1="0" y1="35" x2="15" y2="35" stroke="#7A8B99" stroke-width="2.5"/>
        <circle cx="30" cy="35" r="15" stroke="#7A8B99" stroke-width="2" fill="#EBF2F7"/>
        <text x="30" y="90" font-size="13" text-anchor="middle" fill="#000000">QuanLySanBongUI</text>
      </g>
      <!-- Lifeline UI -->
      <line x1="330" y1="140" x2="330" y2="900" stroke="#A0A0A0" stroke-width="1.5" stroke-dasharray="4,4"/>

      <!-- Control QuanLySanBongController -->
      <g transform="translate(560, 40)">
        <!-- Control icon: circle with top-right arrow -->
        <circle cx="25" cy="35" r="15" stroke="#7A8B99" stroke-width="2" fill="#EBF2F7"/>
        <path d="M 25 20 A 15 15 0 0 1 40 35" fill="none" stroke="#7A8B99" stroke-width="2"/>
        <polygon points="23,16 28,21 21,24" fill="#7A8B99"/>
        <text x="25" y="90" font-size="13" text-anchor="middle" fill="#000000">QuanLySanBongController</text>
      </g>
      <!-- Lifeline Controller -->
      <line x1="585" y1="140" x2="585" y2="900" stroke="#A0A0A0" stroke-width="1.5" stroke-dasharray="4,4"/>

      <!-- Entity SanBong -->
      <g transform="translate(780, 40)">
        <!-- Entity icon: circle with underline flat base -->
        <circle cx="25" cy="35" r="15" stroke="#7A8B99" stroke-width="2" fill="#EBF2F7"/>
        <line x1="10" y1="52" x2="40" y2="52" stroke="#7A8B99" stroke-width="2"/>
        <text x="25" y="90" font-size="13" text-anchor="middle" fill="#000000">SanBong</text>
      </g>
      <!-- Lifeline Entity -->
      <line x1="805" y1="140" x2="805" y2="900" stroke="#A0A0A0" stroke-width="1.5" stroke-dasharray="4,4"/>

      <!-- Messages -->
      <!-- 1: kichVaoSanBong() -->
      <line x1="120" y1="160" x2="325" y2="160" stroke="#000000" stroke-width="1.5"/>
      <polygon points="328,160 320,156 320,164" fill="#000000"/>
      <text x="130" y="153" font-size="12" fill="#000000">1: kichVaoSanBong()</text>

      <!-- 2: getThongTinSanBong() -->
      <line x1="330" y1="195" x2="580" y2="195" stroke="#000000" stroke-width="1.5"/>
      <polygon points="583,195 575,191 575,199" fill="#000000"/>
      <text x="345" y="188" font-size="12" fill="#000000">2: getThongTinSanBong()</text>

      <!-- 3: getThongTinSanBong() -->
      <line x1="585" y1="230" x2="800" y2="230" stroke="#000000" stroke-width="1.5"/>
      <polygon points="803,230 795,226 795,234" fill="#000000"/>
      <text x="600" y="223" font-size="12" fill="#000000">3: getThongTinSanBong()</text>

      <!-- 4: hienThiThongTinSanBong() (return dashed) -->
      <line x1="585" y1="265" x2="335" y2="265" stroke="#000000" stroke-width="1.5" stroke-dasharray="4,3"/>
      <polyline points="343,260 332,265 343,270" fill="none" stroke="#000000" stroke-width="1.5"/>
      <text x="355" y="258" font-size="12" fill="#000000">4: hienThiThongTinSanBong()</text>

      <!-- 5: kichVaoThemMoi() -->
      <line x1="120" y1="300" x2="325" y2="300" stroke="#000000" stroke-width="1.5"/>
      <polygon points="328,300 320,296 320,304" fill="#000000"/>
      <text x="130" y="293" font-size="12" fill="#000000">5: kichVaoThemMoi()</text>

      <!-- 6: hienThiFormThemMoi() (self call loop) -->
      <path d="M 330 315 L 375 315 L 375 340 L 335 340" fill="none" stroke="#000000" stroke-width="1.5"/>
      <polygon points="332,340 340,336 340,344" fill="#000000"/>
      <text x="340" y="310" font-size="12" fill="#000000">6: hienThiFormThemMoi()</text>

    </svg>"""

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge")
        page = browser.new_page()
        html = f"""<!DOCTYPE html><html><body style="margin:0;padding:20px;background:white;">{svg_content}</body></html>"""
        page.set_content(html)
        svg_el = page.locator("svg")
        svg_el.screenshot(path="scratch/test_seq.png")
        browser.close()
    print("Rendered scratch/test_seq.png successfully!")

test_render_diagram()
