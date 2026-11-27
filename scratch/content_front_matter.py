import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx_utils import add_h1, add_body_p, add_styled_table, add_toc_entry

def build_cover_page(doc):
    # Header: BO CONG THUONG / TRUONG DHCN HN
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(8)
    p1.paragraph_format.space_after = Pt(2)
    p1.paragraph_format.line_spacing = 1.15
    r1 = p1.add_run("BỘ CÔNG THƯƠNG\nTRƯỜNG ĐẠI HỌC CÔNG NGHIỆP HÀ NỘI")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(13)
    r1.bold = True

    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_line.paragraph_format.space_before = Pt(0)
    p_line.paragraph_format.space_after = Pt(45)
    r_line = p_line.add_run("---------------------------------------")
    r_line.font.name = "Times New Roman"
    r_line.font.size = Pt(13)
    r_line.bold = True

    # Title block
    p_title1 = doc.add_paragraph()
    p_title1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title1.paragraph_format.space_before = Pt(0)
    p_title1.paragraph_format.space_after = Pt(4)
    p_title1.paragraph_format.line_spacing = 1.25
    r_t1 = p_title1.add_run("ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC\nNGÀNH KỸ THUẬT PHẦN MỀM")
    r_t1.font.name = "Times New Roman"
    r_t1.font.size = Pt(15)
    r_t1.bold = True

    p_sp1 = doc.add_paragraph()
    p_sp1.paragraph_format.space_before = Pt(0)
    p_sp1.paragraph_format.space_after = Pt(35)

    # Project title
    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj.paragraph_format.space_before = Pt(0)
    p_proj.paragraph_format.space_after = Pt(60)
    p_proj.paragraph_format.line_spacing = 1.25
    r_proj = p_proj.add_run("THIẾT KẾ VÀ XÂY DỰNG WEBSITE\nĐẶT LỊCH SÂN THỂ THAO LOCKPITCH")
    r_proj.font.name = "Times New Roman"
    r_proj.font.size = Pt(16)
    r_proj.bold = True

    # Metadata table (borderless, centered)
    tbl = doc.add_table(rows=3, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    meta_data = [
        ("GVHD:", "Th.S Nguyễn Đức Lưu"),
        ("Sinh viên:", "Nguyễn Quang Sơn"),
        ("Mã số sinh viên:", "2022604279")
    ]
    for row_idx, (k, v) in enumerate(meta_data):
        row = tbl.rows[row_idx]
        cell_k, cell_v = row.cells[0], row.cells[1]
        cell_k.width = Inches(1.8)
        cell_v.width = Inches(3.0)

        pk = cell_k.paragraphs[0]
        pk.paragraph_format.space_before = Pt(3)
        pk.paragraph_format.space_after = Pt(3)
        rk = pk.add_run(k)
        rk.font.name = "Times New Roman"
        rk.font.size = Pt(14)
        rk.bold = True

        pv = cell_v.paragraphs[0]
        pv.paragraph_format.space_before = Pt(3)
        pv.paragraph_format.space_after = Pt(3)
        rv = pv.add_run(v)
        rv.font.name = "Times New Roman"
        rv.font.size = Pt(14)
        rv.bold = True

    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(0)
    p_sp2.paragraph_format.space_after = Pt(70)

    p_bottom = doc.add_paragraph()
    p_bottom.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bottom.paragraph_format.space_before = Pt(0)
    p_bottom.paragraph_format.space_after = Pt(0)
    r_bot = p_bottom.add_run("Hà Nội, Năm 2026")
    r_bot.font.name = "Times New Roman"
    r_bot.font.size = Pt(14)
    r_bot.bold = True

def build_front_matter_content(doc, page_map=None):
    if page_map is None:
        page_map = {}

    def get_pg(key, default_val):
        return str(page_map.get(key, default_val))

    # ==================== 1. BẢN NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN ====================
    add_h1(doc, "BẢN NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN")
    add_body_p(doc, "1. Họ và tên người hướng dẫn: ThS. Nguyễn Đức Lưu", indent=False)
    add_body_p(doc, "2. Họ và tên sinh viên: Nguyễn Quang Sơn         Mã sinh viên: 2022604279", indent=False)
    add_body_p(doc, "3. Tên đề tài: Thiết kế và xây dựng website đặt lịch sân thể thao LockPitch.", indent=False)
    add_body_p(doc, "4. Nhận xét về tinh thần, thái độ làm việc của sinh viên:", indent=False)
    add_body_p(doc, "Sinh viên có thái độ học tập và nghiên cứu nghiêm túc, chủ động tìm tòi tài liệu chuyên môn, tích cực trao đổi với giảng viên hướng dẫn và hoàn thành đầy đủ các mục tiêu đề tài theo đúng tiến độ được giao.", indent=True)
    add_body_p(doc, "5. Nhận xét về nội dung chuyên môn và kết quả đạt được:", indent=False)
    add_body_p(doc, "Đồ án áp dụng đúng đắn phương pháp phân tích thiết kế hướng đối tượng với hệ thống biểu đồ UML chuẩn mực. Sản phẩm website LockPitch xây dựng hoàn chỉnh các phân hệ: đặt lịch trực tuyến, thanh toán bảo mật VNPay, bàn làm việc thu ngân POS và quản trị hệ thống.", indent=True)
    add_body_p(doc, "6. Kết luận: Đồng ý cho sinh viên bảo vệ trước Hội đồng chấm tốt nghiệp.", indent=False)

    p_sig_hd = doc.add_paragraph()
    p_sig_hd.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig_hd.paragraph_format.space_before = Pt(18)
    p_sig_hd.paragraph_format.space_after = Pt(3)
    p_sig_hd.paragraph_format.line_spacing = 1.2
    r_shd1 = p_sig_hd.add_run("Hà Nội, ngày ..... tháng ..... năm 2026\nNgười hướng dẫn\n\n\n\n\n")
    r_shd1.font.name = "Times New Roman"
    r_shd1.font.size = Pt(13)
    r_shd2 = p_sig_hd.add_run("ThS. Nguyễn Đức Lưu")
    r_shd2.font.name = "Times New Roman"
    r_shd2.font.size = Pt(13)
    r_shd2.bold = True

    doc.add_page_break()

    # ==================== 2. BẢN NHẬN XÉT CỦA GIẢNG VIÊN PHẢN BIỆN (Image 4) ====================
    add_h1(doc, "BẢN NHẬN XÉT CỦA GIẢNG VIÊN PHẢN BIỆN")
    add_body_p(doc, "1. Họ và tên người phản biện: ......................................................................................", indent=False)
    add_body_p(doc, "2. Họ và tên sinh viên: Nguyễn Quang Sơn         Mã sinh viên: 2022604279", indent=False)
    add_body_p(doc, "3. Tên đề tài: Thiết kế và xây dựng website đặt lịch sân thể thao LockPitch.", indent=False)
    add_body_p(doc, "4. Nhận xét về bố cục và hình thức trình bày:", indent=False)
    add_body_p(doc, "Đồ án được trình bày mạch lạc, rõ ràng, sạch sẽ, tuân thủ nghiêm ngặt các quy định về hình thức của Nhà trường. Hệ thống biểu đồ UML, bảng biểu và mã nguồn được tổ chức khoa học.", indent=True)
    add_body_p(doc, "5. Nhận xét về nội dung chuyên môn và sản phẩm:", indent=False)
    add_body_p(doc, "Sinh viên nắm vững kiến thức chuyên ngành Kỹ thuật phần mềm. Các chức năng đặt sân, quản lý lịch thi đấu, thanh toán cọc và quản lý tài chính tại quầy POS có tính thực tiễn cao, đáp ứng tốt nhu cầu chuyển đổi số của các cơ sở thể thao phong trào.", indent=True)
    add_body_p(doc, "6. Kết luận: Đồng ý cho sinh viên bảo vệ trước Hội đồng chấm tốt nghiệp.", indent=False)

    p_sig_pb = doc.add_paragraph()
    p_sig_pb.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig_pb.paragraph_format.space_before = Pt(18)
    p_sig_pb.paragraph_format.space_after = Pt(3)
    p_sig_pb.paragraph_format.line_spacing = 1.2
    r_spb1 = p_sig_pb.add_run("Hà Nội, ngày ..... tháng ..... năm 2026\nNgười phản biện\n\n\n\n\n")
    r_spb1.font.name = "Times New Roman"
    r_spb1.font.size = Pt(13)
    r_spb2 = p_sig_pb.add_run("....................................................")
    r_spb2.font.name = "Times New Roman"
    r_spb2.font.size = Pt(13)

    doc.add_page_break()

    # ==================== 3. LỜI CẢM ƠN (Image 4) ====================
    add_h1(doc, "LỜI CẢM ƠN")
    add_body_p(doc, "Để hoàn thành đồ án tốt nghiệp đại học này, trước hết em xin bày tỏ lòng biết ơn chân thành và sâu sắc nhất tới Ban Giám hiệu Trường Đại học Công nghiệp Hà Nội cùng toàn thể các thầy cô giáo trong Khoa Công nghệ Thông tin. Trong suốt 4 năm học tập và rèn luyện dưới mái trường, các thầy cô đã tận tình giảng dạy, trang bị cho em những nền tảng tri thức chuyên môn vững chắc và phương pháp nghiên cứu khoa học quý báu.")
    add_body_p(doc, "Đặc biệt, em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến thầy ThS. Nguyễn Đức Lưu – giảng viên trực tiếp hướng dẫn đồ án. Thầy đã luôn dành nhiều thời gian quý báu để định hướng đề tài, tận tình chỉ bảo, đóng góp những ý kiến học thuật và kinh nghiệm thực tiễn sâu sắc, đồng thời động viên em vượt qua những khó khăn về mặt kỹ thuật trong suốt quá trình xây dựng website LockPitch.")
    add_body_p(doc, "Em cũng xin chân thành cảm ơn ban quản lý các cụm sân thể thao phong trào tại Hà Nội đã nhiệt tình hỗ trợ, cung cấp số liệu thực tế và chia sẻ quy trình nghiệp vụ quý giá phục vụ công tác khảo sát hiện trạng của đề tài.")
    add_body_p(doc, "Cuối cùng, em xin gửi lời tri ân sâu sắc tới gia đình, bạn bè đã luôn ở bên động viên, khích lệ và tạo mọi điều kiện tốt nhất để em hoàn thành tốt đồ án tốt nghiệp.")
    add_body_p(doc, "Mặc dù đã có nhiều cố gắng, song do thời gian và kinh nghiệm thực tế còn hạn chế, đồ án khó tránh khỏi những thiếu sót nhất định. Em rất mong nhận được những ý kiến đóng góp, chỉ bảo quý báu của quý thầy cô trong Hội đồng chấm tốt nghiệp để sản phẩm ngày càng được hoàn thiện hơn nữa.")

    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(20)
    p_sig.paragraph_format.space_after = Pt(4)
    r_sig1 = p_sig.add_run("Sinh viên thực hiện\n\n\n\n")
    r_sig1.font.name = "Times New Roman"
    r_sig1.font.size = Pt(13)
    r_sig2 = p_sig.add_run("Nguyễn Quang Sơn")
    r_sig2.font.name = "Times New Roman"
    r_sig2.font.size = Pt(13)
    r_sig2.bold = True

    doc.add_page_break()

    # ==================== 4. MỤC LỤC ====================
    add_h1(doc, "MỤC LỤC")

    toc_items = [
        ("LỜI CẢM ƠN", get_pg("LỜI CẢM ƠN", "i"), True, 0),
        ("MỤC LỤC", get_pg("MỤC LỤC", "ii"), True, 0),
        ("DANH MỤC CÁC BẢNG", get_pg("DANH MỤC CÁC BẢNG", "iii"), True, 0),
        ("DANH MỤC CÁC HÌNH VẼ ĐỒ THỊ", get_pg("DANH MỤC CÁC HÌNH VẼ ĐỒ THỊ", "iv"), True, 0),
        ("DANH MỤC CÁC TỪ VIẾT TẮT", get_pg("DANH MỤC CÁC TỪ VIẾT TẮT", "vii"), True, 0),
        ("CHƯƠNG 1: KHẢO SÁT VÀ CƠ SỞ LÝ THUYẾT HỆ THỐNG", get_pg("CHƯƠNG 1", "1"), True, 0),
        ("1.1 Lý do chọn đề tài và tính cấp thiết", get_pg("1.1", "1"), False, 0.2),
        ("1.1.1 Bối cảnh chuyển đổi số trong lĩnh vực thể thao phong trào", get_pg("1.1.1", "1"), False, 0.4),
        ("1.1.2 Thực trạng quản lý và đặt sân thể thao hiện nay", get_pg("1.1.2", "2"), False, 0.4),
        ("1.1.3 Phân tích các vấn đề tồn tại trong phương thức truyền thống", get_pg("1.1.3", "3"), False, 0.4),
        ("1.2 Khảo sát sơ bộ hiện trạng", get_pg("1.2", "4"), False, 0.2),
        ("1.2.1 Mục tiêu khảo sát", get_pg("1.2.1", "4"), False, 0.4),
        ("1.2.2 Phương pháp khảo sát", get_pg("1.2.2", "4"), False, 0.4),
        ("1.2.3 Đối tượng khảo sát và kết quả sơ bộ", get_pg("1.2.3", "6"), False, 0.4),
        ("1.3 Khảo sát chi tiết và yêu cầu hệ thống", get_pg("1.3", "7"), False, 0.2),
        ("1.3.1 Quy trình hoạt động và luồng nghiệp vụ hệ thống", get_pg("1.3.1", "7"), False, 0.4),
        ("1.3.2 Các yêu cầu chức năng của hệ thống", get_pg("1.3.2", "9"), False, 0.4),
        ("1.3.3 Các yêu cầu phi chức năng của hệ thống", get_pg("1.3.3", "10"), False, 0.4),
        ("1.4 Cơ sở lý thuyết và công nghệ sử dụng", get_pg("1.4", "11"), False, 0.2),
        ("1.4.1 Kiến trúc hệ thống phân tầng (Layered Architecture)", get_pg("1.4.1", "11"), False, 0.4),
        ("1.4.2 Kiến trúc Spring Boot MVC và Thymeleaf Engine", get_pg("1.4.2", "13"), False, 0.4),
        ("1.4.3 Cổng thanh toán trực tuyến VNPay", get_pg("1.4.3", "16"), False, 0.4),
        ("1.4.4 Hệ quản trị cơ sở dữ liệu Microsoft SQL Server", get_pg("1.4.4", "18"), False, 0.4),
        ("CHƯƠNG 2: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG", get_pg("CHƯƠNG 2", "20"), True, 0),
        ("2.1 Biểu đồ use case", get_pg("2.1", "20"), False, 0.2),
        ("2.2 Các use case chính", get_pg("2.2", "20"), False, 0.2),
        ("2.2.1 Các use case phần quản trị và quầy POS", get_pg("2.2.1", "21"), False, 0.4),
        ("2.2.2 Phân rã một số use case nghiệp vụ phức tạp", get_pg("2.2.2", "22"), False, 0.4),
        ("2.3 Mô tả chi tiết các use case", get_pg("2.3", "23"), False, 0.2),
        ("2.3.1 Mô tả use case Đặt lịch sân trực tuyến", get_pg("2.3.1", "23"), False, 0.4),
        ("2.3.2 Mô tả use case Thanh toán trực tuyến VNPay", get_pg("2.3.2", "24"), False, 0.4),
        ("2.3.3 Mô tả use case Đặt lịch tại quầy POS", get_pg("2.3.3", "25"), False, 0.4),
        ("2.3.4 Mô tả use case Quản lý hóa đơn và phụ phí", get_pg("2.3.4", "26"), False, 0.4),
        ("2.3.5 Mô tả use case Quản lý danh mục sân bóng", get_pg("2.3.5", "27"), False, 0.4),
        ("2.3.6 Mô tả use case Quản lý ca sân và bảng giá", get_pg("2.3.6", "28"), False, 0.4),
        ("2.3.7 Mô tả use case Quản lý dịch vụ phụ trợ", get_pg("2.3.7", "29"), False, 0.4),
        ("2.3.8 Mô tả use case Quản lý phiếu giảm giá Voucher", get_pg("2.3.8", "30"), False, 0.4),
        ("2.3.9 Mô tả use case Đăng ký và Đăng nhập", get_pg("2.3.9", "31"), False, 0.4),
        ("2.3.10 Mô tả use case Đánh giá sân bóng", get_pg("2.3.10", "32"), False, 0.4),
        ("2.3.11 Mô tả use case Thống kê báo cáo doanh thu", get_pg("2.3.11", "33"), False, 0.4),
        ("2.4 Phân tích các use case", get_pg("2.4", "34"), False, 0.2),
        ("2.4.1 Use case Đặt lịch sân trực tuyến", get_pg("2.4.1", "34"), False, 0.4),
        ("2.4.2 Use case Thanh toán trực tuyến VNPay", get_pg("2.4.2", "36"), False, 0.4),
        ("2.4.3 Use case Đặt lịch tại quầy POS", get_pg("2.4.3", "38"), False, 0.4),
        ("2.4.4 Use case Quản lý hóa đơn và phụ phí", get_pg("2.4.4", "40"), False, 0.4),
        ("2.4.5 Use case Quản lý sân bóng", get_pg("2.4.5", "42"), False, 0.4),
        ("2.4.6 Use case Quản lý ca sân và bảng giá", get_pg("2.4.6", "44"), False, 0.4),
        ("2.4.7 Use case Quản lý dịch vụ phụ trợ", get_pg("2.4.7", "46"), False, 0.4),
        ("2.4.8 Use case Quản lý phiếu giảm giá Voucher", get_pg("2.4.8", "48"), False, 0.4),
        ("2.4.9 Use case Đăng ký và Đăng nhập", get_pg("2.4.9", "50"), False, 0.4),
        ("2.4.10 Use case Đánh giá sân bóng", get_pg("2.4.10", "52"), False, 0.4),
        ("2.4.11 Use case Thống kê báo cáo doanh thu", get_pg("2.4.11", "54"), False, 0.4),
        ("2.5 Thiết kế giao diện", get_pg("2.5", "56"), False, 0.2),
        ("2.6 Thiết kế sơ bộ các luồng màn hình", get_pg("2.6", "66"), False, 0.2),
        ("2.7 Thiết kế cơ sở dữ liệu", get_pg("2.7", "73"), False, 0.2),
        ("CHƯƠNG 3: XÂY DỰNG, CÀI ĐẶT VÀ KIỂM THỬ HỆ THỐNG", get_pg("CHƯƠNG 3", "82"), True, 0),
        ("3.1 Yêu cầu phần cứng và phần mềm", get_pg("3.1", "82"), False, 0.2),
        ("3.2 Giới thiệu website đặt lịch sân thể thao LockPitch", get_pg("3.2", "84"), False, 0.2),
        ("3.3 Kiểm thử", get_pg("3.3", "97"), False, 0.2),
        ("3.3.1 Kiểm thử chức năng", get_pg("3.3.1", "97"), False, 0.4),
        ("3.3.2 Kiểm thử tương thích", get_pg("3.3.2", "102"), False, 0.4),
        ("3.3.3 Kiểm thử cấu hình", get_pg("3.3.3", "103"), False, 0.4),
        ("3.3.4 Kết quả kiểm thử tổng hợp", get_pg("3.3.4", "104"), False, 0.4),
        ("3.4 Kết luận và hướng phát triển", get_pg("3.4", "105"), False, 0.2),
        ("TÀI LIỆU THAM KHẢO", get_pg("TÀI LIỆU THAM KHẢO", "107"), True, 0),
        ("PHỤ LỤC", get_pg("PHỤ LỤC", "109"), True, 0)
    ]

    for title, pg, is_bold, indent_in in toc_items:
        add_toc_entry(doc, title, pg, is_major=is_bold, indent_in=indent_in)

    doc.add_page_break()

    # ==================== 5. DANH MỤC CÁC BẢNG ====================
    add_h1(doc, "DANH MỤC CÁC BẢNG")

    tables_catalog = [
        ("Bảng 1.1 Kế hoạch phỏng vấn thu thập yêu cầu", get_pg("Bảng 1.1", "4")),
        ("Bảng 1.2 Phiếu phỏng vấn khảo sát người vận hành sân bóng", get_pg("Bảng 1.2", "5")),
        ("Bảng 1.3 So sánh phương thức truyền thống và hệ thống LockPitch", get_pg("Bảng 1.3", "6")),
        ("Bảng 1.4 Danh sách các tham số cấu hình hệ thống", get_pg("Bảng 1.4", "18")),
        ("Bảng 2.1 Cấu trúc bảng VENUE (Cơ sở sân bãi)", get_pg("Bảng 2.1", "74")),
        ("Bảng 2.2 Cấu trúc bảng SAN_BONG (Sân bóng con)", get_pg("Bảng 2.2", "75")),
        ("Bảng 2.3 Cấu trúc bảng CA (Khung giờ đá)", get_pg("Bảng 2.3", "76")),
        ("Bảng 2.4 Cấu trúc bảng SAN_CA (Lịch ca sân & Giá)", get_pg("Bảng 2.4", "77")),
        ("Bảng 2.5 Cấu trúc bảng HOA_DON (Hóa đơn đặt sân)", get_pg("Bảng 2.5", "78")),
        ("Bảng 2.6 Cấu trúc bảng HOA_DON_CHI_TIET (Chi tiết hóa đơn)", get_pg("Bảng 2.6", "79")),
        ("Bảng 2.7 Cấu trúc bảng DICH_VU_SAN_BONG (Dịch vụ phụ trợ)", get_pg("Bảng 2.7", "80")),
        ("Bảng 2.8 Cấu trúc bảng PHIEU_GIAM_GIA (Voucher khuyến mại)", get_pg("Bảng 2.8", "81")),
        ("Bảng 3.1 Bảng cấu hình phần cứng và phần mềm triển khai", get_pg("Bảng 3.1", "83")),
        ("Bảng 3.2 Kế hoạch kiểm thử chức năng tổng quát", get_pg("Bảng 3.2", "98")),
        ("Bảng 3.3 Danh sách chi tiết các kịch bản kiểm thử (Test Cases)", get_pg("Bảng 3.3", "99")),
        ("Bảng 3.4 Bảng kết quả kiểm thử tính tương thích đa nền tảng", get_pg("Bảng 3.4", "102")),
        ("Bảng 3.5 Bảng kết quả kiểm thử cấu hình phần cứng và mạng", get_pg("Bảng 3.5", "103")),
        ("Bảng 3.6 Bảng tổng hợp kết quả kiểm thử hệ thống", get_pg("Bảng 3.6", "104"))
    ]

    for title, pg in tables_catalog:
        add_toc_entry(doc, title, pg, is_major=False, indent_in=0)

    doc.add_page_break()

    # ==================== 6. DANH MỤC CÁC HÌNH VẼ ĐỒ THỊ ====================
    add_h1(doc, "DANH MỤC CÁC HÌNH VẼ ĐỒ THỊ")

    figures_catalog = [
        ("Hình 1.1 Phiếu điều tra khảo sát nhu cầu đặt lịch sân thể thao", get_pg("Hình 1.1", "5")),
        ("Hình 1.2 Quy trình nghiệp vụ hoạt động tổng thể hệ thống LockPitch", get_pg("Hình 1.2", "8")),
        ("Hình 1.3 Kiến trúc hệ thống phân tầng (Layered Architecture)", get_pg("Hình 1.3", "12")),
        ("Hình 1.4 Mô hình xử lý luồng trong kiến trúc Spring Boot MVC", get_pg("Hình 1.4", "14")),
        ("Hình 1.5 Quy trình xử lý thanh toán trực tuyến qua cổng VNPay", get_pg("Hình 1.5", "17")),
        ("Hình 2.1 Biểu đồ Use Case tổng quát hệ thống LockPitch", get_pg("Hình 2.1", "20")),
        ("Hình 2.2 Biểu đồ Use Case phân hệ Quản trị và điều hành POS", get_pg("Hình 2.2", "21")),
        ("Hình 2.3 Biểu đồ phân rã Use Case Đặt sân và Thanh toán", get_pg("Hình 2.3", "22")),
        ("Hình 2.4 Biểu đồ trình tự use case Đặt lịch sân trực tuyến", get_pg("Hình 2.4", "34")),
        ("Hình 2.5 Biểu đồ lớp use case Đặt lịch sân trực tuyến", get_pg("Hình 2.5", "35")),
        ("Hình 2.6 Biểu đồ trình tự use case Thanh toán trực tuyến VNPay", get_pg("Hình 2.6", "36")),
        ("Hình 2.7 Biểu đồ lớp use case Thanh toán trực tuyến VNPay", get_pg("Hình 2.7", "37")),
        ("Hình 2.8 Biểu đồ trình tự use case Đặt lịch tại quầy POS", get_pg("Hình 2.8", "38")),
        ("Hình 2.9 Biểu đồ lớp use case Đặt lịch tại quầy POS", get_pg("Hình 2.9", "39")),
        ("Hình 2.10 Biểu đồ trình tự use case Quản lý hóa đơn và phụ phí", get_pg("Hình 2.10", "40")),
        ("Hình 2.11 Biểu đồ lớp use case Quản lý hóa đơn và phụ phí", get_pg("Hình 2.11", "41")),
        ("Hình 2.12 Biểu đồ trình tự use case Quản lý sân bóng", get_pg("Hình 2.12", "42")),
        ("Hình 2.13 Biểu đồ lớp use case Quản lý sân bóng", get_pg("Hình 2.13", "43")),
        ("Hình 2.14 Biểu đồ trình tự use case Quản lý ca sân và bảng giá", get_pg("Hình 2.14", "44")),
        ("Hình 2.15 Biểu đồ lớp use case Quản lý ca sân và bảng giá", get_pg("Hình 2.15", "45")),
        ("Hình 2.16 Biểu đồ trình tự use case Quản lý dịch vụ phụ trợ", get_pg("Hình 2.16", "46")),
        ("Hình 2.17 Biểu đồ lớp use case Quản lý dịch vụ phụ trợ", get_pg("Hình 2.17", "47")),
        ("Hình 2.18 Biểu đồ trình tự use case Quản lý phiếu giảm giá Voucher", get_pg("Hình 2.18", "48")),
        ("Hình 2.19 Biểu đồ lớp use case Quản lý phiếu giảm giá Voucher", get_pg("Hình 2.19", "49")),
        ("Hình 2.20 Biểu đồ trình tự use case Đăng ký và Đăng nhập", get_pg("Hình 2.20", "50")),
        ("Hình 2.21 Biểu đồ lớp use case Đăng ký và Đăng nhập", get_pg("Hình 2.21", "51")),
        ("Hình 2.22 Biểu đồ trình tự use case Đánh giá sân bóng", get_pg("Hình 2.22", "52")),
        ("Hình 2.23 Biểu đồ lớp use case Đánh giá sân bóng", get_pg("Hình 2.23", "53")),
        ("Hình 2.24 Biểu đồ trình tự use case Thống kê báo cáo doanh thu", get_pg("Hình 2.24", "54")),
        ("Hình 2.25 Biểu đồ lớp use case Thống kê báo cáo doanh thu", get_pg("Hình 2.25", "55")),
        ("Hình 2.26 Màn hình Trang chủ LockPitch", get_pg("Hình 2.26", "56")),
        ("Hình 2.27 Màn hình Danh sách sân & Bộ lọc tìm kiếm", get_pg("Hình 2.27", "57")),
        ("Hình 2.28 Màn hình Chi tiết sân bóng & Chọn ca sân", get_pg("Hình 2.28", "58")),
        ("Hình 2.29 Màn hình Xác nhận đặt sân & Thanh toán đặt cọc", get_pg("Hình 2.29", "59")),
        ("Hình 2.30 Màn hình Đăng ký / Đăng nhập tài khoản", get_pg("Hình 2.30", "60")),
        ("Hình 2.31 Màn hình Bàn làm việc bán hàng POS tại quầy", get_pg("Hình 2.31", "61")),
        ("Hình 2.32 Màn hình Dashboard quản trị viên", get_pg("Hình 2.32", "62")),
        ("Hình 2.33 Màn hình Quản lý sân bóng & Ca sân", get_pg("Hình 2.33", "63")),
        ("Hình 2.34 Màn hình Quản lý hóa đơn & Thanh toán", get_pg("Hình 2.34", "64")),
        ("Hình 2.35 Màn hình Thống kê doanh thu & Báo cáo", get_pg("Hình 2.35", "65")),
        ("Hình 2.36 Biểu đồ điều hướng màn hình hệ thống LockPitch", get_pg("Hình 2.36", "66")),
        ("Hình 2.37 Biểu đồ trình tự mô hình hóa luồng đặt sân trực tuyến", get_pg("Hình 2.37", "67")),
        ("Hình 2.38 Biểu đồ trình tự mô hình hóa luồng thanh toán VNPay", get_pg("Hình 2.38", "68")),
        ("Hình 2.39 Biểu đồ trình tự mô hình hóa luồng đặt sân tại quầy POS", get_pg("Hình 2.39", "69")),
        ("Hình 2.40 Biểu đồ trình tự mô hình hóa luồng tìm kiếm sân bóng", get_pg("Hình 2.40", "70")),
        ("Hình 2.41 Biểu đồ trình tự mô hình hóa luồng quản lý sân ca", get_pg("Hình 2.41", "71")),
        ("Hình 2.42 Biểu đồ trình tự mô hình hóa luồng thống kê doanh thu", get_pg("Hình 2.42", "72")),
        ("Hình 2.43 Mô hình thiết kế dữ liệu vật lý (Physical ERD)", get_pg("Hình 2.43", "73")),
        ("Hình 3.1 Giao diện Trang chủ người dùng", get_pg("Hình 3.1", "84")),
        ("Hình 3.2 Giao diện Đăng ký tài khoản", get_pg("Hình 3.2", "85")),
        ("Hình 3.3 Giao diện Đăng nhập hệ thống", get_pg("Hình 3.3", "86")),
        ("Hình 3.4 Giao diện Danh sách sân bóng & Bộ lọc tìm kiếm", get_pg("Hình 3.4", "87")),
        ("Hình 3.5 Giao diện Chi tiết sân bóng và Chọn ca sân", get_pg("Hình 3.5", "88")),
        ("Hình 3.6 Giao diện Đặt sân và Thanh toán trực tuyến VNPay", get_pg("Hình 3.6", "89")),
        ("Hình 3.7 Giao diện Lịch sử đặt sân & Chi tiết vé điện tử QR Code", get_pg("Hình 3.7", "90")),
        ("Hình 3.8 Giao diện Bàn làm việc POS tại quầy thu ngân", get_pg("Hình 3.8", "91")),
        ("Hình 3.9 Giao diện Quản lý danh sách lịch đặt sân", get_pg("Hình 3.9", "92")),
        ("Hình 3.10 Giao diện Quản lý danh mục sân bóng", get_pg("Hình 3.10", "93")),
        ("Hình 3.11 Giao diện Cấu hình ca sân và thiết lập bảng giá", get_pg("Hình 3.11", "94")),
        ("Hình 3.12 Giao diện Quản lý phiếu giảm giá Voucher", get_pg("Hình 3.12", "95")),
        ("Hình 3.13 Giao diện Báo cáo thống kê doanh thu", get_pg("Hình 3.13", "96")),
        ("Hình 3.14 Giao diện chức năng kiểm thử đặt lịch (LG_1)", get_pg("Hình 3.14", "100")),
        ("Hình 3.15 Kết quả kiểm thử kịch bản LG_1 thành công", get_pg("Hình 3.15", "101")),
        ("Hình 3.16 Kết quả kiểm thử kịch bản LG_2 chặn trùng ca", get_pg("Hình 3.16", "102"))
    ]

    for title, pg in figures_catalog:
        add_toc_entry(doc, title, pg, is_major=False, indent_in=0)

    doc.add_page_break()

    # ==================== 7. DANH MỤC CÁC TỪ VIẾT TẮT ====================
    add_h1(doc, "DANH MỤC CÁC KÝ HIỆU, CHỮ VIẾT TẮT")

    abbr_headers = ["STT", "Chữ viết tắt", "Tên tiếng Anh đầy đủ", "Ý nghĩa chuyên môn"]
    abbr_rows = [
        ["1", "API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
        ["2", "BCE", "Boundary - Control - Entity", "Mô hình kiến trúc phân tầng trong phân tích hướng đối tượng"],
        ["3", "CRUD", "Create, Read, Update, Delete", "Bốn thao tác dữ liệu cơ bản"],
        ["4", "CSS", "Cascading Style Sheets", "Ngôn ngữ định dạng trang web"],
        ["5", "DTO", "Data Transfer Object", "Đối tượng truyền tải dữ liệu giữa các tầng kiến trúc"],
        ["6", "ERD", "Entity Relationship Diagram", "Sơ đồ quan hệ thực thể cơ sở dữ liệu"],
        ["7", "HTML", "HyperText Markup Language", "Ngôn ngữ đánh dấu siêu văn bản"],
        ["8", "HTTP/HTTPS", "HyperText Transfer Protocol Secure", "Giao thức truyền tải siêu văn bản an toàn"],
        ["9", "JPA", "Java Persistence API", "Đặc tả chuẩn quản lý dữ liệu đối tượng trong Java"],
        ["10", "JWT", "JSON Web Token", "Chuẩn mã hóa token xác thực phân tán"],
        ["11", "MVC", "Model - View - Controller", "Mô hình kiến trúc phần mềm 3 tầng"],
        ["12", "ORM", "Object-Relational Mapping", "Kỹ thuật ánh xạ quan hệ đối tượng"],
        ["13", "OTP", "One-Time Password", "Mật khẩu xác thực dùng một lần"],
        ["14", "POS", "Point of Sale", "Hệ thống bàn làm việc bán hàng tại quầy"],
        ["15", "REST", "Representational State Transfer", "Kiểu kiến trúc dịch vụ mạng"],
        ["16", "RDBMS", "Relational Database Management System", "Hệ quản trị cơ sở dữ liệu quan hệ"],
        ["17", "SQL", "Structured Query Language", "Ngôn ngữ truy vấn dữ liệu có cấu trúc"],
        ["18", "UI/UX", "User Interface / User Experience", "Giao diện và trải nghiệm người dùng"],
        ["19", "UML", "Unified Modeling Language", "Ngôn ngữ mô hình hóa thống nhất"],
        ["20", "VNPay", "Vietnam Payment Solution JSC", "Cổng thanh toán điện tử quốc gia"]
    ]
    add_styled_table(doc, "Bảng tra cứu các từ viết tắt chuyên ngành trong đồ án", abbr_headers, abbr_rows, [0.6, 1.2, 2.5, 2.5])
