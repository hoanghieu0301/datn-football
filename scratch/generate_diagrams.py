import os
from playwright.sync_api import sync_playwright

output_dir = "scratch/generated_diagrams"
os.makedirs(output_dir, exist_ok=True)

# Helper function to render SVG to PNG using Playwright msedge/chrome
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

# 1. Survey Questionnaire Form (Phiếu điều tra)
def gen_survey_form():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1000" viewBox="0 0 900 1000" style="background:#ffffff; font-family:'Times New Roman', serif;">
      <!-- Border -->
      <rect x="15" y="15" width="870" height="970" fill="#ffffff" stroke="#000000" stroke-width="1.5"/>
      <rect x="20" y="20" width="860" height="960" fill="#ffffff" stroke="#000000" stroke-width="0.8"/>
      
      <!-- Header -->
      <text x="450" y="55" font-size="16" font-weight="bold" text-anchor="middle">TRƯỜNG ĐẠI HỌC CÔNG NGHIỆP HÀ NỘI</text>
      <text x="450" y="78" font-size="15" font-weight="bold" text-anchor="middle">KHOA CÔNG NGHỆ THÔNG TIN</text>
      <line x1="350" y1="88" x2="550" y2="88" stroke="#000000" stroke-width="1"/>
      
      <text x="450" y="125" font-size="18" font-weight="bold" text-anchor="middle">PHIẾU KHẢO SÁT NHU CẦU ĐẶT LỊCH SÂN THỂ THAO</text>
      <text x="450" y="148" font-size="13" font-style="italic" text-anchor="middle">(Phục vụ nghiên cứu xây dựng hệ thống website LockPitch)</text>
      
      <!-- Section 1 -->
      <text x="50" y="185" font-size="14" font-weight="bold">I. THÔNG TIN NGƯỜI ĐƯỢC KHẢO SÁT</text>
      <text x="60" y="215" font-size="13">Họ và tên: ........................................................................ Tuổi: ................ Nghề nghiệp: .......................................</text>
      <text x="60" y="240" font-size="13">Số điện thoại / Email liên hệ: ..........................................................................................................................</text>
      <text x="60" y="265" font-size="13">Tần suất chơi thể thao (bóng đá, cầu lông...):  [ ] 1-2 lần/tuần    [ ] 3-4 lần/tuần    [ ] Hàng ngày</text>
      
      <!-- Section 2 -->
      <text x="50" y="305" font-size="14" font-weight="bold">II. THỰC TRẠNG VÀ PHƯƠNG THỨC ĐẶT SÂN HIỆN TẠI</text>
      
      <text x="60" y="335" font-size="13" font-weight="bold">Câu 1: Anh/Chị thường đặt sân thể thao qua phương thức nào?</text>
      <text x="80" y="360" font-size="13">[  ] Gọi điện thoại trực tiếp cho chủ sân / quản lý</text>
      <text x="80" y="385" font-size="13">[  ] Nhắn tin qua Zalo / Facebook Messenger</text>
      <text x="80" y="410" font-size="13">[  ] Đến trực tiếp cụm sân để đăng ký tại quầy</text>
      <text x="80" y="435" font-size="13">[  ] Đặt qua website / ứng dụng trực tuyến khác</text>
      
      <text x="60" y="475" font-size="13" font-weight="bold">Câu 2: Những khó khăn, bất tiện lớn nhất Anh/Chị từng gặp phải khi đặt sân truyền thống?</text>
      <text x="80" y="500" font-size="13">[  ] Không biết chính xác sân còn trống ca nào, phải gọi hỏi nhiều lần</text>
      <text x="80" y="525" font-size="13">[  ] Bị trùng lịch, hủy lịch đột ngột do chủ sân quên ghi sổ</text>
      <text x="80" y="550" font-size="13">[  ] Thủ tục đặt cọc tiền mặt hoặc chuyển khoản phức tạp, mất thời gian đối soát</text>
      <text x="80" y="575" font-size="13">[  ] Không nắm được bảng giá cụ thể theo từng khung giờ và dịch vụ kèm theo</text>
      
      <!-- Section 3 -->
      <text x="50" y="615" font-size="14" font-weight="bold">III. NHU CẦU ĐỐI VỚI HỆ THỐNG TRỰC TUYẾN LOCKPITCH</text>
      
      <text x="60" y="645" font-size="13" font-weight="bold">Câu 3: Những tính năng nào sau đây là quan trọng nhất đối với Anh/Chị khi sử dụng LockPitch?</text>
      <text x="80" y="670" font-size="13">[  ] Xem trực quan sơ đồ ca sân còn trống theo thời gian thực (Real-time)</text>
      <text x="80" y="695" font-size="13">[  ] Tìm kiếm sân bóng gần vị trí hiện tại dựa trên khoảng cách (GPS / Địa chỉ)</text>
      <text x="80" y="720" font-size="13">[  ] Thanh toán tiền cọc tức thì qua cổng VNPay / VietQR</text>
      <text x="80" y="745" font-size="13">[  ] Nhận thông báo xác nhận lịch và hóa đơn điện tử tự động qua Email</text>
      <text x="80" y="770" font-size="13">[  ] Thuê trước đồ dùng thi đấu (áo lưới, bóng) và nước uống kèm theo lịch đặt</text>
      <text x="80" y="795" font-size="13">[  ] Áp dụng các mã phiếu giảm giá (Voucher) để tiết kiệm chi phí</text>
      
      <text x="60" y="835" font-size="13" font-weight="bold">Câu 4: Anh/Chị có sẵn sàng đặt cọc trước từ 30% - 50% để giữ sân chắc chắn không?</text>
      <text x="80" y="860" font-size="13">[  ] Rất sẵn sàng nếu hệ thống minh bạch và xác nhận ngay</text>
      <text x="80" y="885" font-size="13">[  ] Sẵn sàng tùy thuộc vào chính sách hoàn hủy sân</text>
      <text x="80" y="910" font-size="13">[  ] Không sẵn sàng, muốn trả sau khi đến sân</text>
      
      <!-- Footer date -->
      <text x="700" y="945" font-size="13" font-style="italic" text-anchor="middle">Hà Nội, ngày ..... tháng ..... năm 2026</text>
      <text x="700" y="965" font-size="13" font-weight="bold" text-anchor="middle">Người khảo sát</text>
    </svg>"""
    render_svg_to_png(svg, "Hinh_1_1_Phieu_dieu_tra.png", 900, 1000)

if __name__ == "__main__":
    gen_survey_form()
