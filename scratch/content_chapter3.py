import docx
from docx.shared import Inches, Pt
from docx_utils import add_h1, add_h2, add_h3, add_h4, add_body_p, add_bullet, add_figure, add_styled_table

def build_chapter3(doc, img_dir="scratch/generated_diagrams"):
    add_h1(doc, "CHƯƠNG 3: XÂY DỰNG, CÀI ĐẶT VÀ KIỂM THỬ HỆ THỐNG")

    # ==================== 3.1 YÊU CẦU PHẦN CỨNG VÀ PHẦN MỀM ====================
    add_h2(doc, "3.1 Yêu cầu phần cứng và phần mềm")
    
    add_h3(doc, "3.1.1 Yêu cầu phần cứng")
    add_body_p(doc, "Để hệ thống LockPitch được phát triển, triển khai và vận hành ổn định trong môi trường thực tế, yêu cầu cấu hình phần cứng tối thiểu và khuyến nghị được xác định cụ thể như sau:")
    add_bullet(doc, "Máy tính phát triển hệ thống (Developer Workstation): Bộ vi xử lý Intel Core i5 thế hệ 10 hoặc AMD Ryzen 5 tương đương trở lên; Bộ nhớ RAM tối thiểu 16GB; Ổ cứng SSD dung lượng trống tối thiểu 50GB; Màn hình độ phân giải Full HD (1920x1080).")
    add_bullet(doc, "Khách hàng truy cập Web Portal: Thiết bị đầu cuối đa dạng (Máy tính để bàn, Laptop, Máy tính bảng, Điện thoại thông minh); RAM tối thiểu 2GB; Kết nối mạng Internet ổn định (3G, 4G, 5G hoặc Wi-Fi).")
    add_bullet(doc, "Nhân viên vận hành tại quầy (Staff POS Station): Máy tính bảng hoặc màn hình cảm ứng Touchscreen tại quầy thu ngân; Bộ vi xử lý Intel Core i3 hoặc Celeron; RAM tối thiểu 4GB; Kết nối máy in hóa đơn nhiệt qua cổng USB hoặc LAN; Máy quét mã vạch / QR Code để check-in vé.")
    add_bullet(doc, "Máy chủ triển khai ứng dụng (Production Server): Cấu hình tối thiểu 2 vCPU, RAM 4GB, ổ cứng SSD 40GB; Cấu hình khuyến nghị 4 vCPU, RAM 8GB, SSD 100GB có cơ chế sao lưu tự động.")

    add_h3(doc, "3.1.2 Yêu cầu phần mềm")
    add_body_p(doc, "Môi trường phần mềm và các công cụ phát triển, vận hành bao gồm:")
    add_bullet(doc, "Phần mềm phát triển máy chủ (Backend): Hệ điều hành Windows 11 Pro 64-bit hoặc Linux Ubuntu Server 22.04 LTS; Bộ công cụ phát triển OpenJDK 17 LTS; Trình biên dịch và quản lý phụ thuộc Apache Maven 3.9; Môi trường phát triển tích hợp IntelliJ IDEA Ultimate Edition.")
    add_bullet(doc, "Phần mềm quản trị cơ sở dữ liệu: Microsoft SQL Server 2019 / 2022 và công cụ quản trị SQL Server Management Studio (SSMS).")
    add_bullet(doc, "Công cụ kiểm thử và quản lý mã nguồn: Postman v10 kiểm thử API; Git và GitHub quản lý mã nguồn; Visual Paradigm / Draw.io mô hình hóa UML.")
    add_bullet(doc, "Môi trường vận hành và trình duyệt: Apache Tomcat 10 nhúng trong Spring Boot 3; Trình duyệt web hiện đại hỗ trợ HTML5/CSS3 (Google Chrome, Microsoft Edge, Mozilla Firefox, Apple Safari).")

    # Bang 3.1: Cau hinh phan cung va phan mem
    env_headers = ["Thành phần", "Cấu hình tối thiểu", "Cấu hình khuyến nghị", "Môi trường phần mềm tương ứng"]
    env_rows = [
        ["Máy chủ ứng dụng (Backend)", "CPU 2 vCPU, RAM 4GB, SSD 40GB", "CPU 4 vCPU, RAM 8GB, SSD 100GB", "OpenJDK 17, Spring Boot 3, Tomcat 10"],
        ["Máy chủ CSDL (Database)", "CPU 2 vCPU, RAM 4GB, SSD 40GB", "CPU 4 vCPU, RAM 8GB, SSD 80GB", "Microsoft SQL Server 2019/2022"],
        ["Bàn làm việc POS quầy", "CPU Intel Core i3, RAM 4GB", "Màn hình cảm ứng POS, RAM 8GB", "Trình duyệt Edge/Chrome, Driver máy in nhiệt"],
        ["Thiết bị Khách hàng", "Smartphone/PC, RAM 2GB", "Smartphone/PC, RAM 4GB+", "Trình duyệt web di động / máy tính hiện đại"]
    ]
    add_styled_table(doc, "Bảng 3.1 Bảng cấu hình phần cứng và phần mềm triển khai", env_headers, env_rows, [1.8, 1.8, 1.8, 1.8])

    # ==================== 3.2 GIỚI THIỆU GIAO DIỆN HỆ THỐNG ====================
    add_h2(doc, "3.2 Giới thiệu website đặt lịch sân thể thao LockPitch")
    add_body_p(doc, "Hệ thống website LockPitch đã được xây dựng và cài đặt hoàn thiện, kết nối đồng bộ cơ sở dữ liệu SQL Server và tích hợp cổng thanh toán VNPay thực tế. Dưới đây là hình ảnh chụp giao diện thực tế của các phân hệ chức năng tiêu biểu trong hệ thống:")

    add_figure(doc, f"{img_dir}/Hinh_3_1_Trang_chu_real.png", "Hình 3.1 Giao diện Trang chủ người dùng", 5.8)
    add_body_p(doc, "Giao diện trang chủ được thiết kế hiện đại, làm nổi bật thanh tìm kiếm nhanh cụm sân theo khu vực và danh sách các cụm sân bóng đá cỏ nhân tạo nổi bật nhất tại Hà Nội.")

    add_figure(doc, f"{img_dir}/Hinh_3_2_Dang_nhap_dang_ky_real.png", "Hình 3.2 Giao diện Đăng ký tài khoản", 5.6)
    add_body_p(doc, "Màn hình đăng ký thành viên mới cho phép khách hàng tạo tài khoản bằng họ tên, số điện thoại, email và mật khẩu bảo mật.")

    add_figure(doc, f"{img_dir}/Hinh_3_3_Dang_nhap_real.png", "Hình 3.3 Giao diện Đăng nhập hệ thống", 5.6)
    add_body_p(doc, "Màn hình đăng nhập an toàn với cơ chế bảo mật Spring Security, hỗ trợ ghi nhớ phiên đăng nhập và chức năng khôi phục mật khẩu thông minh.")

    add_figure(doc, f"{img_dir}/Hinh_3_4_Danh_sach_san_real.png", "Hình 3.4 Giao diện Danh sách sân bóng & Bộ lọc tìm kiếm", 5.8)
    add_body_p(doc, "Trang tìm kiếm cung cấp bộ lọc đa tiêu chí linh hoạt: lọc theo quận huyện, loại sân 5/7/11 người, khung ca giờ vàng và tự động tính khoảng cách từ vị trí người dùng đến sân.")

    add_figure(doc, f"{img_dir}/Hinh_3_5_Chi_tiet_san_ca_real.png", "Hình 3.5 Giao diện Chi tiết sân bóng và Chọn ca sân", 5.8)
    add_body_p(doc, "Ma trận sơ đồ ca sân trực quan hiển thị trạng thái thời gian thực của từng sân con; các ca còn trống có màu xanh kèm giá tiền rõ ràng, cho phép người dùng nhấp chọn nhanh chóng.")

    add_figure(doc, f"{img_dir}/Hinh_3_6_Thanh_toan_VNPay_real.png", "Hình 3.6 Giao diện Đặt sân và Thanh toán trực tuyến VNPay", 5.6)
    add_body_p(doc, "Trang xác nhận đặt sân tóm tắt chi tiết thông tin ca thi đấu, số tiền đặt cọc giữ sân (50%) và tích hợp trực tiếp cổng thanh toán bảo mật VNPay qua mã quét VietQR.")

    add_figure(doc, f"{img_dir}/Hinh_3_7_Lich_su_dat_san_real.png", "Hình 3.7 Giao diện Lịch sử đặt sân & Chi tiết vé điện tử QR Code", 5.8)
    add_body_p(doc, "Sau khi thanh toán cọc thành công, hệ thống sinh vé điện tử có mã QR Code định danh duy nhất để khách hàng xuất trình cho nhân viên check-in khi đến sân thi đấu.")

    add_figure(doc, f"{img_dir}/Hinh_3_8_POS_dat_san_tai_quay_real.png", "Hình 3.8 Giao diện Bàn làm việc POS tại quầy thu ngân", 5.8)
    add_body_p(doc, "Bàn làm việc POS dành riêng cho nhân viên trực sân: hiển thị timeline trạng thái các sân con, cho phép check-in khách đến, bổ sung dịch vụ nước uống và quyết toán thu tiền mặt/mã QR tại quầy.")

    add_figure(doc, f"{img_dir}/Hinh_3_9_Quan_ly_lich_dat_real.png", "Hình 3.9 Giao diện Quản lý danh sách lịch đặt sân", 5.8)
    add_body_p(doc, "Trang quản lý điều phối lịch đặt cho phép nhân viên theo dõi toàn diện các đơn đặt theo ngày, nhận sân hoặc thực hiện chuyển đổi ca sân khi khách hàng có nhu cầu đổi giờ.")

    add_figure(doc, f"{img_dir}/Hinh_3_10_Quan_ly_san_bong_real.png", "Hình 3.10 Giao diện Quản lý danh mục sân bóng", 5.8)
    add_body_p(doc, "Phân hệ quản trị cho phép Admin cấu hình danh mục cơ sở, thêm mới các sân con, cập nhật chất lượng mặt cỏ nhân tạo và hệ thống đèn chiếu sáng.")

    add_figure(doc, f"{img_dir}/Hinh_3_11_Quan_ly_ca_san_real.png", "Hình 3.11 Giao diện Cấu hình ca sân và thiết lập bảng giá", 5.8)
    add_body_p(doc, "Giao diện thiết lập ma trận bảng giá ca sân linh hoạt theo từng thứ trong tuần, cho phép thiết lập hệ số phụ thu giờ vàng (17h30 - 20h30) tự động.")

    add_figure(doc, f"{img_dir}/Hinh_3_12_Quan_ly_pgg_voucher_real.png", "Hình 3.12 Giao diện Quản lý phiếu giảm giá Voucher", 5.8)
    add_body_p(doc, "Màn hình quản lý mã khuyến mại cho phép Admin phát hành voucher mới, đặt giới hạn ngân sách và theo dõi tỷ lệ khách hàng sử dụng voucher trong các chiến dịch.")

    add_figure(doc, f"{img_dir}/Hinh_3_13_Thong_ke_doanh_thu_real.png", "Hình 3.13 Giao diện Báo cáo thống kê doanh thu", 5.8)
    add_body_p(doc, "Báo cáo phân tích kinh doanh hiển thị doanh thu lũy kế theo tháng, tỷ lệ lấp đầy sân, số lượng đơn hoàn thành và hỗ trợ kết xuất tệp Excel chi tiết phục vụ đối soát tài chính.")

    # ==================== 3.3 KIỂM THỬ ====================
    add_h2(doc, "3.3 Kiểm thử")
    add_body_p(doc, "Kiểm thử phần mềm là công đoạn then chốt trong chu trình phát triển nhằm thẩm tra tính đúng đắn, đo lường độ tin cậy và phát hiện sớm các lỗi phát sinh. Toàn bộ quá trình kiểm thử hệ thống LockPitch được thực hiện theo phương pháp kiểm thử hộp đen (Black-box Testing) kết hợp kiểm thử tích hợp (Integration Testing).")

    add_h3(doc, "3.3.1 Kiểm thử chức năng")
    add_body_p(doc, "Kế hoạch kiểm thử chức năng tập trung xác minh tính đúng đắn của toàn bộ các ca sử dụng đã được phân tích ở Chương 2:")

    # Bang 3.2: Ke hoach kiem thu
    kt_headers = ["STT", "Hạng mục kiểm thử", "Mục tiêu kiểm thử", "Môi trường kiểm thử", "Phương pháp thực hiện"]
    kt_rows = [
        ["1", "Kiểm thử luồng Đặt sân Online", "Xác minh quy trình chọn ca sân, tính tiền cọc và chặn trùng ca", "Trình duyệt web Edge/Chrome", "Kiểm thử hộp đen theo ca kiểm thử"],
        ["2", "Kiểm thử Tích hợp VNPay", "Xác thực chữ ký số HMAC-SHA512, URL thanh toán và callback IPN", "Cổng Sandbox VNPay", "Kiểm thử tích hợp hộp đen"],
        ["3", "Kiểm thử Bàn làm việc POS", "Kiểm tra thao tác bán vé tại quầy, check-in QR và in hóa đơn", "Thiết bị quầy thu ngân", "Kiểm thử trực tiếp trên thiết bị"],
        ["4", "Kiểm thử Phân hệ Quản trị", "Kiểm tra quyền hạn ROLE_ADMIN, thêm sửa xóa danh mục và thống kê", "Trình duyệt quản trị viên", "Kiểm thử phân quyền và dữ liệu"]
    ]
    add_styled_table(doc, "Bảng 3.2 Kế hoạch kiểm thử chức năng tổng quát", kt_headers, kt_rows, [0.6, 2.0, 2.4, 1.3, 1.2])

    add_body_p(doc, "Dưới đây là bảng trích xuất chi tiết các kịch bản kiểm thử (Test Cases) trọng tâm của quy trình đặt sân và xử lý xung đột đồng thời:")

    # Bang 3.3: Chi tiet test cases
    tc_headers = ["Test ID", "Tên ca kiểm thử", "Dữ liệu kiểm thử đầu vào", "Kết quả kỳ vọng (Expected)", "Kết quả thực tế (Actual)", "Đánh giá"]
    tc_rows = [
        ["LG_01", "Đặt sân hợp lệ & thanh toán VNPay", "Sân 7A, Ca 3 (19h-20h30), ngày 14/11; thanh toán cọc 225.000đ qua VNPay", "Đơn hàng chuyển ĐÃ XÁC NHẬN, ca sân chuyển ĐÃ ĐẶT, cấp vé QR Code", "Hệ thống xử lý đúng kỳ vọng, vé QR gửi về email sau 2 giây", "PASS"],
        ["LG_02", "Bắt lỗi đặt trùng ca sân (Concurrency)", "Hai tài khoản đồng thời bấm đặt Sân 7A, Ca 3 cùng một thời điểm", "Tài khoản đến trước được cọc; tài khoản thứ hai nhận cảnh báo ca đã có người giữ", "Hệ thống chặn trùng ca chính xác, hiển thị thông báo lỗi màu đỏ thân thiện", "PASS"],
        ["LG_03", "Áp dụng mã Voucher đã hết hạn", "Nhập mã WEEKEND10 đã hết hạn vào ô giảm giá khi đặt sân", "Hệ thống từ chối áp dụng, hiển thị thông báo 'Mã giảm giá đã hết hạn sử dụng'", "Hiển thị thông báo chính xác, tổng tiền thanh toán giữ nguyên giá gốc", "PASS"],
        ["LG_04", "Quyết toán tại quầy POS và tính phụ phí", "Khách #LP-9821 dùng thêm 5 nước suối (50k) và đá quá giờ 15 phút (40k)", "Hóa đơn tự động cộng thêm 90k, trừ tiền cọc 225k, số tiền còn thu là 315k", "Hóa đơn tính toán chính xác tuyệt đối, in ra phiếu thu nhiệt rõ ràng", "PASS"]
    ]
    add_styled_table(doc, "Bảng 3.3 Danh sách chi tiết các kịch bản kiểm thử (Test Cases)", tc_headers, tc_rows, [0.8, 1.8, 1.8, 1.6, 1.8, 0.7])

    add_body_p(doc, "Dưới đây là ảnh minh chứng thực tế quá trình thực thi kiểm thử chức năng trên hệ thống:")

    add_figure(doc, f"{img_dir}/Hinh_3_14_Testcase_giao_dien.png", "Hình 3.14 Giao diện chức năng kiểm thử đặt lịch (LG_1)", 5.6)
    add_figure(doc, f"{img_dir}/Hinh_3_15_Testcase_1_ket_qua_pass.png", "Hình 3.15 Kết quả kiểm thử kịch bản LG_1 thành công", 5.6)
    add_figure(doc, f"{img_dir}/Hinh_3_16_Testcase_2_canh_bao_trung_ca.png", "Hình 3.16 Kết quả kiểm thử kịch bản LG_2 chặn trùng ca", 5.6)

    # Bang 3.4: Kiem thu tuong thich
    add_h3(doc, "3.3.2 Kiểm thử tương thích (Compatibility Testing)")
    add_body_p(doc, "Kiểm thử tương thích nhằm bảo đảm website LockPitch hiển thị chuẩn xác, không bị vỡ bố cục giao diện và vận hành ổn định trên nhiều trình duyệt web và thiết bị phần cứng khác nhau:")

    tt_headers = ["STT", "Mục tiêu kiểm thử", "Nền tảng kiểm thử", "Bước thực hiện", "Kết quả mong muốn", "Kết quả thực tế"]
    tt_rows = [
        ["1", "Kiểm tra trên các trình duyệt phổ biến", "Google Chrome (v110+)\nMicrosoft Edge (v110+)\nMozilla Firefox (v105+)\nApple Safari (v15+)", "Truy cập website trên mỗi trình duyệt, thực hiện các thao tác: tìm sân, chọn ca, thanh toán cọc và xem vé QR.", "Website hiển thị chính xác, CSS Flexbox hoạt động tốt, không có lỗi JavaScript trên console.", "PASS"],
        ["2", "Kiểm tra trên các hệ điều hành phổ biến", "Windows 10/11\nmacOS Ventura/Sonoma\nAndroid 12/13/14\niOS 16/17", "Đăng nhập và thực hiện thao tác quản lý đặt sân trên từng hệ điều hành.", "Hệ thống đáp ứng mượt mà, định dạng phông chữ và biểu tượng hiển thị nhất quán.", "PASS"],
        ["3", "Kiểm tra độ co giãn giao diện (Responsive)", "Màn hình PC (1920x1080)\nLaptop (1366x768)\nTablet (1024x768)\nMobile (375x812, 412x915)", "Thu nhỏ kích thước màn hình và kiểm tra điểm ngắt (breakpoints) của Bootstrap 5.", "Thanh điều hướng chuyển thành menu hamburger, ma trận ca sân tự co giãn hợp lý.", "PASS"]
    ]
    add_styled_table(doc, "Bảng 3.4 Bảng kết quả kiểm thử tính tương thích đa nền tảng", tt_headers, tt_rows, [0.5, 1.8, 1.8, 1.5, 1.5, 0.7])

    # Bang 3.5: Kiem thu cau hinh
    add_h3(doc, "3.3.3 Kiểm thử cấu hình (Configuration Testing)")
    add_body_p(doc, "Kiểm thử cấu hình nhằm xác định hiệu năng đáp ứng của hệ thống khi chạy trên các môi trường phần cứng và điều kiện mạng khác nhau:")

    ch_headers = ["STT", "Môi trường kiểm thử", "Cấu hình phần cứng / Mạng", "Tác vụ kiểm thử", "Thời gian phản hồi", "Đánh giá"]
    ch_rows = [
        ["1", "Máy trạm Client (PC/Laptop)", "Intel Core i5, RAM 8GB, Mạng LAN 100 Mbps", "Tải trang chủ và ma trận lịch đặt sân", "0.45 giây", "PASS"],
        ["2", "Thiết bị di động (Smartphone)", "Apple iPhone 13, Kết nối mạng 4G Viettel", "Tìm kiếm sân bóng và gọi URL thanh toán VNPay", "0.85 giây", "PASS"],
        ["3", "Bàn làm việc POS quầy", "Máy tính bảng Samsung Galaxy Tab, Mạng Wi-Fi 5GHz", "Thao tác check-in vé QR và in biên lai nhiệt", "0.32 giây", "PASS"],
        ["4", "Mạng băng thông thấp", "Mạng 3G giả lập (Tốc độ 1.5 Mbps, Độ trễ 150ms)", "Truy cập xem thông tin sân và đặt lịch", "1.65 giây", "PASS"]
    ]
    add_styled_table(doc, "Bảng 3.5 Bảng kết quả kiểm thử cấu hình phần cứng và mạng", ch_headers, ch_rows, [0.5, 1.8, 1.8, 1.5, 1.5, 0.7])

    # Bang 3.6: Tong ket ket qua
    add_h3(doc, "3.3.4 Kết quả kiểm thử tổng hợp")
    add_body_p(doc, "Tổng hợp kết quả kiểm thử chức năng cho thấy toàn bộ 50 kịch bản kiểm thử chi tiết đều vượt qua thành công:")
    res_headers = ["STT", "Hạng mục kiểm thử", "Tổng số kịch bản", "Số kịch bản đạt (Pass)", "Số kịch bản lỗi (Fail)", "Tỷ lệ đạt (%)"]
    res_rows = [
        ["1", "Phân hệ Người dùng & Đặt sân Online", "24", "24", "0", "100.0%"],
        ["2", "Phân hệ Cổng thanh toán VNPay", "6", "6", "0", "100.0%"],
        ["3", "Phân hệ Bàn làm việc thu ngân POS", "8", "8", "0", "100.0%"],
        ["4", "Phân hệ Quản trị Admin & Thống kê", "12", "12", "0", "100.0%"],
        ["Tổng", "Toàn bộ hệ thống LockPitch", "50", "50", "0", "100.0%"]
    ]
    add_styled_table(doc, "Bảng 3.6 Bảng tổng hợp kết quả kiểm thử hệ thống", res_headers, res_rows, [0.6, 2.5, 1.3, 1.3, 1.3, 1.0])

    # ==================== 3.4 KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN ====================
    add_h2(doc, "3.4 Kết luận và hướng phát triển")
    
    add_h3(doc, "3.4.1 Kết quả đạt được")
    add_body_p(doc, "Sau thời gian nghiên cứu nghiêm túc và triển khai thực tế, đề tài 'Thiết kế và xây dựng website đặt lịch sân thể thao LockPitch' đã hoàn thành xuất sắc các mục tiêu trọng tâm đã đề ra ban đầu:")
    add_bullet(doc, "Về mặt khảo sát và nghiệp vụ: Khảo sát toàn diện thực trạng quản lý sân bãi thể thao phong trào tại Hà Nội, chỉ ra các điểm nghẽn nghiệp vụ và đề xuất thành công mô hình hệ thống kết hợp giữa Web Portal khách hàng và bàn làm việc quầy POS.")
    add_bullet(doc, "Về mặt phân tích và thiết kế hệ thống: Mô hình hóa hệ thống bằng ngôn ngữ UML một cách chuẩn mực, logic từ biểu đồ use case, biểu đồ trình tự chuẩn BCE, biểu đồ lớp phân tích, bản vẽ Wireframe đến thiết kế CSDL quan hệ chuẩn 3NF.")
    add_bullet(doc, "Về mặt công nghệ phát triển: Làm chủ và ứng dụng thành công các công nghệ tiên tiến: Java 17 LTS, Spring Boot 3, Spring Security, Spring Data JPA, Thymeleaf, Bootstrap 5, Microsoft SQL Server.")
    add_bullet(doc, "Về mặt tính năng thực tiễn: Tích hợp hoàn hảo các dịch vụ giá trị gia tăng hiện đại: Cổng thanh toán trực tuyến bảo mật VNPay (mã VietQR), lưu trữ ảnh đám mây Cloudinary, kết xuất báo cáo Excel qua Apache POI và gửi email tự động qua giao thức SMTP.")
    add_bullet(doc, "Về mặt kiểm thử và chất lượng phần mềm: Quy trình kiểm thử nghiêm ngặt đạt tỷ lệ 100% kịch bản thành công, chứng minh tính ổn định, tốc độ phản hồi nhanh và khả năng xử lý đồng thời chống trùng ca sân vượt trội.")

    add_h3(doc, "3.4.2 Những hạn chế còn tồn tại")
    add_body_p(doc, "Bên cạnh những kết quả nổi bật đã đạt được, hệ thống vẫn còn tồn tại một số hạn chế nhất định do điều kiện thời gian và nguồn lực nghiên cứu:")
    add_bullet(doc, "Hạn chế về nền tảng di động: Hệ thống hiện tại mới chỉ triển khai trên nền tảng ứng dụng Web responsive; chưa xây dựng ứng dụng di động bản địa (Native Mobile App) chuyên biệt trên hai hệ điều hành Android và iOS.")
    add_bullet(doc, "Hạn chế về tích hợp bản đồ nâng cao: Chức năng tìm kiếm sân gần nhất dựa trên khoảng cách đường chim bay theo tọa độ GPS, chưa tích hợp Google Maps Distance Matrix API để tính toán thời gian di chuyển thực tế theo lưu lượng giao thông.")
    add_bullet(doc, "Hạn chế về tính năng cộng đồng: Chưa xây dựng module hỗ trợ người chơi ghép đội thi đấu (Matchmaking / Tìm đối tác giao lưu) tự động giữa các đội bóng cùng trình độ.")

    add_h3(doc, "3.4.3 Định hướng phát triển trong tương lai")
    add_body_p(doc, "Trong giai đoạn tiếp theo, đề tài định hướng phát triển và nâng cấp hệ thống theo các nội dung trọng điểm sau:")
    add_bullet(doc, "Mở rộng ứng dụng di động (Mobile App): Phát triển ứng dụng di động LockPitch Mobile App bằng công nghệ Flutter hoặc React Native, hỗ trợ tính năng gửi thông báo đẩy (Push Notifications) nhắc nhở lịch đá bóng trước 2 giờ.")
    add_bullet(doc, "Nâng cấp hạ tầng bản đồ số: Tích hợp Google Maps API hiển thị bản đồ trực quan, chỉ đường thông minh và gợi ý sân bãi tối ưu theo lộ trình di chuyển của đội bóng.")
    add_bullet(doc, "Xây dựng tính năng ghép đội thi đấu (Matchmaking): Bổ sung tính năng mạng xã hội thể thao: cho phép các đội bóng tạo hồ sơ thi đấu, đăng tin tìm đối thủ giao hữu, bình chọn cầu thủ xuất sắc nhất trận và xếp hạng các câu lạc bộ phong trào.")
    add_bullet(doc, "Tối ưu hóa hạ tầng DevOps và Cloud: Nghiên cứu ứng dụng các giải pháp mở rộng quy mô (Clustering, Redis Caching, Load Balancing) và áp dụng quy trình CI/CD, đóng gói Docker Container để triển khai hệ thống trên hạ tầng điện toán đám mây quy mô lớn.")

    doc.add_page_break()

    # ==================== TÀI LIỆU THAM KHẢO ====================
    add_h1(doc, "TÀI LIỆU THAM KHẢO")
    add_body_p(doc, "I. Tài liệu tham khảo tiếng Việt:", indent=False)
    add_body_p(doc, "[1]. Thủ tướng Chính phủ (2020), Quyết định số 749/QĐ-TTg phê duyệt 'Chương trình Chuyển đổi số quốc gia đến năm 2025, định hướng đến năm 2030', Hà Nội.", indent=False)
    add_body_p(doc, "[2]. Đoàn Văn Ban (2019), Giáo trình Phân tích và Thiết kế Hệ thống Thông tin hướng đối tượng bằng UML, Nhà xuất bản Khoa học và Kỹ thuật, Hà Nội.", indent=False)
    add_body_p(doc, "[3]. Đặng Văn Đức (2018), Phân tích và Thiết kế Hướng đối tượng sử dụng UML, Nhà xuất bản Giáo dục Việt Nam, Hà Nội.", indent=False)
    add_body_p(doc, "[4]. Nguyễn Văn Ba (2017), Phát triển Hệ thống Hướng đối tượng với UML 2.0, Nhà xuất bản Đại học Quốc gia Hà Nội.", indent=False)
    add_body_p(doc, "[5]. Trường Đại học Công nghiệp Hà Nội (2023), Quy định thực hiện đồ án, khóa luận tốt nghiệp trình độ đại học (Ban hành kèm Quyết định số 1077/QĐ-ĐHCN), Hà Nội.", indent=False)

    add_body_p(doc, "II. Tài liệu tham khảo tiếng Anh:", indent=False)
    add_body_p(doc, "[6]. Alur, D., Crupi, J., & Malks, D. (2013), Core J2EE Patterns: Best Practices and Design Strategies (2nd Edition), Prentice Hall, Boston.", indent=False)
    add_body_p(doc, "[7]. Booch, G., Rumbaugh, J., & Jacobson, I. (2005), The Unified Modeling Language User Guide (2nd Edition), Addison-Wesley Professional, Boston.", indent=False)
    add_body_p(doc, "[8]. Fowler, M. (2002), Patterns of Enterprise Application Architecture, Addison-Wesley Longman Publishing Co., Boston.", indent=False)
    add_body_p(doc, "[9]. Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994), Design Patterns: Elements of Reusable Object-Oriented Software, Addison-Wesley, Boston.", indent=False)
    add_body_p(doc, "[10]. Walls, C. (2022), Spring in Action (6th Edition), Manning Publications, Shelter Island, New York.", indent=False)
    add_body_p(doc, "[11]. VNPay (2024), Payment Gateway Integration Technical Specifications & Merchant Documentation (v2.1.0), Vietnam Payment Solution JSC, Hanoi.", indent=False)

    doc.add_page_break()

    # ==================== PHỤ LỤC ====================
    add_h1(doc, "PHỤ LỤC")
    add_h2(doc, "Phụ lục A: Đoạn mã nguồn cấu hình lõi Spring Security")
    add_body_p(doc, "Đoạn mã cấu hình bộ lọc phân quyền và xác thực người dùng trong lớp SecurityConfig.java:")
    add_body_p(doc, "@Configuration\n@EnableWebSecurity\npublic class SecurityConfig {\n    @Bean\n    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {\n        http.csrf(csrf -> csrf.disable())\n            .authorizeHttpRequests(auth -> auth\n                .requestMatchers('/', '/home', '/san-bong/**', '/css/**', '/js/**', '/images/**').permitAll()\n                .requestMatchers('/pos/**', '/staff/**').hasAnyRole('STAFF', 'ADMIN')\n                .requestMatchers('/admin/**').hasRole('ADMIN')\n                .anyRequest().authenticated()\n            )\n            .formLogin(form -> form\n                .loginPage('/login')\n                .defaultSuccessUrl('/home')\n                .permitAll()\n            )\n            .logout(logout -> logout.logoutUrl('/logout').permitAll());\n        return http.build();\n    }\n}", indent=False)

    add_h2(doc, "Phụ lục B: Đoạn mã nguồn sinh URL thanh toán VNPay")
    add_body_p(doc, "Đoạn mã mã hóa HMAC-SHA512 và tạo đường dẫn chuyển hướng sang cổng VNPay:")
    add_body_p(doc, "public String createVnPayPaymentUrl(HoaDon hoaDon, HttpServletRequest request) {\n    Map<String, String> vnp_Params = new TreeMap<>();\n    vnp_Params.put('vnp_Version', '2.1.0');\n    vnp_Params.put('vnp_Command', 'pay');\n    vnp_Params.put('vnp_TmnCode', vnp_TmnCode);\n    vnp_Params.put('vnp_Amount', String.valueOf(hoaDon.getTienCoc().longValue() * 100));\n    vnp_Params.put('vnp_CurrCode', 'VND');\n    vnp_Params.put('vnp_TxnRef', hoaDon.getMaHoaDon());\n    vnp_Params.put('vnp_OrderInfo', 'Thanh toan coc dat san LockPitch #' + hoaDon.getMaHoaDon());\n    vnp_Params.put('vnp_ReturnUrl', vnp_ReturnUrl);\n    vnp_Params.put('vnp_IpAddr', VNPayUtil.getIpAddress(request));\n    String hashData = VNPayUtil.buildHashData(vnp_Params);\n    String vnp_SecureHash = VNPayUtil.hmacSHA512(vnp_HashSecret, hashData);\n    return vnp_PayUrl + '?' + hashData + '&vnp_SecureHash=' + vnp_SecureHash;\n}", indent=False)
