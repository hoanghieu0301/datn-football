import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_helpers import render_svg_to_png

def gen_screen_flows():
    print("Generating additional screen sequence flow diagrams...")

    def make_swimlane_flow(title, steps, filename, height=480):
        svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}" style="background:#ffffff; font-family:Arial, sans-serif;">
          <text x="450" y="30" font-size="15" font-weight="bold" text-anchor="middle" fill="#0F172A">{title}</text>
          <line x1="450" y1="50" x2="450" y2="{height - 30}" stroke="#CBD5E1" stroke-width="2"/>
          <rect x="150" y="55" width="160" height="35" rx="6" fill="#E0F2FE" stroke="#0284C7"/>
          <text x="230" y="78" font-size="13" font-weight="bold" text-anchor="middle" fill="#0369A1">NGƯỜI DÙNG</text>
          <rect x="590" y="55" width="160" height="35" rx="6" fill="#F1F5F9" stroke="#475569"/>
          <text x="670" y="78" font-size="13" font-weight="bold" text-anchor="middle" fill="#334155">HỆ THỐNG</text>"""]
        
        curr_y = 110
        for s in steps:
            user_text, sys_text = s
            # User box
            svg.append(f"""
              <rect x="130" y="{curr_y}" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
              <text x="230" y="{curr_y + 24}" font-size="11" text-anchor="middle">{user_text}</text>
              <line x1="330" y1="{curr_y + 20}" x2="570" y2="{curr_y + 20}" stroke="#000000" stroke-width="1.5"/>
              <polygon points="570,{curr_y + 20} 562,{curr_y + 16} 562,{curr_y + 24}" fill="#000000"/>
            """)
            # Sys box
            svg.append(f"""
              <rect x="570" y="{curr_y}" width="200" height="40" rx="6" fill="#FFFFFF" stroke="#000000"/>
              <text x="670" y="{curr_y + 24}" font-size="10" text-anchor="middle">{sys_text}</text>
            """)
            curr_y += 65
            if curr_y < height - 60:
                svg.append(f"""
                  <line x1="670" y1="{curr_y - 25}" x2="670" y2="{curr_y - 10}" stroke="#000000" stroke-width="1.2"/>
                  <line x1="670" y1="{curr_y - 10}" x2="330" y2="{curr_y - 10}" stroke="#000000" stroke-width="1.5" stroke-dasharray="4,3"/>
                  <polygon points="330,{curr_y - 10} 338,{curr_y - 14} 338,{curr_y - 6}" fill="#000000"/>
                """)
        svg.append("</svg>")
        render_svg_to_png("\n".join(svg), filename, 900, height)

    # 1. Luồng thanh toán VNPay
    steps_vnpay = [
        ("Bấm 'Thanh toán VNPay'", "Tạo đơn chờ & ký HMAC SHA512"),
        ("Chuyển sang trang VNPay", "Hiển thị cổng thanh toán VietQR"),
        ("Quét mã QR bằng App Ngân hàng", "VNPay xử lý trừ tiền & gửi IPN"),
        ("Nhận kết quả giao dịch", "Khóa ca sân, gửi Email vé QR")
    ]
    make_swimlane_flow("BIỂU ĐỒ TRÌNH TỰ LUỒNG THANH TOÁN VNPAY", steps_vnpay, "Hinh_2_38_Luong_thanh_toan_vnpay.png", 420)

    # 2. Luồng đặt sân POS
    steps_pos = [
        ("Mở bàn làm việc POS thu ngân", "Tải sơ đồ trạng thái ca sân hôm nay"),
        ("Chọn ca sân và thêm dịch vụ", "Tính toán phụ phí, hiển thị tổng tiền"),
        ("Thu tiền mặt / QR tại quầy", "Lưu hóa đơn, đổi trạng thái ĐÃ NHẬN"),
        ("In phiếu hóa đơn giao khách", "Lưu nhật ký ca trực và doanh thu")
    ]
    make_swimlane_flow("BIỂU ĐỒ TRÌNH TỰ LUỒNG ĐẶT SÂN TẠI QUẦY POS", steps_pos, "Hinh_2_39_Luong_dat_san_pos.png", 420)

    # 3. Luồng tìm kiếm sân
    steps_search = [
        ("Nhập từ khóa hoặc chọn quận", "Lọc danh sách cụm sân theo tiêu chí"),
        ("Chọn loại sân & khoảng cách", "Tính khoảng cách địa lý (Haversine)"),
        ("Xem chi tiết sân ưng ý", "Hiển thị trang thông tin cụm sân")
    ]
    make_swimlane_flow("BIỂU ĐỒ TRÌNH TỰ LUỒNG TÌM KIẾM SÂN BÓNG", steps_search, "Hinh_2_40_Luong_tim_kiem_san.png", 360)

    # 4. Luồng quản lý sân ca
    steps_mng_pitch = [
        ("Truy cập trang Quản lý sân", "Lấy toàn bộ danh sách sân và loại sân"),
        ("Chọn sân cần cấu hình bảng giá", "Hiển thị ma trận ca theo thứ trong tuần"),
        ("Nhập giá mới & bấm Lưu", "Cập nhật CSDL & thông báo thành công")
    ]
    make_swimlane_flow("BIỂU ĐỒ TRÌNH TỰ LUỒNG QUẢN LÝ SÂN CA", steps_mng_pitch, "Hinh_2_41_Luong_quan_ly_san_ca.png", 360)

    # 5. Luồng thống kê doanh thu
    steps_stat = [
        ("Chọn khoảng thời gian thống kê", "Truy vấn CSDL & tính tổng doanh thu"),
        ("Xem biểu đồ doanh thu trực quan", "Vẽ biểu đồ cột và bảng chi tiết"),
        ("Bấm 'Xuất báo cáo Excel'", "Tạo file Excel qua Apache POI và tải về")
    ]
    make_swimlane_flow("BIỂU ĐỒ TRÌNH TỰ LUỒNG THỐNG KÊ DOANH THU", steps_stat, "Hinh_2_42_Luong_thong_ke_doanh_thu.png", 360)

if __name__ == "__main__":
    gen_screen_flows()
