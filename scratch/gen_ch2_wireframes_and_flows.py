import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_helpers import render_svg_to_png

def generate_wireframes_and_flows():
    print("Generating Chapter 2 Wireframes, Navigation, Flows, and ERD...")

    # Wireframe helper: creates browser frame with navbar, content, footer
    def wireframe_shell(title, content_svg, width=880, height=520):
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" style="background:#ffffff; font-family:Arial, sans-serif;">
          <!-- Browser Frame -->
          <rect x="15" y="15" width="{width-30}" height="{height-30}" rx="8" fill="#FFFFFF" stroke="#4A4A4A" stroke-width="1.8"/>
          <!-- Navbar -->
          <line x1="15" y1="65" x2="{width-15}" y2="65" stroke="#4A4A4A" stroke-width="1.5"/>
          <text x="35" y="45" font-size="14" font-weight="bold" fill="#0D47A1">LOCKPITCH</text>
          
          <!-- Search Box -->
          <rect x="150" y="30" width="220" height="24" rx="12" fill="#FFFFFF" stroke="#666666" stroke-width="1.2"/>
          <text x="170" y="46" font-size="11" fill="#888888">Tìm kiếm sân bóng, khu vực...</text>
          
          <!-- User / Auth Buttons -->
          <rect x="{width-180}" y="30" width="70" height="24" rx="4" fill="#E3F2FD" stroke="#1565C0" stroke-width="1"/>
          <text x="{width-145}" y="46" font-size="11" text-anchor="middle" fill="#0D47A1">Tài khoản</text>
          <rect x="{width-95}" y="30" width="70" height="24" rx="4" fill="#D32F2F" stroke="#B71C1C" stroke-width="1"/>
          <text x="{width-60}" y="46" font-size="11" text-anchor="middle" fill="#FFFFFF">Đăng xuất</text>

          <!-- Content Area -->
          <g transform="translate(30, 80)">
            {content_svg}
          </g>

          <!-- Footer -->
          <line x1="15" y1="{height-45}" x2="{width-15}" y2="{height-45}" stroke="#4A4A4A" stroke-width="1.2"/>
          <text x="{width/2}" y="{height-25}" font-size="11" text-anchor="middle" fill="#666666">Footer - Hệ thống đặt lịch sân thể thao LockPitch</text>
        </svg>"""

    # 1. Wireframe Trang chu
    c_home = """
      <!-- Hero Banner -->
      <rect x="0" y="0" width="820" height="110" rx="6" fill="#F0F4F8" stroke="#CCCCCC"/>
      <text x="410" y="45" font-size="18" font-weight="bold" text-anchor="middle" fill="#1E3A8A">NỀN TẢNG ĐẶT LỊCH SÂN BÓNG ĐÁ TRỰC TUYẾN SỐ 1</text>
      <text x="410" y="70" font-size="12" text-anchor="middle" fill="#555555">Đặt sân nhanh chóng - Giữ chỗ tức thì - Thanh toán an toàn qua VNPay</text>
      <rect x="330" y="80" width="160" height="24" rx="12" fill="#1565C0"/>
      <text x="410" y="96" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">ĐẶT SÂN NGAY</text>
      
      <!-- Section: Cụm sân nổi bật -->
      <text x="10" y="145" font-size="14" font-weight="bold" fill="#333333">CỤM SÂN NỔI BẬT GẦN BẠN</text>
      <!-- Cards -->
      <g transform="translate(0, 160)">
        <!-- Card 1 -->
        <rect x="0" y="0" width="190" height="190" rx="6" fill="#FFFFFF" stroke="#CCCCCC"/>
        <rect x="10" y="10" width="170" height="95" rx="4" fill="#E2E8F0"/>
        <text x="95" y="60" font-size="11" text-anchor="middle" fill="#718096">Hình ảnh sân bóng</text>
        <text x="15" y="125" font-size="12" font-weight="bold">Sân bóng Mỹ Đình Star</text>
        <text x="15" y="143" font-size="10" fill="#718096">Đường Lê Đức Thọ, Nam Từ Liêm</text>
        <text x="15" y="160" font-size="11" font-weight="bold" fill="#D32F2F">250.000đ - 450.000đ/ca</text>
        <rect x="15" y="168" width="160" height="18" rx="3" fill="#E3F2FD" stroke="#1565C0"/>
        <text x="95" y="181" font-size="10" text-anchor="middle" fill="#0D47A1">Xem chi tiết &amp; Chọn ca</text>

        <!-- Card 2 -->
        <rect x="210" y="0" width="190" height="190" rx="6" fill="#FFFFFF" stroke="#CCCCCC"/>
        <rect x="220" y="10" width="170" height="95" rx="4" fill="#E2E8F0"/>
        <text x="305" y="60" font-size="11" text-anchor="middle" fill="#718096">Hình ảnh sân bóng</text>
        <text x="225" y="125" font-size="12" font-weight="bold">Sân Cầu Giấy Arena</text>
        <text x="225" y="143" font-size="10" fill="#718096">Dịch Vọng Hậu, Cầu Giấy</text>
        <text x="225" y="160" font-size="11" font-weight="bold" fill="#D32F2F">280.000đ - 500.000đ/ca</text>
        <rect x="225" y="168" width="160" height="18" rx="3" fill="#E3F2FD" stroke="#1565C0"/>
        <text x="305" y="181" font-size="10" text-anchor="middle" fill="#0D47A1">Xem chi tiết &amp; Chọn ca</text>

        <!-- Card 3 -->
        <rect x="420" y="0" width="190" height="190" rx="6" fill="#FFFFFF" stroke="#CCCCCC"/>
        <rect x="430" y="10" width="170" height="95" rx="4" fill="#E2E8F0"/>
        <text x="515" y="60" font-size="11" text-anchor="middle" fill="#718096">Hình ảnh sân bóng</text>
        <text x="435" y="125" font-size="12" font-weight="bold">Sân Thành Phát Sport</text>
        <text x="435" y="143" font-size="10" fill="#718096">Đường Hoàng Minh Giám</text>
        <text x="435" y="160" font-size="11" font-weight="bold" fill="#D32F2F">220.000đ - 420.000đ/ca</text>
        <rect x="435" y="168" width="160" height="18" rx="3" fill="#E3F2FD" stroke="#1565C0"/>
        <text x="515" y="181" font-size="10" text-anchor="middle" fill="#0D47A1">Xem chi tiết &amp; Chọn ca</text>

        <!-- Card 4 -->
        <rect x="630" y="0" width="190" height="190" rx="6" fill="#FFFFFF" stroke="#CCCCCC"/>
        <rect x="640" y="10" width="170" height="95" rx="4" fill="#E2E8F0"/>
        <text x="725" y="60" font-size="11" text-anchor="middle" fill="#718096">Hình ảnh sân bóng</text>
        <text x="645" y="125" font-size="12" font-weight="bold">Sân PVV Thanh Xuân</text>
        <text x="645" y="143" font-size="10" fill="#718096">Nguyễn Huy Tưởng, Thanh Xuân</text>
        <text x="645" y="160" font-size="11" font-weight="bold" fill="#D32F2F">260.000đ - 480.000đ/ca</text>
        <rect x="645" y="168" width="160" height="18" rx="3" fill="#E3F2FD" stroke="#1565C0"/>
        <text x="725" y="181" font-size="10" text-anchor="middle" fill="#0D47A1">Xem chi tiết &amp; Chọn ca</text>
      </g>
    """
    render_svg_to_png(wireframe_shell("Trang chủ LockPitch", c_home, 880, 500), "Hinh_2_26_Wireframe_Trang_chu.png", 880, 500)

    # 2. Wireframe Danh sach san & tim kiem
    c_list = """
      <!-- Filter Sidebar (Left) -->
      <rect x="0" y="0" width="220" height="360" rx="6" fill="#F8FAFC" stroke="#CCCCCC"/>
      <text x="15" y="25" font-size="13" font-weight="bold">BỘ LỌC TÌM KIẾM</text>
      
      <text x="15" y="55" font-size="11" font-weight="bold">Khu vực / Quận Huyện:</text>
      <rect x="15" y="65" width="190" height="24" rx="4" fill="#FFFFFF" stroke="#999999"/>
      <text x="25" y="81" font-size="10">-- Tất cả quận huyện --</text>
      
      <text x="15" y="110" font-size="11" font-weight="bold">Loại sân bóng:</text>
      <text x="25" y="130" font-size="10">[ x ] Sân 7 người</text>
      <text x="25" y="150" font-size="10">[   ] Sân 5 người</text>
      <text x="25" y="170" font-size="10">[   ] Sân 11 người</text>
      
      <text x="15" y="200" font-size="11" font-weight="bold">Khung giờ đá (Ca):</text>
      <text x="25" y="220" font-size="10">[ x ] Ca tối vàng (17h30 - 20h30)</text>
      <text x="25" y="240" font-size="10">[   ] Ca sáng (06h00 - 10h00)</text>
      <text x="25" y="260" font-size="10">[   ] Ca chiều (14h00 - 17h30)</text>
      
      <rect x="15" y="290" width="190" height="26" rx="4" fill="#1565C0"/>
      <text x="110" y="307" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">ÁP DỤNG BỘ LỌC</text>

      <!-- Results List (Right) -->
      <g transform="translate(240, 0)">
        <text x="0" y="20" font-size="13" font-weight="bold">KẾT QUẢ TÌM KIẾM (12 Cụm sân phù hợp)</text>
        
        <!-- Item 1 -->
        <rect x="0" y="35" width="580" height="95" rx="6" fill="#FFFFFF" stroke="#CCCCCC"/>
        <rect x="10" y="45" width="110" height="75" rx="4" fill="#E2E8F0"/>
        <text x="65" y="87" font-size="10" text-anchor="middle" fill="#718096">Ảnh cụm sân</text>
        <text x="135" y="60" font-size="12" font-weight="bold">Cụm sân bóng cỏ nhân tạo Nam Trung Yên</text>
        <text x="135" y="78" font-size="10" fill="#555555">Địa chỉ: KĐT Nam Trung Yên, Cầu Giấy | Khoảng cách: 1.8 km</text>
        <text x="135" y="95" font-size="10" fill="#2E7D32">Tình trạng: Còn 3 ca trống tối nay</text>
        <text x="135" y="112" font-size="11" font-weight="bold" fill="#D32F2F">Giá từ: 300.000đ/ca</text>
        <rect x="470" y="90" width="100" height="26" rx="4" fill="#E3F2FD" stroke="#1565C0"/>
        <text x="520" y="107" font-size="10" font-weight="bold" text-anchor="middle" fill="#0D47A1">Chọn ca sân &gt;</text>

        <!-- Item 2 -->
        <rect x="0" y="145" width="580" height="95" rx="6" fill="#FFFFFF" stroke="#CCCCCC"/>
        <rect x="10" y="155" width="110" height="75" rx="4" fill="#E2E8F0"/>
        <text x="65" y="197" font-size="10" text-anchor="middle" fill="#718096">Ảnh cụm sân</text>
        <text x="135" y="170" font-size="12" font-weight="bold">Cụm sân Thể thao Minh Đức Cầu Giấy</text>
        <text x="135" y="188" font-size="10" fill="#555555">Địa chỉ: Đường Dương Đình Nghệ, Yên Hòa | Khoảng cách: 2.3 km</text>
        <text x="135" y="205" font-size="10" fill="#2E7D32">Tình trạng: Còn 2 ca trống</text>
        <text x="135" y="222" font-size="11" font-weight="bold" fill="#D32F2F">Giá từ: 350.000đ/ca</text>
        <rect x="470" y="200" width="100" height="26" rx="4" fill="#E3F2FD" stroke="#1565C0"/>
        <text x="520" y="217" font-size="10" font-weight="bold" text-anchor="middle" fill="#0D47A1">Chọn ca sân &gt;</text>

        <!-- Item 3 -->
        <rect x="0" y="255" width="580" height="95" rx="6" fill="#FFFFFF" stroke="#CCCCCC"/>
        <rect x="10" y="265" width="110" height="75" rx="4" fill="#E2E8F0"/>
        <text x="65" y="307" font-size="10" text-anchor="middle" fill="#718096">Ảnh cụm sân</text>
        <text x="135" y="280" font-size="12" font-weight="bold">Sân bóng đá Phòng không Không quân</text>
        <text x="135" y="298" font-size="10" fill="#555555">Địa chỉ: Lê Trọng Tấn, Thanh Xuân | Khoảng cách: 3.5 km</text>
        <text x="135" y="315" font-size="10" fill="#D32F2F">Tình trạng: Đã kín ca tối</text>
        <text x="135" y="332" font-size="11" font-weight="bold" fill="#D32F2F">Giá từ: 400.000đ/ca</text>
        <rect x="470" y="310" width="100" height="26" rx="4" fill="#F1F5F9" stroke="#999999"/>
        <text x="520" y="327" font-size="10" text-anchor="middle" fill="#718096">Xem lịch khác</text>
      </g>
    """
    render_svg_to_png(wireframe_shell("Danh sách sân bóng", c_list, 880, 500), "Hinh_2_27_Wireframe_Danh_sach_san.png", 880, 500)

    # 3. Wireframe Chi tiet san & chon ca san
    c_detail = """
      <text x="0" y="15" font-size="14" font-weight="bold">CHI TIẾT CỤM SÂN: SÂN BÓNG MỸ ĐÌNH STAR</text>
      <text x="0" y="35" font-size="11" fill="#666666">Địa chỉ: Số 2 Lê Đức Thọ, Nam Từ Liêm, Hà Nội | Hotline: 0988.123.456</text>
      
      <!-- Date Picker Bar -->
      <g transform="translate(0, 50)">
        <rect x="0" y="0" width="820" height="40" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>
        <text x="15" y="25" font-size="11" font-weight="bold">Chọn ngày thi đấu:</text>
        <rect x="130" y="8" width="110" height="24" rx="3" fill="#1565C0"/>
        <text x="185" y="24" font-size="10" text-anchor="middle" fill="#FFFFFF">Hôm nay (14/11)</text>
        <rect x="250" y="8" width="110" height="24" rx="3" fill="#FFFFFF" stroke="#999999"/>
        <text x="305" y="24" font-size="10" text-anchor="middle">Ngày mai (15/11)</text>
        <rect x="370" y="8" width="110" height="24" rx="3" fill="#FFFFFF" stroke="#999999"/>
        <text x="425" y="24" font-size="10" text-anchor="middle">Chủ nhật (16/11)</text>
      </g>

      <!-- Matrix of Pitches & Shifts -->
      <g transform="translate(0, 105)">
        <text x="0" y="15" font-size="12" font-weight="bold">SƠ ĐỒ CA SÂN THEO THỜI GIAN THỰC (Bấm vào ca màu xanh để đặt):</text>
        
        <!-- Table header -->
        <rect x="0" y="25" width="820" height="28" fill="#E2E8F0" stroke="#CBD5E1"/>
        <text x="60" y="43" font-size="10" font-weight="bold" text-anchor="middle">Sân con</text>
        <text x="190" y="43" font-size="10" font-weight="bold" text-anchor="middle">Ca 1 (16h00-17h30)</text>
        <text x="340" y="43" font-size="10" font-weight="bold" text-anchor="middle">Ca 2 (17h30-19h00)</text>
        <text x="490" y="43" font-size="10" font-weight="bold" text-anchor="middle">Ca 3 (19h00-20h30)</text>
        <text x="640" y="43" font-size="10" font-weight="bold" text-anchor="middle">Ca 4 (20h30-22h00)</text>
        <text x="760" y="43" font-size="10" font-weight="bold" text-anchor="middle">Thao tác</text>

        <!-- Row 1: Sân 7A -->
        <rect x="0" y="53" width="820" height="55" fill="#FFFFFF" stroke="#CBD5E1"/>
        <text x="60" y="83" font-size="11" font-weight="bold" text-anchor="middle">Sân 7A</text>
        
        <!-- Shift 1 -->
        <rect x="130" y="60" width="120" height="40" rx="4" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="190" y="78" font-size="10" font-weight="bold" text-anchor="middle" fill="#15803D">TRỐNG</text>
        <text x="190" y="92" font-size="9" text-anchor="middle" fill="#15803D">300.000đ</text>

        <!-- Shift 2 -->
        <rect x="280" y="60" width="120" height="40" rx="4" fill="#FEE2E2" stroke="#DC2626"/>
        <text x="340" y="78" font-size="10" font-weight="bold" text-anchor="middle" fill="#B91C1C">ĐÃ ĐẶT</text>
        <text x="340" y="92" font-size="9" text-anchor="middle" fill="#B91C1C">FC Dragon</text>

        <!-- Shift 3 (Selected) -->
        <rect x="430" y="60" width="120" height="40" rx="4" fill="#BFDBFE" stroke="#2563EB" stroke-width="2"/>
        <text x="490" y="78" font-size="10" font-weight="bold" text-anchor="middle" fill="#1D4ED8">ĐANG CHỌN</text>
        <text x="490" y="92" font-size="9" text-anchor="middle" fill="#1D4ED8">450.000đ</text>

        <!-- Shift 4 -->
        <rect x="580" y="60" width="120" height="40" rx="4" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="640" y="78" font-size="10" font-weight="bold" text-anchor="middle" fill="#15803D">TRỐNG</text>
        <text x="640" y="92" font-size="9" text-anchor="middle" fill="#15803D">350.000đ</text>

        <rect x="720" y="66" width="80" height="28" rx="4" fill="#16A34A"/>
        <text x="760" y="84" font-size="10" font-weight="bold" text-anchor="middle" fill="#FFFFFF">ĐẶT SÂN</text>

        <!-- Row 2: Sân 7B -->
        <rect x="0" y="108" width="820" height="55" fill="#FFFFFF" stroke="#CBD5E1"/>
        <text x="60" y="138" font-size="11" font-weight="bold" text-anchor="middle">Sân 7B</text>
        <rect x="130" y="115" width="120" height="40" rx="4" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="190" y="133" font-size="10" font-weight="bold" text-anchor="middle" fill="#15803D">TRỐNG</text>
        <text x="190" y="147" font-size="9" text-anchor="middle" fill="#15803D">300.000đ</text>
        <rect x="280" y="115" width="120" height="40" rx="4" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="340" y="133" font-size="10" font-weight="bold" text-anchor="middle" fill="#15803D">TRỐNG</text>
        <text x="340" y="147" font-size="9" text-anchor="middle" fill="#15803D">450.000đ</text>
        <rect x="430" y="115" width="120" height="40" rx="4" fill="#FEE2E2" stroke="#DC2626"/>
        <text x="490" y="133" font-size="10" font-weight="bold" text-anchor="middle" fill="#B91C1C">ĐÃ ĐẶT</text>
        <text x="490" y="147" font-size="9" text-anchor="middle" fill="#B91C1C">FC Du Học</text>
        <rect x="580" y="115" width="120" height="40" rx="4" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="640" y="133" font-size="10" font-weight="bold" text-anchor="middle" fill="#15803D">TRỐNG</text>
        <text x="640" y="147" font-size="9" text-anchor="middle" fill="#15803D">350.000đ</text>
        <rect x="720" y="121" width="80" height="28" rx="4" fill="#16A34A"/>
        <text x="760" y="139" font-size="10" font-weight="bold" text-anchor="middle" fill="#FFFFFF">ĐẶT SÂN</text>
      </g>

      <!-- Selection summary bottom box -->
      <g transform="translate(0, 280)">
        <rect x="0" y="0" width="820" height="50" rx="6" fill="#EFF6FF" stroke="#3B82F6"/>
        <text x="20" y="28" font-size="11" font-weight="bold" fill="#1E40AF">ĐÃ CHỌN: Sân 7A | Ca 3 (19h00 - 20h30) | Ngày 14/11/2026 | Tiền sân: 450.000đ</text>
        <rect x="670" y="10" width="130" height="30" rx="4" fill="#2563EB"/>
        <text x="735" y="29" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">TIẾP TỤC ĐẶT CỌC &gt;</text>
      </g>
    """
    render_svg_to_png(wireframe_shell("Chi tiết sân và chọn ca", c_detail, 880, 500), "Hinh_2_28_Wireframe_Chi_tiet_san_ca.png", 880, 500)

    # 4. Wireframe Thanh toan dat coc (Matching user image 2 exactly!)
    c_checkout = """
      <text x="0" y="15" font-size="14" font-weight="bold">THÔNG TIN ĐẶT SÂN VÀ THANH TOÁN ĐẶT CỌC</text>
      
      <!-- Left side: Form info -->
      <g transform="translate(0, 35)">
        <text x="0" y="15" font-size="12" font-weight="bold">1. Thông tin người đặt</text>
        <rect x="0" y="25" width="480" height="35" rx="4" fill="#FFFFFF" stroke="#999999"/>
        <text x="15" y="47" font-size="11" fill="#333333">Nguyễn Quang Sơn - 0987.654.321 - sonnq@haui.edu.vn</text>

        <text x="0" y="85" font-size="12" font-weight="bold">2. Phương thức thanh toán</text>
        <rect x="0" y="95" width="480" height="32" rx="4" fill="#F8FAFC" stroke="#999999"/>
        <text x="15" y="115" font-size="11">[ x ] Cổng thanh toán trực tuyến VNPay (Quét mã VietQR / ATM Nội địa)</text>
        
        <rect x="0" y="135" width="480" height="32" rx="4" fill="#FFFFFF" stroke="#CCCCCC"/>
        <text x="15" y="155" font-size="11">[   ] Thanh toán chuyển khoản ngân hàng trực tiếp</text>

        <text x="0" y="195" font-size="12" font-weight="bold">3. Dịch vụ thêm &amp; Mã giảm giá (Voucher)</text>
        <rect x="0" y="205" width="340" height="30" rx="4" fill="#FFFFFF" stroke="#999999"/>
        <text x="15" y="224" font-size="10" fill="#888888">Nhập mã Voucher giảm giá (nếu có)</text>
        <rect x="350" y="205" width="130" height="30" rx="4" fill="#1565C0"/>
        <text x="415" y="224" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">ÁP DỤNG</text>
      </g>

      <!-- Right side: Payment Summary box (Exactly like user image 2) -->
      <g transform="translate(520, 35)">
        <rect x="0" y="0" width="300" height="240" rx="8" fill="#F8FAFC" stroke="#4A4A4A" stroke-width="1.5"/>
        <text x="150" y="30" font-size="13" font-weight="bold" text-anchor="middle">TỔNG KẾT ĐƠN ĐẶT SÂN</text>
        <line x1="20" y1="45" x2="280" y2="45" stroke="#DDDDDD"/>
        
        <text x="25" y="70" font-size="11" fill="#555555">Tiền ca sân (Sân 7A - Ca 3):</text>
        <text x="275" y="70" font-size="11" font-weight="bold" text-anchor="end">450.000 đ</text>

        <text x="25" y="95" font-size="11" fill="#555555">Dịch vụ (Nước khoáng + Áo lưới):</text>
        <text x="275" y="95" font-size="11" font-weight="bold" text-anchor="end">50.000 đ</text>

        <text x="25" y="120" font-size="11" fill="#15803D">Giảm giá Voucher (LOCKPITCH50):</text>
        <text x="275" y="120" font-size="11" font-weight="bold" fill="#15803D" text-anchor="end">-50.000 đ</text>

        <line x1="20" y1="135" x2="280" y2="135" stroke="#DDDDDD"/>

        <text x="25" y="155" font-size="12" font-weight="bold">Tổng tiền thanh toán:</text>
        <text x="275" y="155" font-size="13" font-weight="bold" fill="#D32F2F" text-anchor="end">450.000 đ</text>

        <text x="25" y="175" font-size="11" font-style="italic" fill="#555555">Tiền đặt cọc giữ chỗ (50%):</text>
        <text x="275" y="175" font-size="12" font-weight="bold" fill="#1565C0" text-anchor="end">225.000 đ</text>

        <!-- Button Dat hang / Thanh toan -->
        <rect x="25" y="195" width="250" height="32" rx="6" fill="#FBBF24" stroke="#D97706"/>
        <text x="150" y="215" font-size="12" font-weight="bold" text-anchor="middle" fill="#000000">XÁC NHẬN THANH TOÁN VNPAY</text>
      </g>
    """
    render_svg_to_png(wireframe_shell("Màn hình thanh toán đặt cọc", c_checkout, 880, 480), "Hinh_2_29_Wireframe_Thanh_toan_dat_coc.png", 880, 480)

    # 5. Wireframe Dang nhap / Dang ky (Matching user image 2 exactly!)
    svg_auth = """<svg xmlns="http://www.w3.org/2000/svg" width="880" height="480" viewBox="0 0 880 480" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Register Box (Left) -->
      <g transform="translate(60, 30)">
        <rect x="0" y="0" width="340" height="400" rx="8" fill="#FFFFFF" stroke="#4A4A4A" stroke-width="1.8"/>
        <text x="170" y="40" font-size="15" font-weight="bold" text-anchor="middle">ĐĂNG KÝ</text>
        
        <text x="40" y="80" font-size="11" font-weight="bold">Họ Tên:</text>
        <rect x="40" y="90" width="260" height="32" rx="4" fill="#FFFFFF" stroke="#666666"/>
        
        <text x="40" y="145" font-size="11" font-weight="bold">Email:</text>
        <rect x="40" y="155" width="260" height="32" rx="4" fill="#FFFFFF" stroke="#666666"/>
        
        <text x="40" y="210" font-size="11" font-weight="bold">Số điện thoại:</text>
        <rect x="40" y="220" width="260" height="32" rx="4" fill="#FFFFFF" stroke="#666666"/>

        <text x="40" y="275" font-size="11" font-weight="bold">Mật khẩu:</text>
        <rect x="40" y="285" width="260" height="32" rx="4" fill="#FFFFFF" stroke="#666666"/>

        <rect x="40" y="340" width="260" height="36" rx="4" fill="#BFDBFE" stroke="#3B82F6"/>
        <text x="170" y="362" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E3A8A">ĐĂNG KÝ</text>
      </g>

      <!-- Login Box (Right) -->
      <g transform="translate(480, 30)">
        <rect x="0" y="0" width="340" height="400" rx="8" fill="#FFFFFF" stroke="#4A4A4A" stroke-width="1.8"/>
        <text x="170" y="40" font-size="15" font-weight="bold" text-anchor="middle">ĐĂNG NHẬP</text>
        
        <text x="40" y="110" font-size="11" font-weight="bold">Email:</text>
        <rect x="40" y="125" width="260" height="34" rx="4" fill="#FFFFFF" stroke="#666666"/>
        
        <text x="40" y="195" font-size="11" font-weight="bold">Mật khẩu:</text>
        <rect x="40" y="210" width="260" height="34" rx="4" fill="#FFFFFF" stroke="#666666"/>

        <text x="210" y="265" font-size="10" fill="#2563EB">Quên mật khẩu?</text>

        <rect x="40" y="295" width="260" height="36" rx="4" fill="#BFDBFE" stroke="#3B82F6"/>
        <text x="170" y="317" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E3A8A">ĐĂNG NHẬP</text>
      </g>
    </svg>"""
    render_svg_to_png(svg_auth, "Hinh_2_30_Wireframe_Dang_nhap_dang_ky.png", 880, 480)

    # 6. Wireframe Lich su dat san
    c_hist = """
      <text x="0" y="15" font-size="14" font-weight="bold">LỊCH SỬ ĐẶT SÂN VÀ VÉ ĐIỆN TỬ</text>
      
      <!-- Table of bookings -->
      <g transform="translate(0, 35)">
        <rect x="0" y="0" width="820" height="30" fill="#E2E8F0" stroke="#CBD5E1"/>
        <text x="50" y="20" font-size="10" font-weight="bold" text-anchor="middle">Mã đơn</text>
        <text x="160" y="20" font-size="10" font-weight="bold" text-anchor="middle">Cụm sân &amp; Sân</text>
        <text x="290" y="20" font-size="10" font-weight="bold" text-anchor="middle">Khung giờ (Ca)</text>
        <text x="400" y="20" font-size="10" font-weight="bold" text-anchor="middle">Ngày thi đấu</text>
        <text x="500" y="20" font-size="10" font-weight="bold" text-anchor="middle">Đã cọc</text>
        <text x="610" y="20" font-size="10" font-weight="bold" text-anchor="middle">Trạng thái</text>
        <text x="730" y="20" font-size="10" font-weight="bold" text-anchor="middle">Thao tác</text>

        <!-- Row 1 -->
        <rect x="0" y="30" width="820" height="50" fill="#FFFFFF" stroke="#CBD5E1"/>
        <text x="50" y="60" font-size="10" font-weight="bold" text-anchor="middle" fill="#1565C0">#LP-9821</text>
        <text x="160" y="60" font-size="10" text-anchor="middle">Mỹ Đình Star (Sân 7A)</text>
        <text x="290" y="60" font-size="10" text-anchor="middle">19h00 - 20h30</text>
        <text x="400" y="60" font-size="10" text-anchor="middle">14/11/2026</text>
        <text x="500" y="60" font-size="10" font-weight="bold" text-anchor="middle" fill="#15803D">225.000 đ</text>
        <rect x="560" y="44" width="100" height="22" rx="3" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="610" y="58" font-size="9" font-weight="bold" text-anchor="middle" fill="#15803D">ĐÃ XÁC NHẬN</text>
        
        <rect x="680" y="44" width="90" height="22" rx="3" fill="#E3F2FD" stroke="#1565C0"/>
        <text x="725" y="58" font-size="9" text-anchor="middle" fill="#0D47A1">Xem vé QR</text>

        <!-- Row 2 -->
        <rect x="0" y="80" width="820" height="50" fill="#FFFFFF" stroke="#CBD5E1"/>
        <text x="50" y="110" font-size="10" font-weight="bold" text-anchor="middle" fill="#1565C0">#LP-9750</text>
        <text x="160" y="110" font-size="10" text-anchor="middle">Cầu Giấy Arena (Sân 7B)</text>
        <text x="290" y="110" font-size="10" text-anchor="middle">17h30 - 19h00</text>
        <text x="400" y="110" font-size="10" text-anchor="middle">10/11/2026</text>
        <text x="500" y="110" font-size="10" font-weight="bold" text-anchor="middle" fill="#15803D">500.000 đ</text>
        <rect x="560" y="94" width="100" height="22" rx="3" fill="#F1F5F9" stroke="#94A3B8"/>
        <text x="610" y="108" font-size="9" text-anchor="middle" fill="#475569">HOÀN THÀNH</text>

        <rect x="680" y="94" width="90" height="22" rx="3" fill="#FEF3C7" stroke="#D97706"/>
        <text x="725" y="108" font-size="9" text-anchor="middle" fill="#B45309">Đánh giá sao</text>
      </g>
    """
    render_svg_to_png(wireframe_shell("Lịch sử đặt sân", c_hist, 880, 480), "Hinh_2_31_Wireframe_Lich_su_dat_san.png", 880, 480)

    # 7. Wireframe POS ban lam viec
    c_pos = """
      <text x="0" y="15" font-size="14" font-weight="bold">BÀN LÀM VIỆC BÁN HÀNG VÀ ĐẶT SÂN TẠI QUẦY (POS THU NGÂN)</text>
      
      <!-- Left side: Timeline matrix -->
      <g transform="translate(0, 35)">
        <rect x="0" y="0" width="530" height="300" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/>
        <rect x="0" y="0" width="530" height="30" fill="#E2E8F0"/>
        <text x="15" y="20" font-size="11" font-weight="bold">Trực quan ca sân hôm nay (Click để nhận ca / thêm dịch vụ):</text>

        <!-- Sân 7A -->
        <text x="15" y="60" font-size="11" font-weight="bold">Sân 7A:</text>
        <rect x="80" y="45" width="100" height="35" rx="3" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="130" y="65" font-size="9" text-anchor="middle" fill="#15803D">Ca 1: Trống</text>
        <rect x="190" y="45" width="100" height="35" rx="3" fill="#FEE2E2" stroke="#DC2626"/>
        <text x="240" y="65" font-size="9" text-anchor="middle" fill="#B91C1C">Ca 2: FC Hải Âu</text>
        <rect x="300" y="45" width="100" height="35" rx="3" fill="#BFDBFE" stroke="#2563EB"/>
        <text x="350" y="65" font-size="9" text-anchor="middle" fill="#1D4ED8">Ca 3: Đang đá</text>
        <rect x="410" y="45" width="100" height="35" rx="3" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="460" y="65" font-size="9" text-anchor="middle" fill="#15803D">Ca 4: Trống</text>

        <!-- Sân 7B -->
        <text x="15" y="120" font-size="11" font-weight="bold">Sân 7B:</text>
        <rect x="80" y="105" width="100" height="35" rx="3" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="130" y="125" font-size="9" text-anchor="middle" fill="#15803D">Ca 1: Trống</text>
        <rect x="190" y="105" width="100" height="35" rx="3" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="240" y="125" font-size="9" text-anchor="middle" fill="#15803D">Ca 2: Trống</text>
        <rect x="300" y="105" width="100" height="35" rx="3" fill="#FEE2E2" stroke="#DC2626"/>
        <text x="350" y="125" font-size="9" text-anchor="middle" fill="#B91C1C">Ca 3: FC HaUI</text>
        <rect x="410" y="105" width="100" height="35" rx="3" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="460" y="125" font-size="9" text-anchor="middle" fill="#15803D">Ca 4: Trống</text>
      </g>

      <!-- Right side: POS Cart / Checkout Panel -->
      <g transform="translate(550, 35)">
        <rect x="0" y="0" width="270" height="300" rx="6" fill="#F8FAFC" stroke="#4A4A4A"/>
        <rect x="0" y="0" width="270" height="30" fill="#E2E8F0"/>
        <text x="135" y="20" font-size="11" font-weight="bold" text-anchor="middle">HÓA ĐƠN QUẦY THU NGÂN</text>

        <text x="15" y="55" font-size="10">Khách: Anh Hoàng (0982.111.222)</text>
        <text x="15" y="75" font-size="10">Ca: Sân 7A - Ca 3 (19h00 - 20h30)</text>
        <text x="15" y="95" font-size="10">Tiền sân: 450.000 đ (Đã cọc 200.000 đ)</text>
        <line x1="15" y1="105" x2="255" y2="105" stroke="#CCCCCC"/>

        <text x="15" y="125" font-size="10" font-weight="bold">+ Thêm nước uống / Đồ thuê:</text>
        <text x="20" y="145" font-size="9">- 5 Nước khoáng Lavie: 50.000 đ</text>
        <text x="20" y="165" font-size="9">- 2 Bộ áo lưới tập: 30.000 đ</text>
        <text x="20" y="185" font-size="9">- Phụ phí chiếu sáng quá giờ: 40.000 đ</text>
        <line x1="15" y1="195" x2="255" y2="195" stroke="#CCCCCC"/>

        <text x="15" y="220" font-size="11" font-weight="bold">Còn phải thu:</text>
        <text x="255" y="220" font-size="12" font-weight="bold" fill="#D32F2F" text-anchor="end">370.000 đ</text>

        <rect x="15" y="245" width="115" height="32" rx="4" fill="#16A34A"/>
        <text x="72" y="265" font-size="10" font-weight="bold" text-anchor="middle" fill="#FFFFFF">TIỀN MẶT</text>
        <rect x="140" y="245" width="115" height="32" rx="4" fill="#2563EB"/>
        <text x="197" y="265" font-size="10" font-weight="bold" text-anchor="middle" fill="#FFFFFF">QUÉT VIETQR</text>
      </g>
    """
    render_svg_to_png(wireframe_shell("Bàn làm việc POS quầy", c_pos, 880, 480), "Hinh_2_32_Wireframe_POS_ban_lam_viec.png", 880, 480)

    # 8. Wireframe Admin Dashboard (Matching user image 2 exactly!)
    svg_admin = """<svg xmlns="http://www.w3.org/2000/svg" width="880" height="500" viewBox="0 0 880 500" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Border -->
      <rect x="15" y="15" width="850" height="470" rx="8" fill="#FFFFFF" stroke="#4A4A4A" stroke-width="1.8"/>
      
      <!-- Top Title -->
      <text x="235" y="45" font-size="14" font-weight="bold">DASHBOARD QUẢN TRỊ VIÊN</text>
      <line x1="210" y1="60" x2="865" y2="60" stroke="#CCCCCC"/>

      <!-- Sidebar (Left) -->
      <g transform="translate(30, 30)">
        <rect x="0" y="0" width="160" height="430" rx="4" fill="#FFFFFF" stroke="#4A4A4A" stroke-width="1.2"/>
        <rect x="10" y="15" width="140" height="26" rx="4" fill="#BAE6FD" stroke="#0284C7"/>
        <text x="80" y="32" font-size="11" font-weight="bold" text-anchor="middle">Dashboard</text>
        
        <rect x="10" y="50" width="140" height="26" rx="4" fill="#BAE6FD" stroke="#0284C7"/>
        <text x="80" y="67" font-size="11" text-anchor="middle">Quản lý cụm sân</text>
        
        <rect x="10" y="85" width="140" height="26" rx="4" fill="#BAE6FD" stroke="#0284C7"/>
        <text x="80" y="102" font-size="11" text-anchor="middle">Quản lý ca sân</text>

        <rect x="10" y="120" width="140" height="26" rx="4" fill="#BAE6FD" stroke="#0284C7"/>
        <text x="80" y="137" font-size="11" text-anchor="middle">Quản lý hóa đơn</text>

        <rect x="10" y="155" width="140" height="26" rx="4" fill="#BAE6FD" stroke="#0284C7"/>
        <text x="80" y="172" font-size="11" text-anchor="middle">Dịch vụ &amp; Đồ thuê</text>

        <rect x="10" y="190" width="140" height="26" rx="4" fill="#BAE6FD" stroke="#0284C7"/>
        <text x="80" y="207" font-size="11" text-anchor="middle">Phiếu giảm giá</text>

        <rect x="10" y="225" width="140" height="26" rx="4" fill="#BAE6FD" stroke="#0284C7"/>
        <text x="80" y="242" font-size="11" text-anchor="middle">Khách hàng</text>

        <rect x="10" y="260" width="140" height="26" rx="4" fill="#BAE6FD" stroke="#0284C7"/>
        <text x="80" y="277" font-size="11" text-anchor="middle">Thống kê doanh thu</text>

        <rect x="10" y="380" width="140" height="30" rx="4" fill="#DC2626"/>
        <text x="80" y="400" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">Đăng xuất</text>
      </g>

      <!-- Main Content (Right) -->
      <g transform="translate(210, 75)">
        <!-- Stat Cards (Exactly like user image 2) -->
        <rect x="15" y="0" width="140" height="65" rx="6" fill="#FFFFFF" stroke="#666666"/>
        <text x="85" y="25" font-size="10" text-anchor="middle">Tổng đơn đặt</text>
        <text x="85" y="48" font-size="16" font-weight="bold" text-anchor="middle">128</text>

        <rect x="175" y="0" width="140" height="65" rx="6" fill="#FFFFFF" stroke="#666666"/>
        <text x="245" y="25" font-size="10" text-anchor="middle">Số sân bóng</text>
        <text x="245" y="48" font-size="16" font-weight="bold" text-anchor="middle">18</text>

        <rect x="335" y="0" width="140" height="65" rx="6" fill="#FFFFFF" stroke="#666666"/>
        <text x="405" y="25" font-size="10" text-anchor="middle">Khách hàng</text>
        <text x="405" y="48" font-size="16" font-weight="bold" text-anchor="middle">356</text>

        <rect x="495" y="0" width="140" height="65" rx="6" fill="#FFFFFF" stroke="#666666"/>
        <text x="565" y="25" font-size="10" text-anchor="middle">Doanh thu tháng</text>
        <text x="565" y="48" font-size="15" font-weight="bold" fill="#15803D" text-anchor="middle">98.5 Tr</text>

        <!-- Don hang gan day box -->
        <g transform="translate(15, 85)">
          <rect x="0" y="0" width="400" height="280" rx="6" fill="#FFFFFF" stroke="#666666"/>
          <text x="15" y="25" font-size="11" font-weight="bold">Đơn đặt sân gần đây</text>
          
          <rect x="15" y="40" width="370" height="35" rx="4" fill="#F8FAFC" stroke="#CCCCCC"/>
          <text x="30" y="62" font-size="10">#LP-9821 - Sân 7A - Nguyễn Quang Sơn (Đã cọc)</text>

          <rect x="15" y="85" width="370" height="35" rx="4" fill="#F8FAFC" stroke="#CCCCCC"/>
          <text x="30" y="107" font-size="10">#LP-9820 - Sân 7B - Lê Đức Anh (Chờ đá)</text>

          <rect x="15" y="130" width="370" height="35" rx="4" fill="#F8FAFC" stroke="#CCCCCC"/>
          <text x="30" y="152" font-size="10">#LP-9819 - Sân 5A - Trần Văn Bảo (Hoàn thành)</text>

          <rect x="15" y="175" width="370" height="35" rx="4" fill="#F8FAFC" stroke="#CCCCCC"/>
          <text x="30" y="197" font-size="10">#LP-9818 - Sân 7C - Hoàng Gia Huy (Đã hủy)</text>
        </g>

        <!-- Hoat dong he thong box -->
        <g transform="translate(430, 85)">
          <rect x="0" y="0" width="205" height="280" rx="6" fill="#FFFFFF" stroke="#666666"/>
          <text x="15" y="25" font-size="11" font-weight="bold">Hoạt động sân</text>
          <text x="15" y="60" font-size="10">• Sân 7A: Đang thi đấu</text>
          <text x="15" y="90" font-size="10">• Đơn mới: #LP-9821 VNPay</text>
          <text x="15" y="120" font-size="10">• POS: Thu phụ phí 40k</text>
          <text x="15" y="150" font-size="10">• Khách mới: Đăng ký thành công</text>
        </g>
      </g>
    </svg>"""
    render_svg_to_png(svg_admin, "Hinh_2_33_Wireframe_Admin_Dashboard.png", 880, 500)

    # 9. Wireframe Quan ly san ca
    c_mng_pitch = """
      <text x="0" y="15" font-size="14" font-weight="bold">QUẢN LÝ DANH SÁCH SÂN VÀ BẢNG GIÁ CA SÂN</text>
      
      <rect x="0" y="30" width="820" height="35" rx="4" fill="#F8FAFC" stroke="#CCCCCC"/>
      <text x="15" y="52" font-size="11">Cơ sở: [ Cụm sân Mỹ Đình Star v ]   Loại sân: [ Tất cả v ]</text>
      <rect x="700" y="35" width="105" height="25" rx="3" fill="#1565C0"/>
      <text x="752" y="51" font-size="10" font-weight="bold" text-anchor="middle" fill="#FFFFFF">+ THÊM SÂN MỚI</text>

      <g transform="translate(0, 80)">
        <rect x="0" y="0" width="820" height="28" fill="#E2E8F0" stroke="#CBD5E1"/>
        <text x="40" y="19" font-size="10" font-weight="bold" text-anchor="middle">STT</text>
        <text x="120" y="19" font-size="10" font-weight="bold" text-anchor="middle">Tên sân bóng</text>
        <text x="220" y="19" font-size="10" font-weight="bold" text-anchor="middle">Loại sân</text>
        <text x="340" y="19" font-size="10" font-weight="bold" text-anchor="middle">Mặt sân / Đèn</text>
        <text x="470" y="19" font-size="10" font-weight="bold" text-anchor="middle">Bảng giá ca sân</text>
        <text x="600" y="19" font-size="10" font-weight="bold" text-anchor="middle">Trạng thái</text>
        <text x="730" y="19" font-size="10" font-weight="bold" text-anchor="middle">Thao tác</text>

        <!-- Row 1 -->
        <rect x="0" y="28" width="820" height="45" fill="#FFFFFF" stroke="#CBD5E1"/>
        <text x="40" y="55" font-size="10" text-anchor="middle">1</text>
        <text x="120" y="55" font-size="10" font-weight="bold" text-anchor="middle">Sân 7A</text>
        <text x="220" y="55" font-size="10" text-anchor="middle">Sân 7 người</text>
        <text x="340" y="55" font-size="10" text-anchor="middle">Cỏ nhân tạo 5cm (Tốt)</text>
        <text x="470" y="55" font-size="10" text-anchor="middle">300k - 450k/ca</text>
        <rect x="560" y="42" width="80" height="20" rx="3" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="600" y="55" font-size="9" text-anchor="middle" fill="#15803D">Hoạt động</text>
        <text x="730" y="55" font-size="10" fill="#1565C0" text-anchor="middle">[Sửa] [Cấu hình ca]</text>

        <!-- Row 2 -->
        <rect x="0" y="73" width="820" height="45" fill="#FFFFFF" stroke="#CBD5E1"/>
        <text x="40" y="100" font-size="10" text-anchor="middle">2</text>
        <text x="120" y="100" font-size="10" font-weight="bold" text-anchor="middle">Sân 7B</text>
        <text x="220" y="100" font-size="10" text-anchor="middle">Sân 7 người</text>
        <text x="340" y="100" font-size="10" text-anchor="middle">Cỏ nhân tạo 5cm</text>
        <text x="470" y="100" font-size="10" text-anchor="middle">300k - 450k/ca</text>
        <rect x="560" y="87" width="80" height="20" rx="3" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="600" y="100" font-size="9" text-anchor="middle" fill="#15803D">Hoạt động</text>
        <text x="730" y="100" font-size="10" fill="#1565C0" text-anchor="middle">[Sửa] [Cấu hình ca]</text>
      </g>
    """
    render_svg_to_png(wireframe_shell("Quản lý sân bóng", c_mng_pitch, 880, 480), "Hinh_2_34_Wireframe_Quan_ly_san_ca.png", 880, 480)

    # 10. Wireframe Thong ke doanh thu
    c_stat = """
      <text x="0" y="15" font-size="14" font-weight="bold">THỐNG KÊ DOANH THU VÀ BÁO CÁO TÀI CHÍNH</text>
      <rect x="0" y="30" width="820" height="35" rx="4" fill="#F8FAFC" stroke="#CCCCCC"/>
      <text x="15" y="52" font-size="11">Từ ngày: [ 01/11/2026 ]   Đến ngày: [ 14/11/2026 ]   Hình thức: [ Tất cả v ]</text>
      <rect x="670" y="35" width="135" height="25" rx="3" fill="#16A34A"/>
      <text x="737" y="51" font-size="10" font-weight="bold" text-anchor="middle" fill="#FFFFFF">XUẤT BÁO CÁO EXCEL</text>

      <!-- Chart area -->
      <g transform="translate(0, 80)">
        <rect x="0" y="0" width="820" height="240" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/>
        <text x="15" y="25" font-size="11" font-weight="bold">Biểu đồ biến động doanh thu 14 ngày qua (Đơn vị: Triệu VNĐ):</text>
        
        <!-- Bars -->
        <line x1="50" y1="200" x2="780" y2="200" stroke="#888888"/>
        <!-- 7 sample bars -->
        <rect x="80" y="90" width="45" height="110" fill="#3B82F6"/>
        <text x="102" y="80" font-size="10" text-anchor="middle">5.2M</text>
        <text x="102" y="215" font-size="9" text-anchor="middle">08/11</text>

        <rect x="180" y="70" width="45" height="130" fill="#3B82F6"/>
        <text x="202" y="60" font-size="10" text-anchor="middle">6.8M</text>
        <text x="202" y="215" font-size="9" text-anchor="middle">09/11</text>

        <rect x="280" y="50" width="45" height="150" fill="#3B82F6"/>
        <text x="302" y="40" font-size="10" text-anchor="middle">8.5M</text>
        <text x="302" y="215" font-size="9" text-anchor="middle">10/11</text>

        <rect x="380" y="110" width="45" height="90" fill="#3B82F6"/>
        <text x="402" y="100" font-size="10" text-anchor="middle">4.1M</text>
        <text x="402" y="215" font-size="9" text-anchor="middle">11/11</text>

        <rect x="480" y="85" width="45" height="115" fill="#3B82F6"/>
        <text x="502" y="75" font-size="10" text-anchor="middle">5.7M</text>
        <text x="502" y="215" font-size="9" text-anchor="middle">12/11</text>

        <rect x="580" y="40" width="45" height="160" fill="#1D4ED8"/>
        <text x="602" y="30" font-size="10" font-weight="bold" fill="#1D4ED8" text-anchor="middle">9.2M</text>
        <text x="602" y="215" font-size="9" text-anchor="middle">13/11</text>

        <rect x="680" y="30" width="45" height="170" fill="#1D4ED8"/>
        <text x="702" y="20" font-size="10" font-weight="bold" fill="#1D4ED8" text-anchor="middle">10.5M</text>
        <text x="702" y="215" font-size="9" text-anchor="middle">Hôm nay</text>
      </g>
    """
    render_svg_to_png(wireframe_shell("Thống kê doanh thu", c_stat, 880, 480), "Hinh_2_35_Wireframe_Thong_ke_bao_cao.png", 880, 480)

    # 11. Biểu đồ điều hướng màn hình (Screen navigation - Style identical to sample image 59)
    svg_nav = """<svg xmlns="http://www.w3.org/2000/svg" width="920" height="580" viewBox="0 0 920 580" style="background:#ffffff; font-family:Arial, sans-serif;">
      <defs>
        <marker id="nav-arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#1E293B"/>
        </marker>
      </defs>
      <!-- Title -->
      <text x="460" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#0F172A">BIỂU ĐỒ ĐIỀU HƯỚNG MÀN HÌNH HỆ THỐNG LOCKPITCH</text>

      <!-- Center Node: Trang chủ -->
      <g transform="translate(370, 240)">
        <rect x="0" y="0" width="160" height="50" rx="8" fill="#1E40AF" stroke="#1D4ED8"/>
        <text x="80" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#FFFFFF">TRANG CHỦ</text>
      </g>

      <!-- Node 1: Danh sách sân & Tìm kiếm (Top Left) -->
      <g transform="translate(100, 100)">
        <rect x="0" y="0" width="170" height="50" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
        <text x="85" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E40AF">TÌM KIẾM SÂN BÓNG</text>
      </g>

      <!-- Node 2: Chi tiết sân & Ca (Top) -->
      <g transform="translate(365, 80)">
        <rect x="0" y="0" width="170" height="50" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
        <text x="85" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E40AF">CHI TIẾT SÂN &amp; CA</text>
      </g>

      <!-- Node 3: Thanh toán VNPay (Top Right) -->
      <g transform="translate(650, 100)">
        <rect x="0" y="0" width="170" height="50" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
        <text x="85" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E40AF">THANH TOÁN ĐẶT CỌC</text>
      </g>

      <!-- Node 4: Đăng nhập / Đăng ký (Left) -->
      <g transform="translate(80, 240)">
        <rect x="0" y="0" width="170" height="50" rx="8" fill="#F8FAFC" stroke="#64748B" stroke-width="2"/>
        <text x="85" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#334155">ĐĂNG NHẬP / ĐĂNG KÝ</text>
      </g>

      <!-- Node 5: Lịch sử đặt sân (Right) -->
      <g transform="translate(650, 240)">
        <rect x="0" y="0" width="170" height="50" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
        <text x="85" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E40AF">LỊCH SỬ ĐẶT SÂN</text>
      </g>

      <!-- Node 6: Bàn làm việc POS (Bottom Left) -->
      <g transform="translate(100, 390)">
        <rect x="0" y="0" width="170" height="50" rx="8" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
        <text x="85" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#065F46">BÀN LÀM VIỆC POS</text>
      </g>

      <!-- Node 7: Dashboard Admin (Bottom) -->
      <g transform="translate(365, 410)">
        <rect x="0" y="0" width="170" height="50" rx="8" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
        <text x="85" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#991B1B">DASHBOARD ADMIN</text>
      </g>

      <!-- Node 8: Thống kê & Báo cáo (Bottom Right) -->
      <g transform="translate(650, 390)">
        <rect x="0" y="0" width="170" height="50" rx="8" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
        <text x="85" y="30" font-size="12" font-weight="bold" text-anchor="middle" fill="#991B1B">THỐNG KÊ DOANH THU</text>
      </g>

      <!-- Arrows -->
      <!-- Trang chu <-> Tim kiem -->
      <line x1="370" y1="245" x2="250" y2="150" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- Tim kiem -> Chi tiet -->
      <line x1="270" y1="125" x2="365" y2="105" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- Chi tiet -> Thanh toan -->
      <line x1="535" y1="105" x2="650" y2="125" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- Thanh toan -> Lich su -->
      <line x1="735" y1="150" x2="735" y2="240" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- Trang chu <-> Dang nhap -->
      <line x1="370" y1="265" x2="250" y2="265" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- Trang chu <-> Lich su -->
      <line x1="530" y1="265" x2="650" y2="265" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- Dang nhap (Staff) -> POS -->
      <line x1="180" y1="290" x2="180" y2="390" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- Dang nhap (Admin) -> Dashboard -->
      <line x1="250" y1="285" x2="365" y2="420" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- Dashboard <-> Thong ke -->
      <line x1="535" y1="435" x2="650" y2="415" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
      <!-- POS <-> Dashboard -->
      <line x1="270" y1="415" x2="365" y2="435" stroke="#1E293B" stroke-width="1.5" marker-end="url(#nav-arrow)"/>
    </svg>"""
    render_svg_to_png(svg_nav, "Hinh_2_36_Dieu_huong_man_hinh.png", 920, 580)

    # 12. Biểu đồ trình tự luồng màn hình Đặt sân online (Style identical to sample image 60)
    svg_flow_booking = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Title -->
      <text x="450" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#0F172A">BIỂU ĐỒ TRÌNH TỰ MÔ HÌNH HÓA LUỒNG ĐẶT SÂN TRỰC TUYẾN</text>

      <!-- Swimlanes: NGƯỜI DÙNG vs HỆ THỐNG -->
      <line x1="450" y1="50" x2="450" y2="480" stroke="#CBD5E1" stroke-width="2"/>
      
      <rect x="150" y="55" width="160" height="35" rx="6" fill="#E0F2FE" stroke="#0284C7"/>
      <text x="230" y="78" font-size="13" font-weight="bold" text-anchor="middle" fill="#0369A1">NGƯỜI DÙNG</text>
      
      <rect x="590" y="55" width="160" height="35" rx="6" fill="#F1F5F9" stroke="#475569"/>
      <text x="670" y="78" font-size="13" font-weight="bold" text-anchor="middle" fill="#334155">HỆ THỐNG</text>

      <!-- Step 1 -->
      <rect x="130" y="110" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
      <text x="230" y="135" font-size="11" text-anchor="middle">Tìm kiếm và chọn cụm sân</text>
      <line x1="330" y1="130" x2="570" y2="130" stroke="#000000" stroke-width="1.5"/>
      <polygon points="570,130 562,126 562,134" fill="#000000"/>

      <rect x="570" y="110" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
      <text x="670" y="128" font-size="10" text-anchor="middle">Lấy thông tin sân, bảng giá</text>
      <text x="670" y="142" font-size="10" text-anchor="middle">&amp; danh sách ca trống</text>

      <!-- Step 2 -->
      <line x1="670" y1="150" x2="670" y2="180" stroke="#000000" stroke-width="1.2"/>
      <line x1="670" y1="180" x2="330" y2="180" stroke="#000000" stroke-width="1.5" stroke-dasharray="4,3"/>
      <polygon points="330,180 338,176 338,184" fill="#000000"/>

      <rect x="130" y="170" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
      <text x="230" y="195" font-size="11" text-anchor="middle">Chọn ca sân &amp; nước uống</text>

      <line x1="330" y1="190" x2="570" y2="190" stroke="#000000" stroke-width="1.5"/>
      <polygon points="570,190 562,186 562,194" fill="#000000"/>

      <rect x="570" y="170" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
      <text x="670" y="188" font-size="10" text-anchor="middle">Tính tạm tính, khóa slot</text>
      <text x="670" y="202" font-size="10" text-anchor="middle">&amp; chuyển trang thanh toán</text>

      <!-- Step 3 -->
      <line x1="670" y1="210" x2="670" y2="240" stroke="#000000" stroke-width="1.2"/>
      <line x1="670" y1="240" x2="330" y2="240" stroke="#000000" stroke-width="1.5" stroke-dasharray="4,3"/>
      <polygon points="330,240 338,236 338,244" fill="#000000"/>

      <rect x="130" y="230" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
      <text x="230" y="248" font-size="11" text-anchor="middle">Nhập thông tin nhận vé</text>
      <text x="230" y="262" font-size="11" text-anchor="middle">&amp; chọn thanh toán VNPay</text>

      <line x1="330" y1="250" x2="570" y2="250" stroke="#000000" stroke-width="1.5"/>
      <polygon points="570,250 562,246 562,254" fill="#000000"/>

      <rect x="570" y="230" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
      <text x="670" y="248" font-size="10" text-anchor="middle">Sinh URL VNPay kèm chữ ký</text>
      <text x="670" y="262" font-size="10" text-anchor="middle">và chuyển hướng ngân hàng</text>

      <!-- Step 4 -->
      <line x1="670" y1="270" x2="670" y2="300" stroke="#000000" stroke-width="1.2"/>
      <line x1="670" y1="300" x2="330" y2="300" stroke="#000000" stroke-width="1.5" stroke-dasharray="4,3"/>
      <polygon points="330,300 338,296 338,304" fill="#000000"/>

      <rect x="130" y="290" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
      <text x="230" y="315" font-size="11" text-anchor="middle">Quét VietQR &amp; xác nhận trừ tiền</text>

      <line x1="330" y1="310" x2="570" y2="310" stroke="#000000" stroke-width="1.5"/>
      <polygon points="570,310 562,306 562,314" fill="#000000"/>

      <rect x="570" y="290" width="200" height="40" rx="6" fill="#DCFCE7" stroke="#16A34A"/>
      <text x="670" y="308" font-size="10" font-weight="bold" text-anchor="middle" fill="#15803D">Cập nhật đơn: ĐÃ ĐẶT</text>
      <text x="670" y="322" font-size="10" text-anchor="middle" fill="#15803D">Gửi email vé điện tử QR</text>

      <!-- Return Final -->
      <line x1="670" y1="330" x2="670" y2="360" stroke="#000000" stroke-width="1.2"/>
      <line x1="670" y1="360" x2="330" y2="360" stroke="#000000" stroke-width="1.5" stroke-dasharray="4,3"/>
      <polygon points="330,360 338,356 338,364" fill="#000000"/>

      <rect x="130" y="350" width="200" height="40" rx="6" fill="#DCFCE7" stroke="#16A34A"/>
      <text x="230" y="375" font-size="11" font-weight="bold" text-anchor="middle" fill="#15803D">Xem mã vé QR thành công</text>
    </svg>"""
    render_svg_to_png(svg_flow_booking, "Hinh_2_37_Luong_dat_san_online.png", 900, 520)

    # 13. Physical ERD (Style identical to sample image 69)
    svg_erd = """<svg xmlns="http://www.w3.org/2000/svg" width="950" height="650" viewBox="0 0 950 650" style="background:#ffffff; font-family:Arial, sans-serif;">
      <!-- Title -->
      <text x="475" y="30" font-size="16" font-weight="bold" text-anchor="middle" fill="#0F172A">MÔ HÌNH THIẾT KẾ DỮ LIỆU VẬT LÝ (PHYSICAL ERD) - CSDL LOCKPITCH</text>

      <!-- Table Helper Component in SVG -->
      <!-- Table 1: VENUE (Top Left) -->
      <g transform="translate(40, 60)">
        <rect x="0" y="0" width="160" height="150" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="160" height="26" fill="#E2E8F0"/>
        <text x="80" y="18" font-size="11" font-weight="bold" text-anchor="middle">VENUE</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">    name: VARCHAR</text>
        <text x="10" y="74" font-size="9">    address: VARCHAR</text>
        <text x="10" y="90" font-size="9">    province: VARCHAR</text>
        <text x="10" y="106" font-size="9">    phone: VARCHAR</text>
        <text x="10" y="122" font-size="9">    latitude: DOUBLE</text>
        <text x="10" y="138" font-size="9">    longitude: DOUBLE</text>
      </g>

      <!-- Table 2: SAN_BONG -->
      <g transform="translate(250, 60)">
        <rect x="0" y="0" width="160" height="150" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="160" height="26" fill="#E2E8F0"/>
        <text x="80" y="18" font-size="11" font-weight="bold" text-anchor="middle">SAN_BONG</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">FK  venue_id: BIGINT</text>
        <text x="10" y="74" font-size="9">FK  loai_san_id: BIGINT</text>
        <text x="10" y="90" font-size="9">    ten_san_bong: VARCHAR</text>
        <text x="10" y="106" font-size="9">    trang_thai: INT</text>
        <text x="10" y="122" font-size="9">    created_at: DATETIME</text>
      </g>

      <!-- Table 3: CA -->
      <g transform="translate(460, 60)">
        <rect x="0" y="0" width="150" height="120" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="150" height="26" fill="#E2E8F0"/>
        <text x="75" y="18" font-size="11" font-weight="bold" text-anchor="middle">CA</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">    ten_ca: VARCHAR</text>
        <text x="10" y="74" font-size="9">    thoi_gian_bat_dau: TIME</text>
        <text x="10" y="90" font-size="9">    thoi_gian_ket_thuc: TIME</text>
        <text x="10" y="106" font-size="9">    trang_thai: INT</text>
      </g>

      <!-- Table 4: SAN_CA -->
      <g transform="translate(660, 60)">
        <rect x="0" y="0" width="160" height="140" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="160" height="26" fill="#E2E8F0"/>
        <text x="80" y="18" font-size="11" font-weight="bold" text-anchor="middle">SAN_CA</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">FK  san_bong_id: BIGINT</text>
        <text x="10" y="74" font-size="9">FK  ca_id: BIGINT</text>
        <text x="10" y="90" font-size="9">    ngay_trong_tuan: INT</text>
        <text x="10" y="106" font-size="9">    gia: DECIMAL</text>
        <text x="10" y="122" font-size="9">    trang_thai: INT</text>
      </g>

      <!-- Table 5: KHACH_HANG -->
      <g transform="translate(40, 270)">
        <rect x="0" y="0" width="160" height="140" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="160" height="26" fill="#E2E8F0"/>
        <text x="80" y="18" font-size="11" font-weight="bold" text-anchor="middle">KHACH_HANG</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">    ma_khach_hang: VARCHAR</text>
        <text x="10" y="74" font-size="9">    ho_va_ten: VARCHAR</text>
        <text x="10" y="90" font-size="9">    email: VARCHAR</text>
        <text x="10" y="106" font-size="9">    so_dien_thoai: VARCHAR</text>
        <text x="10" y="122" font-size="9">    mat_khau: VARCHAR</text>
      </g>

      <!-- Table 6: HOA_DON -->
      <g transform="translate(250, 270)">
        <rect x="0" y="0" width="160" height="150" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="160" height="26" fill="#E2E8F0"/>
        <text x="80" y="18" font-size="11" font-weight="bold" text-anchor="middle">HOA_DON</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">FK  khach_hang_id: BIGINT</text>
        <text x="10" y="74" font-size="9">FK  nhan_vien_id: BIGINT</text>
        <text x="10" y="90" font-size="9">    ma_hoa_don: VARCHAR</text>
        <text x="10" y="106" font-size="9">    tong_tien: DECIMAL</text>
        <text x="10" y="122" font-size="9">    loai_hoa_don: INT</text>
        <text x="10" y="138" font-size="9">    trang_thai: INT</text>
      </g>

      <!-- Table 7: HOA_DON_CHI_TIET -->
      <g transform="translate(460, 270)">
        <rect x="0" y="0" width="170" height="160" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="170" height="26" fill="#E2E8F0"/>
        <text x="85" y="18" font-size="11" font-weight="bold" text-anchor="middle">HOA_DON_CHI_TIET</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">FK  hoa_don_id: BIGINT</text>
        <text x="10" y="74" font-size="9">FK  san_ca_id: BIGINT</text>
        <text x="10" y="90" font-size="9">FK  phieu_giam_gia_id: BIGINT</text>
        <text x="10" y="106" font-size="9">    ngay_dat: DATE</text>
        <text x="10" y="122" font-size="9">    tien_san: DECIMAL</text>
        <text x="10" y="138" font-size="9">    tien_coc: DECIMAL</text>
        <text x="10" y="154" font-size="9">    trang_thai: INT</text>
      </g>

      <!-- Table 8: DICH_VU_SAN_BONG -->
      <g transform="translate(680, 270)">
        <rect x="0" y="0" width="160" height="140" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="160" height="26" fill="#E2E8F0"/>
        <text x="80" y="18" font-size="11" font-weight="bold" text-anchor="middle">DICH_VU_SAN_BONG</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">FK  hoa_don_chi_tiet_id: BIGINT</text>
        <text x="10" y="74" font-size="9">FK  do_thue_id: BIGINT</text>
        <text x="10" y="90" font-size="9">FK  nuoc_uong_id: BIGINT</text>
        <text x="10" y="106" font-size="9">    so_luong: INT</text>
        <text x="10" y="122" font-size="9">    tong_tien: DECIMAL</text>
      </g>

      <!-- Table 9: PHIEU_GIAM_GIA (Bottom) -->
      <g transform="translate(460, 480)">
        <rect x="0" y="0" width="170" height="130" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="170" height="26" fill="#E2E8F0"/>
        <text x="85" y="18" font-size="11" font-weight="bold" text-anchor="middle">PHIEU_GIAM_GIA</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">    ma_phieu: VARCHAR</text>
        <text x="10" y="74" font-size="9">    muc_giam: DECIMAL</text>
        <text x="10" y="90" font-size="9">    hinh_thuc_giam: INT</text>
        <text x="10" y="106" font-size="9">    so_luong: INT</text>
        <text x="10" y="122" font-size="9">    trang_thai: INT</text>
      </g>

      <!-- Table 10: CT_HINH_THUC_THANH_TOAN (Bottom Left) -->
      <g transform="translate(250, 480)">
        <rect x="0" y="0" width="170" height="130" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>
        <rect x="0" y="0" width="170" height="26" fill="#E2E8F0"/>
        <text x="85" y="18" font-size="11" font-weight="bold" text-anchor="middle">CT_HT_THANH_TOAN</text>
        <text x="10" y="42" font-size="9" font-weight="bold">PK  id: BIGINT</text>
        <text x="10" y="58" font-size="9">FK  hoa_don_chi_tiet_id: BIGINT</text>
        <text x="10" y="74" font-size="9">    hinh_thuc: VARCHAR</text>
        <text x="10" y="90" font-size="9">    so_tien: DECIMAL</text>
        <text x="10" y="106" font-size="9">    ma_giao_dich: VARCHAR</text>
        <text x="10" y="122" font-size="9">    trang_thai: INT</text>
      </g>

      <!-- Relationships Connectors -->
      <!-- Venue -> SanBong -->
      <line x1="200" y1="120" x2="250" y2="120" stroke="#000000" stroke-width="1.5"/>
      <text x="210" y="112" font-size="9">1</text>
      <text x="238" y="112" font-size="9">n</text>

      <!-- SanBong -> SanCa -->
      <path d="M 410 120 L 535 120 L 535 40 L 740 40 L 740 60" fill="none" stroke="#000000" stroke-width="1.5"/>
      <text x="415" y="112" font-size="9">1</text>
      <text x="745" y="55" font-size="9">n</text>

      <!-- Ca -> SanCa -->
      <line x1="610" y1="110" x2="660" y2="110" stroke="#000000" stroke-width="1.5"/>
      <text x="618" y="102" font-size="9">1</text>
      <text x="645" y="102" font-size="9">n</text>

      <!-- KhachHang -> HoaDon -->
      <line x1="200" y1="330" x2="250" y2="330" stroke="#000000" stroke-width="1.5"/>
      <text x="210" y="322" font-size="9">1</text>
      <text x="238" y="322" font-size="9">n</text>

      <!-- HoaDon -> HoaDonChiTiet -->
      <line x1="410" y1="330" x2="460" y2="330" stroke="#000000" stroke-width="1.5"/>
      <text x="418" y="322" font-size="9">1</text>
      <text x="448" y="322" font-size="9">n</text>

      <!-- SanCa -> HoaDonChiTiet -->
      <path d="M 740 200 L 740 240 L 545 240 L 545 270" fill="none" stroke="#000000" stroke-width="1.5"/>
      <text x="745" y="215" font-size="9">1</text>
      <text x="550" y="260" font-size="9">n</text>

      <!-- HoaDonChiTiet -> DichVuSanBong -->
      <line x1="630" y1="330" x2="680" y2="330" stroke="#000000" stroke-width="1.5"/>
      <text x="638" y="322" font-size="9">1</text>
      <text x="668" y="322" font-size="9">n</text>

      <!-- PhieuGiamGia -> HoaDonChiTiet -->
      <line x1="545" y1="480" x2="545" y2="430" stroke="#000000" stroke-width="1.5"/>
      <text x="550" y="470" font-size="9">1</text>
      <text x="550" y="445" font-size="9">n</text>

      <!-- HoaDonChiTiet -> CTHTTT -->
      <path d="M 490 430 L 490 460 L 335 460 L 335 480" fill="none" stroke="#000000" stroke-width="1.5"/>
      <text x="495" y="445" font-size="9">1</text>
      <text x="340" y="475" font-size="9">n</text>
    </svg>"""
    render_svg_to_png(svg_erd, "Hinh_2_43_Physical_ERD.png", 950, 650)

if __name__ == "__main__":
    generate_wireframes_and_flows()
