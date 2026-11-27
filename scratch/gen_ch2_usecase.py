import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_helpers import render_svg_to_png

def generate_usecase_diagrams():
    print("Generating Chapter 2 Use Case diagrams...")

    # Hinh 2.1: Biểu đồ tổng quát các usecase
    svg_2_1 = """<svg xmlns="http://www.w3.org/2000/svg" width="920" height="750" viewBox="0 0 920 750" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Title -->
      <text x="460" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#1A252C">BIỂU ĐỒ USE CASE TỔNG QUÁT HỆ THỐNG LOCKPITCH</text>

      <!-- System Boundary Box -->
      <rect x="230" y="50" width="460" height="670" rx="10" fill="#FAFAFA" stroke="#424242" stroke-width="2"/>
      <text x="245" y="75" font-size="13" font-weight="bold" fill="#424242">Hệ thống LockPitch</text>

      <!-- Actor 1: Khách hàng (Left) -->
      <g transform="translate(80, 200)">
        <circle cx="20" cy="20" r="14" stroke="#0D47A1" stroke-width="2" fill="#E3F2FD"/>
        <line x1="20" y1="34" x2="20" y2="70" stroke="#0D47A1" stroke-width="2"/>
        <line x1="0" y1="48" x2="40" y2="48" stroke="#0D47A1" stroke-width="2"/>
        <line x1="20" y1="70" x2="5" y2="105" stroke="#0D47A1" stroke-width="2"/>
        <line x1="20" y1="70" x2="35" y2="105" stroke="#0D47A1" stroke-width="2"/>
        <text x="20" y="130" font-size="13" font-weight="bold" text-anchor="middle" fill="#0D47A1">Khách hàng</text>
      </g>

      <!-- Actor 2: Nhân viên trực sân / POS (Right Top) -->
      <g transform="translate(800, 150)">
        <circle cx="20" cy="20" r="14" stroke="#2E7D32" stroke-width="2" fill="#E8F5E9"/>
        <line x1="20" y1="34" x2="20" y2="70" stroke="#2E7D32" stroke-width="2"/>
        <line x1="0" y1="48" x2="40" y2="48" stroke="#2E7D32" stroke-width="2"/>
        <line x1="20" y1="70" x2="5" y2="105" stroke="#2E7D32" stroke-width="2"/>
        <line x1="20" y1="70" x2="35" y2="105" stroke="#2E7D32" stroke-width="2"/>
        <text x="20" y="130" font-size="13" font-weight="bold" text-anchor="middle" fill="#2E7D32">Nhân viên POS</text>
      </g>

      <!-- Actor 3: Quản trị viên Admin (Right Bottom) -->
      <g transform="translate(800, 480)">
        <circle cx="20" cy="20" r="14" stroke="#B71C1C" stroke-width="2" fill="#FFEBEE"/>
        <line x1="20" y1="34" x2="20" y2="70" stroke="#B71C1C" stroke-width="2"/>
        <line x1="0" y1="48" x2="40" y2="48" stroke="#B71C1C" stroke-width="2"/>
        <line x1="20" y1="70" x2="5" y2="105" stroke="#B71C1C" stroke-width="2"/>
        <line x1="20" y1="70" x2="35" y2="105" stroke="#B71C1C" stroke-width="2"/>
        <text x="20" y="130" font-size="13" font-weight="bold" text-anchor="middle" fill="#B71C1C">Quản trị viên</text>
      </g>

      <!-- Use Cases (Ovals) -->
      <!-- UC 1: Đăng ký / Đăng nhập -->
      <g transform="translate(380, 80)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Đăng ký / Đăng nhập</text>
      </g>
      <!-- UC 2: Tìm kiếm & xem sân -->
      <g transform="translate(380, 135)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Tìm kiếm &amp; xem sân</text>
      </g>
      <!-- UC 3: Đặt lịch sân trực tuyến -->
      <g transform="translate(380, 190)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Đặt lịch sân trực tuyến</text>
      </g>
      <!-- UC 4: Thanh toán online VNPay -->
      <g transform="translate(380, 245)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Thanh toán VNPay</text>
      </g>
      <!-- UC 5: Đánh giá & nhận xét -->
      <g transform="translate(380, 300)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Đánh giá &amp; nhận xét</text>
      </g>
      <!-- UC 6: Đặt lịch tại quầy POS -->
      <g transform="translate(380, 355)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Đặt lịch tại quầy POS</text>
      </g>
      <!-- UC 7: Quản lý hóa đơn & dịch vụ -->
      <g transform="translate(380, 410)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Quản lý hóa đơn &amp; dịch vụ</text>
      </g>
      <!-- UC 8: Quản lý ca sân & giá -->
      <g transform="translate(380, 465)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Quản lý ca sân &amp; giá</text>
      </g>
      <!-- UC 9: Quản lý sân bóng & cơ sở -->
      <g transform="translate(380, 520)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Quản lý sân &amp; cơ sở</text>
      </g>
      <!-- UC 10: Quản lý phiếu giảm giá -->
      <g transform="translate(380, 575)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Quản lý Voucher giảm giá</text>
      </g>
      <!-- UC 11: Quản lý nhân viên -->
      <g transform="translate(380, 630)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Quản lý nhân viên</text>
      </g>
      <!-- UC 12: Thống kê doanh thu -->
      <g transform="translate(380, 680)">
        <ellipse cx="80" cy="22" rx="75" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="12" text-anchor="middle">Thống kê doanh thu (Excel)</text>
      </g>

      <!-- Connections Khách hàng -->
      <line x1="120" y1="230" x2="380" y2="102" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="230" x2="380" y2="157" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="230" x2="380" y2="212" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="230" x2="380" y2="267" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="230" x2="380" y2="322" stroke="#555555" stroke-width="1.2"/>

      <!-- Connections Nhân viên POS -->
      <line x1="800" y1="200" x2="540" y2="102" stroke="#555555" stroke-width="1.2"/>
      <line x1="800" y1="200" x2="540" y2="377" stroke="#555555" stroke-width="1.2"/>
      <line x1="800" y1="200" x2="540" y2="432" stroke="#555555" stroke-width="1.2"/>
      <line x1="800" y1="200" x2="540" y2="487" stroke="#555555" stroke-width="1.2"/>

      <!-- Connections Admin -->
      <line x1="800" y1="530" x2="540" y2="102" stroke="#555555" stroke-width="1.2"/>
      <line x1="800" y1="530" x2="540" y2="487" stroke="#555555" stroke-width="1.2"/>
      <line x1="800" y1="530" x2="540" y2="542" stroke="#555555" stroke-width="1.2"/>
      <line x1="800" y1="530" x2="540" y2="597" stroke="#555555" stroke-width="1.2"/>
      <line x1="800" y1="530" x2="540" y2="652" stroke="#555555" stroke-width="1.2"/>
      <line x1="800" y1="530" x2="540" y2="702" stroke="#555555" stroke-width="1.2"/>
    </svg>"""
    render_svg_to_png(svg_2_1, "Hinh_2_1_Usecase_tong_quan.png", 920, 750)

    # Hinh 2.2: Biểu đồ các usecase phần quản trị & POS
    svg_2_2 = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="600" viewBox="0 0 900 600" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Title -->
      <text x="450" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#1A252C">BIỂU ĐỒ USE CASE PHÂN HỆ QUẢN TRỊ VÀ ĐIỀU HÀNH POS</text>

      <!-- System Box -->
      <rect x="260" y="50" width="380" height="520" rx="10" fill="#FAFAFA" stroke="#424242" stroke-width="2"/>
      <text x="275" y="75" font-size="13" font-weight="bold" fill="#424242">Phân hệ Quản trị &amp; Thu ngân</text>

      <!-- Actors -->
      <g transform="translate(80, 240)">
        <circle cx="20" cy="20" r="14" stroke="#B71C1C" stroke-width="2" fill="#FFEBEE"/>
        <line x1="20" y1="34" x2="20" y2="70" stroke="#B71C1C" stroke-width="2"/>
        <line x1="0" y1="48" x2="40" y2="48" stroke="#B71C1C" stroke-width="2"/>
        <line x1="20" y1="70" x2="5" y2="105" stroke="#B71C1C" stroke-width="2"/>
        <line x1="20" y1="70" x2="35" y2="105" stroke="#B71C1C" stroke-width="2"/>
        <text x="20" y="130" font-size="13" font-weight="bold" text-anchor="middle" fill="#B71C1C">Quản trị viên</text>
      </g>

      <g transform="translate(740, 240)">
        <circle cx="20" cy="20" r="14" stroke="#2E7D32" stroke-width="2" fill="#E8F5E9"/>
        <line x1="20" y1="34" x2="20" y2="70" stroke="#2E7D32" stroke-width="2"/>
        <line x1="0" y1="48" x2="40" y2="48" stroke="#2E7D32" stroke-width="2"/>
        <line x1="20" y1="70" x2="5" y2="105" stroke="#2E7D32" stroke-width="2"/>
        <line x1="20" y1="70" x2="35" y2="105" stroke="#2E7D32" stroke-width="2"/>
        <text x="20" y="130" font-size="13" font-weight="bold" text-anchor="middle" fill="#2E7D32">Nhân viên POS</text>
      </g>

      <!-- Use cases -->
      <g transform="translate(340, 85)">
        <ellipse cx="110" cy="22" rx="100" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="110" y="27" font-size="12" text-anchor="middle">Quản lý cơ sở &amp; sân bóng</text>
      </g>
      <g transform="translate(340, 145)">
        <ellipse cx="110" cy="22" rx="100" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="110" y="27" font-size="12" text-anchor="middle">Quản lý ca sân &amp; bảng giá</text>
      </g>
      <g transform="translate(340, 205)">
        <ellipse cx="110" cy="22" rx="100" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="110" y="27" font-size="12" text-anchor="middle">Đặt sân trực tiếp tại quầy POS</text>
      </g>
      <g transform="translate(340, 265)">
        <ellipse cx="110" cy="22" rx="100" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="110" y="27" font-size="12" text-anchor="middle">Quản lý hóa đơn &amp; phụ phí</text>
      </g>
      <g transform="translate(340, 325)">
        <ellipse cx="110" cy="22" rx="100" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="110" y="27" font-size="12" text-anchor="middle">Quản lý dịch vụ đồ thuê &amp; nước</text>
      </g>
      <g transform="translate(340, 385)">
        <ellipse cx="110" cy="22" rx="100" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="110" y="27" font-size="12" text-anchor="middle">Quản lý phiếu giảm giá Voucher</text>
      </g>
      <g transform="translate(340, 445)">
        <ellipse cx="110" cy="22" rx="100" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="110" y="27" font-size="12" text-anchor="middle">Quản lý tài khoản &amp; nhân viên</text>
      </g>
      <g transform="translate(340, 505)">
        <ellipse cx="110" cy="22" rx="100" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="110" y="27" font-size="12" text-anchor="middle">Thống kê báo cáo doanh thu</text>
      </g>

      <!-- Connections Admin (All) -->
      <line x1="120" y1="280" x2="340" y2="107" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="280" x2="340" y2="167" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="280" x2="340" y2="227" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="280" x2="340" y2="287" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="280" x2="340" y2="347" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="280" x2="340" y2="407" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="280" x2="340" y2="467" stroke="#555555" stroke-width="1.2"/>
      <line x1="120" y1="280" x2="340" y2="527" stroke="#555555" stroke-width="1.2"/>

      <!-- Connections POS (Subset) -->
      <line x1="740" y1="280" x2="560" y2="227" stroke="#555555" stroke-width="1.2"/>
      <line x1="740" y1="280" x2="560" y2="287" stroke="#555555" stroke-width="1.2"/>
      <line x1="740" y1="280" x2="560" y2="347" stroke="#555555" stroke-width="1.2"/>
      <line x1="740" y1="280" x2="560" y2="167" stroke="#555555" stroke-width="1.2"/>
    </svg>"""
    render_svg_to_png(svg_2_2, "Hinh_2_2_Usecase_quan_tri.png", 900, 600)

    # Hinh 2.3: Biểu đồ phân rã một số usecase nghiệp vụ
    svg_2_3 = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Title -->
      <text x="450" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#1A252C">BIỂU ĐỒ PHÂN RÃ USE CASE ĐẶT SÂN VÀ THANH TOÁN</text>

      <!-- Main Use Case: Đặt lịch sân -->
      <g transform="translate(80, 200)">
        <ellipse cx="90" cy="30" rx="90" ry="30" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
        <text x="90" y="35" font-size="13" font-weight="bold" text-anchor="middle" fill="#0D47A1">Đặt lịch sân bóng</text>
      </g>

      <!-- Include 1: Chọn ngày & ca sân -->
      <g transform="translate(380, 70)">
        <ellipse cx="85" cy="24" rx="85" ry="24" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="85" y="29" font-size="11" text-anchor="middle">Chọn ngày &amp; ca sân</text>
      </g>
      <!-- Include 2: Kiểm tra xung đột lịch -->
      <g transform="translate(380, 150)">
        <ellipse cx="85" cy="24" rx="85" ry="24" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="85" y="29" font-size="11" text-anchor="middle">Kiểm tra trùng lịch</text>
      </g>
      <!-- Extend 1: Chọn dịch vụ phụ trợ -->
      <g transform="translate(380, 230)">
        <ellipse cx="85" cy="24" rx="85" ry="24" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="85" y="29" font-size="11" text-anchor="middle">Chọn dịch vụ phụ trợ</text>
      </g>
      <!-- Extend 2: Áp dụng mã Voucher -->
      <g transform="translate(380, 310)">
        <ellipse cx="85" cy="24" rx="85" ry="24" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="85" y="29" font-size="11" text-anchor="middle">Áp dụng mã giảm giá</text>
      </g>
      <!-- Include 3: Thanh toán đặt cọc -->
      <g transform="translate(380, 390)">
        <ellipse cx="85" cy="24" rx="85" ry="24" fill="#E8F5E9" stroke="#2E7D32" stroke-width="1.8"/>
        <text x="85" y="29" font-size="12" font-weight="bold" text-anchor="middle" fill="#1B5E20">Thanh toán đặt cọc</text>
      </g>

      <!-- Sub usecases of Thanh toán -->
      <g transform="translate(680, 350)">
        <ellipse cx="80" cy="22" rx="80" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="11" text-anchor="middle">Thanh toán qua VNPay</text>
      </g>
      <g transform="translate(680, 430)">
        <ellipse cx="80" cy="22" rx="80" ry="22" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <text x="80" y="27" font-size="11" text-anchor="middle">Thanh toán tiền mặt POS</text>
      </g>

      <!-- Relationships -->
      <!-- Main to Include 1 -->
      <line x1="240" y1="210" x2="380" y2="94" stroke="#555555" stroke-width="1.5" stroke-dasharray="4,4"/>
      <text x="280" y="140" font-size="10" font-style="italic" fill="#555555">&lt;&lt;include&gt;&gt;</text>

      <!-- Main to Include 2 -->
      <line x1="260" y1="220" x2="380" y2="174" stroke="#555555" stroke-width="1.5" stroke-dasharray="4,4"/>
      <text x="290" y="190" font-size="10" font-style="italic" fill="#555555">&lt;&lt;include&gt;&gt;</text>

      <!-- Main to Extend 1 -->
      <line x1="260" y1="235" x2="380" y2="254" stroke="#555555" stroke-width="1.5" stroke-dasharray="4,4"/>
      <text x="290" y="255" font-size="10" font-style="italic" fill="#555555">&lt;&lt;extend&gt;&gt;</text>

      <!-- Main to Extend 2 -->
      <line x1="240" y1="245" x2="380" y2="334" stroke="#555555" stroke-width="1.5" stroke-dasharray="4,4"/>
      <text x="280" y="305" font-size="10" font-style="italic" fill="#555555">&lt;&lt;extend&gt;&gt;</text>

      <!-- Main to Include 3 -->
      <line x1="220" y1="255" x2="380" y2="414" stroke="#555555" stroke-width="1.5" stroke-dasharray="4,4"/>
      <text x="260" y="355" font-size="10" font-style="italic" fill="#555555">&lt;&lt;include&gt;&gt;</text>

      <!-- Thanh toán to VNPay / Cash -->
      <line x1="550" y1="405" x2="680" y2="372" stroke="#555555" stroke-width="1.5"/>
      <line x1="550" y1="418" x2="680" y2="452" stroke="#555555" stroke-width="1.5"/>
    </svg>"""
    render_svg_to_png(svg_2_3, "Hinh_2_3_Phan_ra_usecase_dat_san.png", 900, 520)

if __name__ == "__main__":
    generate_usecase_diagrams()
