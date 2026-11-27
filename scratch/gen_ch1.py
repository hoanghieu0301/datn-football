import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_helpers import render_svg_to_png, gen_robustness_seq, gen_bce_class

output_dir = "scratch/generated_diagrams"
os.makedirs(output_dir, exist_ok=True)

def generate_chapter1_diagrams():
    print("Generating Chapter 1 diagrams...")
    
    # Hinh 1.2: Quy trình hoạt động nghiệp vụ tổng thể LockPitch
    svg_1_2 = """<svg xmlns="http://www.w3.org/2000/svg" width="920" height="480" viewBox="0 0 920 480" style="background:#ffffff; font-family:Arial, sans-serif;">
      <defs>
        <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#2B3A42"/>
        </marker>
      </defs>
      <!-- Title -->
      <text x="460" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#1A252C">QUY TRÌNH NGHIỆP VỤ TỔNG THỂ HỆ THỐNG ĐẶT SÂN LOCKPITCH</text>
      
      <!-- Nodes -->
      <g transform="translate(40, 70)">
        <rect x="0" y="0" width="140" height="60" rx="8" fill="#E8F4FD" stroke="#1E88E5" stroke-width="2"/>
        <text x="70" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#0D47A1">Khách hàng</text>
        <text x="70" y="44" font-size="11" text-anchor="middle" fill="#333333">Tìm kiếm cụm sân</text>
      </g>
      
      <line x1="180" y1="100" x2="220" y2="100" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>
      
      <g transform="translate(225, 70)">
        <rect x="0" y="0" width="140" height="60" rx="8" fill="#E8F4FD" stroke="#1E88E5" stroke-width="2"/>
        <text x="70" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#0D47A1">Chọn ca sân &amp; ngày</text>
        <text x="70" y="44" font-size="11" text-anchor="middle" fill="#333333">Kiểm tra slot trống</text>
      </g>
      
      <line x1="365" y1="100" x2="405" y2="100" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>
      
      <g transform="translate(410, 70)">
        <rect x="0" y="0" width="140" height="60" rx="8" fill="#FFF8E1" stroke="#FFA000" stroke-width="2"/>
        <text x="70" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#E65100">Chọn dịch vụ</text>
        <text x="70" y="44" font-size="11" text-anchor="middle" fill="#333333">Nước uống / Áo lưới</text>
      </g>

      <line x1="550" y1="100" x2="590" y2="100" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>

      <g transform="translate(595, 70)">
        <rect x="0" y="0" width="140" height="60" rx="8" fill="#E8F5E9" stroke="#43A047" stroke-width="2"/>
        <text x="70" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#1B5E20">Áp dụng Voucher</text>
        <text x="70" y="44" font-size="11" text-anchor="middle" fill="#333333">Tính toán giảm giá</text>
      </g>

      <line x1="735" y1="100" x2="775" y2="100" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>

      <g transform="translate(780, 70)">
        <rect x="0" y="0" width="110" height="60" rx="8" fill="#FCE4EC" stroke="#D81B60" stroke-width="2"/>
        <text x="55" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#880E4F">Thanh toán cọc</text>
        <text x="55" y="44" font-size="11" text-anchor="middle" fill="#333333">Cổng VNPay</text>
      </g>

      <!-- Row 2 -->
      <path d="M 835 130 L 835 200 L 780 200" fill="none" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>
      
      <g transform="translate(620, 170)">
        <rect x="0" y="0" width="155" height="60" rx="8" fill="#EDE7F6" stroke="#5E35B1" stroke-width="2"/>
        <text x="77" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#311B92">Sinh vé điện tử QR</text>
        <text x="77" y="44" font-size="11" text-anchor="middle" fill="#333333">Gửi Email tự động</text>
      </g>

      <line x1="620" y1="200" x2="570" y2="200" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>

      <g transform="translate(410, 170)">
        <rect x="0" y="0" width="155" height="60" rx="8" fill="#E0F2F1" stroke="#00897B" stroke-width="2"/>
        <text x="77" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#004D40">Đến sân &amp; Check-in</text>
        <text x="77" y="44" font-size="11" text-anchor="middle" fill="#333333">Nhân viên quét QR POS</text>
      </g>

      <line x1="410" y1="200" x2="360" y2="200" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>

      <g transform="translate(200, 170)">
        <rect x="0" y="0" width="155" height="60" rx="8" fill="#F3E5F5" stroke="#8E24AA" stroke-width="2"/>
        <text x="77" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#4A148C">Thi đấu &amp; Dịch vụ</text>
        <text x="77" y="44" font-size="11" text-anchor="middle" fill="#333333">Sử dụng ca sân thực tế</text>
      </g>

      <line x1="200" y1="200" x2="150" y2="200" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>

      <g transform="translate(0, 170)">
        <rect x="0" y="0" width="145" height="60" rx="8" fill="#FFF3E0" stroke="#FB8C00" stroke-width="2"/>
        <text x="72" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#E65100">Thanh toán kết thúc</text>
        <text x="72" y="44" font-size="11" text-anchor="middle" fill="#333333">Trừ cọc + Phụ phí</text>
      </g>

      <!-- Row 3: Admin & Review -->
      <path d="M 72 230 L 72 310 L 150 310" fill="none" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>

      <g transform="translate(155, 280)">
        <rect x="0" y="0" width="180" height="60" rx="8" fill="#E8F4FD" stroke="#1E88E5" stroke-width="2"/>
        <text x="90" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#0D47A1">Đánh giá &amp; Nhận xét</text>
        <text x="90" y="44" font-size="11" text-anchor="middle" fill="#333333">Rating sân 1-5 sao</text>
      </g>

      <line x1="335" y1="310" x2="420" y2="310" stroke="#2B3A42" stroke-width="1.8" marker-end="url(#arrow)"/>

      <g transform="translate(425, 280)">
        <rect x="0" y="0" width="220" height="60" rx="8" fill="#E8F5E9" stroke="#43A047" stroke-width="2"/>
        <text x="110" y="26" font-size="12" font-weight="bold" text-anchor="middle" fill="#1B5E20">Cập nhật lịch sử &amp; Doanh thu</text>
        <text x="110" y="44" font-size="11" text-anchor="middle" fill="#333333">Báo cáo tự động / Excel</text>
      </g>
    </svg>"""
    render_svg_to_png(svg_1_2, "Hinh_1_2_Quy_trinh_nghiep_vu.png", 920, 400)

    # Hinh 1.3: Kiến trúc hệ thống phân tầng (Layered Architecture)
    svg_1_3 = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Title -->
      <text x="450" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#1A252C">KIẾN TRÚC HỆ THỐNG PHÂN TẦNG (LAYERED ARCHITECTURE) CỦA LOCKPITCH</text>

      <!-- Tier 1: Presentation Tier -->
      <rect x="50" y="60" width="800" height="85" rx="8" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
      <text x="70" y="85" font-size="13" font-weight="bold" fill="#0D47A1">1. PRESENTATION TIER (TẦNG GIAO DIỆN NGƯỜI DÙNG)</text>
      <rect x="70" y="95" width="230" height="40" rx="5" fill="#ffffff" stroke="#90CAF9"/>
      <text x="185" y="120" font-size="11" text-anchor="middle">Client Portal (Thymeleaf, HTML5, CSS3)</text>
      <rect x="330" y="95" width="240" height="40" rx="5" fill="#ffffff" stroke="#90CAF9"/>
      <text x="450" y="120" font-size="11" text-anchor="middle">Admin &amp; POS Dashboard (Bootstrap 5)</text>
      <rect x="600" y="95" width="230" height="40" rx="5" fill="#ffffff" stroke="#90CAF9"/>
      <text x="715" y="120" font-size="11" text-anchor="middle">Dynamic UI (JS ES6, Fetch API, AJAX)</text>

      <!-- Arrow down -->
      <line x1="450" y1="145" x2="450" y2="175" stroke="#37474F" stroke-width="2" marker-end="url(#arrow)"/>

      <!-- Tier 2: Controller & Security Tier -->
      <rect x="50" y="175" width="800" height="85" rx="8" fill="#EDE7F6" stroke="#4527A0" stroke-width="2"/>
      <text x="70" y="200" font-size="13" font-weight="bold" fill="#311B92">2. WEB &amp; SECURITY CONTROLLER TIER (TẦNG ĐIỀU KHIỂN &amp; BẢO MẬT)</text>
      <rect x="70" y="210" width="230" height="40" rx="5" fill="#ffffff" stroke="#B39DDB"/>
      <text x="185" y="235" font-size="11" text-anchor="middle">Spring MVC Controllers (@Controller)</text>
      <rect x="330" y="210" width="240" height="40" rx="5" fill="#ffffff" stroke="#B39DDB"/>
      <text x="450" y="235" font-size="11" text-anchor="middle">Spring Security &amp; JWT Filter Chain</text>
      <rect x="600" y="210" width="230" height="40" rx="5" fill="#ffffff" stroke="#B39DDB"/>
      <text x="715" y="235" font-size="11" text-anchor="middle">Global Exception Handling (@Advice)</text>

      <!-- Arrow down -->
      <line x1="450" y1="260" x2="450" y2="290" stroke="#37474F" stroke-width="2"/>

      <!-- Tier 3: Business Service Tier -->
      <rect x="50" y="290" width="800" height="85" rx="8" fill="#E8F5E9" stroke="#2E7D32" stroke-width="2"/>
      <text x="70" y="315" font-size="13" font-weight="bold" fill="#1B5E20">3. BUSINESS SERVICE TIER (TẦNG NGHIỆP VỤ &amp; LOGIC HỆ THỐNG)</text>
      <rect x="70" y="325" width="170" height="40" rx="5" fill="#ffffff" stroke="#A5D6A7"/>
      <text x="155" y="350" font-size="11" text-anchor="middle">Booking &amp; POS Service</text>
      <rect x="260" y="325" width="170" height="40" rx="5" fill="#ffffff" stroke="#A5D6A7"/>
      <text x="345" y="350" font-size="11" text-anchor="middle">Venue &amp; Pitch Service</text>
      <rect x="450" y="325" width="170" height="40" rx="5" fill="#ffffff" stroke="#A5D6A7"/>
      <text x="535" y="350" font-size="11" text-anchor="middle">Invoice &amp; Bill Service</text>
      <rect x="640" y="325" width="190" height="40" rx="5" fill="#ffffff" stroke="#A5D6A7"/>
      <text x="735" y="350" font-size="11" text-anchor="middle">VNPay &amp; Mail &amp; Excel Service</text>

      <!-- Arrow down -->
      <line x1="450" y1="375" x2="450" y2="405" stroke="#37474F" stroke-width="2"/>

      <!-- Tier 4: Data & Integration Tier -->
      <rect x="50" y="405" width="800" height="85" rx="8" fill="#FFF3E0" stroke="#E65100" stroke-width="2"/>
      <text x="70" y="430" font-size="13" font-weight="bold" fill="#BF360C">4. DATA ACCESS &amp; EXTERNAL INTEGRATION TIER (TẦNG TRUY XUẤT CSDL &amp; NGOẠI VI)</text>
      <rect x="70" y="440" width="220" height="40" rx="5" fill="#ffffff" stroke="#FFCC80"/>
      <text x="180" y="465" font-size="11" text-anchor="middle">Spring Data JPA / Hibernate ORM</text>
      <rect x="310" y="440" width="160" height="40" rx="5" fill="#ffffff" stroke="#FFCC80"/>
      <text x="390" y="465" font-size="11" text-anchor="middle">MySQL 8.0 Database</text>
      <rect x="490" y="440" width="160" height="40" rx="5" fill="#ffffff" stroke="#FFCC80"/>
      <text x="570" y="465" font-size="11" text-anchor="middle">VNPay Payment Gateway</text>
      <rect x="670" y="440" width="160" height="40" rx="5" fill="#ffffff" stroke="#FFCC80"/>
      <text x="750" y="465" font-size="11" text-anchor="middle">Cloudinary &amp; SMTP Mail</text>
    </svg>"""
    render_svg_to_png(svg_1_3, "Hinh_1_3_Kien_truc_tong_the.png", 900, 520)

    # Hinh 1.4: Mô hình xử lý luồng trong kiến trúc Spring Boot MVC
    svg_1_4 = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="380" viewBox="0 0 900 380" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Title -->
      <text x="450" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#1A252C">MÔ HÌNH XỬ LÝ YÊU CẦU TRONG KIẾN TRÚC SPRING BOOT MVC</text>

      <!-- Client Browser -->
      <rect x="40" y="120" width="130" height="80" rx="6" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
      <text x="105" y="155" font-size="12" font-weight="bold" text-anchor="middle" fill="#0D47A1">Trình duyệt</text>
      <text x="105" y="175" font-size="11" text-anchor="middle" fill="#333333">Client Browser</text>

      <!-- DispatcherServlet -->
      <rect x="230" y="100" width="150" height="120" rx="6" fill="#EDE7F6" stroke="#4527A0" stroke-width="2"/>
      <text x="305" y="145" font-size="13" font-weight="bold" text-anchor="middle" fill="#311B92">Dispatcher</text>
      <text x="305" y="165" font-size="13" font-weight="bold" text-anchor="middle" fill="#311B92">Servlet</text>
      <text x="305" y="190" font-size="10" text-anchor="middle" fill="#555555">(Front Controller)</text>

      <!-- HandlerMapping & Controller -->
      <rect x="440" y="60" width="160" height="70" rx="6" fill="#E8F5E9" stroke="#2E7D32" stroke-width="2"/>
      <text x="520" y="92" font-size="12" font-weight="bold" text-anchor="middle" fill="#1B5E20">Controller</text>
      <text x="520" y="112" font-size="10" text-anchor="middle" fill="#333333">Xử lý business method</text>

      <!-- Service & Repository -->
      <rect x="670" y="60" width="180" height="70" rx="6" fill="#FFF3E0" stroke="#E65100" stroke-width="2"/>
      <text x="760" y="92" font-size="12" font-weight="bold" text-anchor="middle" fill="#BF360C">Service &amp; Repository</text>
      <text x="760" y="112" font-size="10" text-anchor="middle" fill="#333333">Business logic &amp; MySQL DB</text>

      <!-- ViewResolver -->
      <rect x="440" y="200" width="160" height="70" rx="6" fill="#FCE4EC" stroke="#C2185B" stroke-width="2"/>
      <text x="520" y="232" font-size="12" font-weight="bold" text-anchor="middle" fill="#880E4F">ViewResolver</text>
      <text x="520" y="252" font-size="10" text-anchor="middle" fill="#333333">Resolve Thymeleaf template</text>

      <!-- Thymeleaf Template Engine -->
      <rect x="670" y="200" width="180" height="70" rx="6" fill="#E0F7FA" stroke="#00838F" stroke-width="2"/>
      <text x="760" y="232" font-size="12" font-weight="bold" text-anchor="middle" fill="#006064">Thymeleaf Engine</text>
      <text x="760" y="252" font-size="10" text-anchor="middle" fill="#333333">Render HTML with Model</text>

      <!-- Flow arrows -->
      <line x1="170" y1="150" x2="230" y2="150" stroke="#000000" stroke-width="1.5"/>
      <text x="200" y="142" font-size="10" text-anchor="middle">1. HTTP Req</text>

      <line x1="380" y1="120" x2="440" y2="95" stroke="#000000" stroke-width="1.5"/>
      <text x="405" y="100" font-size="10">2. Route</text>

      <line x1="600" y1="95" x2="670" y2="95" stroke="#000000" stroke-width="1.5"/>
      <text x="635" y="88" font-size="10">3. Invoke</text>

      <line x1="670" y1="115" x2="600" y2="115" stroke="#000000" stroke-width="1.5" stroke-dasharray="3,3"/>
      <text x="635" y="128" font-size="10">4. Data</text>

      <line x1="440" y1="115" x2="380" y2="140" stroke="#000000" stroke-width="1.5" stroke-dasharray="3,3"/>
      <text x="400" y="145" font-size="10">5. ViewName</text>

      <line x1="380" y1="180" x2="440" y2="225" stroke="#000000" stroke-width="1.5"/>
      <text x="400" y="210" font-size="10">6. Resolve</text>

      <line x1="600" y1="235" x2="670" y2="235" stroke="#000000" stroke-width="1.5"/>
      <text x="635" y="228" font-size="10">7. Merge</text>

      <line x1="670" y1="255" x2="380" y2="210" stroke="#000000" stroke-width="1.5" stroke-dasharray="3,3"/>
      <text x="510" y="285" font-size="10">8. HTML Result</text>

      <line x1="230" y1="180" x2="170" y2="180" stroke="#000000" stroke-width="1.5" stroke-dasharray="3,3"/>
      <text x="200" y="195" font-size="10" text-anchor="middle">9. Response</text>
    </svg>"""
    render_svg_to_png(svg_1_4, "Hinh_1_4_Mo_hinh_Spring_MVC.png", 900, 380)

    # Hinh 1.5: Quy trình xử lý thanh toán VNPay
    svg_1_5 = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Title -->
      <text x="450" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#1A252C">QUY TRÌNH THANH TOÁN BẢO MẬT QUA CỔNG VNPAY</text>

      <!-- Lifelines -->
      <g transform="translate(100, 50)">
        <rect x="-60" y="0" width="120" height="35" rx="4" fill="#E3F2FD" stroke="#1565C0"/>
        <text x="0" y="22" font-size="12" font-weight="bold" text-anchor="middle">Khách hàng</text>
        <line x1="0" y1="35" x2="0" y2="440" stroke="#888888" stroke-dasharray="4,4"/>
      </g>
      <g transform="translate(340, 50)">
        <rect x="-70" y="0" width="140" height="35" rx="4" fill="#E8F5E9" stroke="#2E7D32"/>
        <text x="0" y="22" font-size="12" font-weight="bold" text-anchor="middle">LockPitch Backend</text>
        <line x1="0" y1="35" x2="0" y2="440" stroke="#888888" stroke-dasharray="4,4"/>
      </g>
      <g transform="translate(580, 50)">
        <rect x="-70" y="0" width="140" height="35" rx="4" fill="#FCE4EC" stroke="#C2185B"/>
        <text x="0" y="22" font-size="12" font-weight="bold" text-anchor="middle">VNPay Gateway</text>
        <line x1="0" y1="35" x2="0" y2="440" stroke="#888888" stroke-dasharray="4,4"/>
      </g>
      <g transform="translate(800, 50)">
        <rect x="-60" y="0" width="120" height="35" rx="4" fill="#FFF3E0" stroke="#E65100"/>
        <text x="0" y="22" font-size="12" font-weight="bold" text-anchor="middle">Ngân hàng / QR</text>
        <line x1="0" y1="35" x2="0" y2="440" stroke="#888888" stroke-dasharray="4,4"/>
      </g>

      <!-- Steps -->
      <!-- 1 -->
      <line x1="100" y1="120" x2="340" y2="120" stroke="#000000" stroke-width="1.5"/>
      <polygon points="340,120 332,116 332,124" fill="#000000"/>
      <text x="120" y="113" font-size="11">1. Chọn đặt sân &amp; bấm "Thanh toán VNPay"</text>

      <!-- 2 -->
      <path d="M 340 135 L 380 135 L 380 155 L 340 155" fill="none" stroke="#000000" stroke-width="1.2"/>
      <polygon points="340,155 346,152 346,158" fill="#000000"/>
      <text x="385" y="148" font-size="11">2. Tạo đơn chờ &amp; ký hash SHA-512</text>

      <!-- 3 -->
      <line x1="340" y1="180" x2="580" y2="180" stroke="#000000" stroke-width="1.5"/>
      <polygon points="580,180 572,176 572,184" fill="#000000"/>
      <text x="360" y="173" font-size="11">3. Chuyển hướng URL thanh toán kèm chữ ký số</text>

      <!-- 4 -->
      <line x1="580" y1="210" x2="100" y2="210" stroke="#000000" stroke-width="1.5"/>
      <polygon points="100,210 108,206 108,214" fill="#000000"/>
      <text x="120" y="203" font-size="11">4. Hiển thị trang thanh toán VNPay (VietQR / ATM)</text>

      <!-- 5 -->
      <line x1="100" y1="250" x2="800" y2="250" stroke="#000000" stroke-width="1.5"/>
      <polygon points="800,250 792,246 792,254" fill="#000000"/>
      <text x="120" y="243" font-size="11">5. Quét mã QR trên Mobile Banking / Nhập thẻ</text>

      <!-- 6 -->
      <line x1="800" y1="290" x2="580" y2="290" stroke="#000000" stroke-width="1.5"/>
      <polygon points="580,290 588,286 588,294" fill="#000000"/>
      <text x="600" y="283" font-size="11">6. Trừ tiền tài khoản &amp; báo thành công</text>

      <!-- 7 -->
      <line x1="580" y1="330" x2="340" y2="330" stroke="#000000" stroke-width="1.5"/>
      <polygon points="340,330 348,326 348,334" fill="#000000"/>
      <text x="360" y="323" font-size="11">7. VNPay gửi kết quả IPN / Return URL kèm vnp_SecureHash</text>

      <!-- 8 -->
      <path d="M 340 345 L 380 345 L 380 365 L 340 365" fill="none" stroke="#000000" stroke-width="1.2"/>
      <polygon points="340,365 346,362 346,368" fill="#000000"/>
      <text x="385" y="358" font-size="11">8. Xác thực chữ ký, khóa ca sân, gửi email</text>

      <!-- 9 -->
      <line x1="340" y1="395" x2="100" y2="395" stroke="#000000" stroke-width="1.5" stroke-dasharray="4,3"/>
      <polyline points="108,391 100,395 108,399" fill="none" stroke="#000000" stroke-width="1.5"/>
      <text x="120" y="388" font-size="11">9. Chuyển hướng màn hình thông báo Đặt sân thành công (Vé QR)</text>
    </svg>"""
    render_svg_to_png(svg_1_5, "Hinh_1_5_Quy_trinh_VNPay.png", 900, 520)

if __name__ == "__main__":
    generate_chapter1_diagrams()
