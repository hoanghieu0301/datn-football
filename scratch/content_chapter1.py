import docx
from docx.shared import Inches, Pt
from docx_utils import add_h1, add_h2, add_h3, add_h4, add_body_p, add_bullet, add_figure, add_styled_table

def build_chapter1(doc, img_dir="scratch/generated_diagrams"):
    add_h1(doc, "CHƯƠNG 1: KHẢO SÁT VÀ CƠ SỞ LÝ THUYẾT HỆ THỐNG")

    # 1.1
    add_h2(doc, "1.1 Lý do chọn đề tài và tính cấp thiết")
    
    add_h3(doc, "1.1.1 Bối cảnh chuyển đổi số trong lĩnh vực thể thao phong trào")
    add_body_p(doc, "Cùng với tiến trình công nghiệp hóa, hiện đại hóa và hội nhập quốc tế sâu rộng của đất nước, đời sống vật chất và tinh thần của người dân Việt Nam ngày càng được cải thiện và nâng cao. Nhu cầu rèn luyện sức khỏe, giao lưu gắn kết cộng đồng thông qua các bộ môn thể thao phong trào – đặc biệt là bóng đá cỏ nhân tạo mini (sân 7 người, sân 5 người) và cầu lông – đang phát triển với tốc độ hết sức mạnh mẽ tại các thành phố lớn như Thủ đô Hà Nội. Hàng ngàn đội bóng phong trào của các cơ quan, doanh nghiệp, trường học và các hội nhóm thanh niên được thành lập, tạo ra nhu cầu thuê sân bãi thi đấu vô cùng sôi động mỗi ngày.")
    add_body_p(doc, "Đồng thời, định hướng chuyển đổi số quốc gia giai đoạn đến năm 2025, định hướng đến năm 2030 đã và đang mở ra làn sóng ứng dụng công nghệ thông tin vào mọi lĩnh vực của đời sống kinh tế – xã hội. Người tiêu dùng hiện đại, đặc biệt là thế hệ trẻ sinh viên và nhân viên văn phòng, đã hình thành thói quen mạnh mẽ trong việc tra cứu dịch vụ, đặt chỗ trực tuyến và thanh toán không dùng tiền mặt (thông qua mã VietQR, thẻ ngân hàng, ví điện tử). Việc ứng dụng công nghệ số vào công tác vận hành, quản lý cơ sở thể thao là một xu thế tất yếu nhằm tối ưu hóa chi phí, nâng cao trải nghiệm người chơi và gia tăng hiệu quả kinh tế.")

    add_h3(doc, "1.1.2 Thực trạng quản lý và đặt sân thể thao hiện nay")
    add_body_p(doc, "Qua khảo sát thực tế tại các cụm sân bóng đá cỏ nhân tạo trên địa bàn các quận Cầu Giấy, Nam Từ Liêm, Thanh Xuân, Bắc Từ Liêm thuộc thành phố Hà Nội, phần lớn các cơ sở kinh doanh sân bãi thể thao hiện nay vẫn đang vận hành theo mô hình thủ công hoặc bán thủ công truyền thống:")
    add_bullet(doc, "Quá trình tiếp nhận lịch đặt sân chủ yếu dựa vào các kênh liên lạc rời rạc như gọi điện thoại trực tiếp, nhắn tin qua Zalo cá nhân hoặc khách hàng đến đăng ký tại quầy lễ tân.", "Phương thức tiếp nhận lịch đặt: ");
    add_bullet(doc, "Chủ sân hoặc người quản lý ghi chép thông tin ca sân, tên khách hàng và số điện thoại vào sổ tay bằng bút mực, hoặc lập các bảng tính Microsoft Excel đơn giản trên máy tính cá nhân.", "Công cụ theo dõi lịch thi đấu: ");
    add_bullet(doc, "Các giao dịch đặt cọc giữ chỗ và thanh toán tiền sân chủ yếu thực hiện bằng tiền mặt tại quầy thu ngân, hoặc chuyển khoản ngân hàng thủ công rồi chụp màn hình gửi qua Zalo để nhân viên đối soát.", "Phương thức thanh toán và kiểm toán: ");
    add_bullet(doc, "Quản lý các dịch vụ đi kèm như nước giải khát, đá lạnh, cho thuê áo lưới thi đấu, bóng thi đấu và dịch vụ trọng tài được ghi nhận rời rạc trên giấy biên nhận, rất dễ xảy ra thất thoát khi giao ca giữa các nhân viên trực sân.", "Quản lý dịch vụ phụ trợ: ");

    add_h3(doc, "1.1.3 Phân tích các vấn đề tồn tại trong phương thức truyền thống")
    add_body_p(doc, "Phương thức vận hành thủ công nói trên đang bộc lộ những bất cập và hạn chế nghiêm trọng, gây ảnh hưởng tiêu cực đến cả người chơi lẫn chủ đầu tư sân bóng:")
    add_bullet(doc, "Khách hàng không thể biết trước sân bóng còn trống những khung giờ (ca) nào nếu không gọi điện hoặc nhắn tin hỏi chủ sân. Vào các khung giờ cao điểm (\"giờ vàng\" từ 17h30 đến 20h30 các ngày trong tuần), khách hàng thường phải liên hệ nhiều cụm sân khác nhau, tốn nhiều thời gian và công sức chờ đợi phản hồi.", "Thiếu tính minh bạch và tức thời về thông tin lịch trống: ");
    add_bullet(doc, "Do quản lý bằng sổ sách giấy và nhiều nhân viên cùng tiếp nhận cuộc gọi, tình trạng ghi đè, ghi nhầm ca hoặc quên cập nhật lịch đặt cọc diễn ra khá phổ biến. Điều này dẫn đến sự cố hai đội bóng cùng đến nhận một sân tại một thời điểm, gây bức xúc lớn cho khách hàng và làm suy giảm nghiêm trọng uy tín của cụm sân.", "Rủi ro trùng lịch (Double Booking) và hủy lịch đột ngột: ");
    add_bullet(doc, "Tình trạng khách đặt sân qua điện thoại nhưng không đến (bùng sân) khiến cụm sân bị trống giờ vàng, không kịp cho đội khác thuê, gây thiệt hại doanh thu trực tiếp. Trong khi đó, việc yêu cầu khách chuyển khoản cọc qua tin nhắn riêng lẻ lại khiến người chơi e ngại về mức độ tin cậy và mất thời gian chụp ảnh sao kê đối chiếu.", "Thất thoát doanh thu và bài toán đặt cọc thiếu an toàn: ");
    add_bullet(doc, "Nhân viên trực sân thay đổi theo ca, việc bàn giao tiền mặt quầy thu ngân, đối chiếu tồn kho nước ngọt, áo lưới cho thuê vào cuối ngày rất phức tạp, dễ xảy ra nhầm lẫn, gian lận hoặc thiếu hụt tiền két mà chủ sân không có công cụ giám sát kiểm toán minh bạch.", "Khó khăn trong kiểm soát tài chính và chống thất thoát nội bộ: ");

    # 1.2
    add_h2(doc, "1.2 Khảo sát sơ bộ hiện trạng")
    
    add_h3(doc, "1.2.1 Mục tiêu khảo sát")
    add_body_p(doc, "Công tác khảo sát sơ bộ nhằm thu thập dữ liệu thực chứng đa chiều, làm cơ sở khoa học để xác định chính xác các bài toán nghiệp vụ cần giải quyết:")
    add_bullet(doc, "Nắm bắt thói quen, hành vi, nhu cầu và những rào cản, phiền toái lớn nhất của người chơi thể thao phong trào khi tìm kiếm và đặt lịch sân bóng.", "Về phía người chơi (Khách hàng): ");
    add_bullet(doc, "Tìm hiểu chi tiết quy trình tiếp nhận lịch, xếp ca, quản lý dịch vụ phụ trợ, thu tiền, tính phụ phí và nhu cầu ứng dụng phần mềm quản lý điểm bán hàng (POS) của chủ cơ sở và nhân viên trực sân.", "Về phía đơn vị vận hành cụm sân (Chủ sân & Thu ngân): ");
    add_bullet(doc, "Đánh giá ưu nhược điểm của các giải pháp đặt sân hiện có trên thị trường để định hình các tính năng khác biệt và tối ưu cho hệ thống LockPitch.", "Về phía thị trường giải pháp công nghệ: ");

    add_h3(doc, "1.2.2 Phương pháp khảo sát")
    add_body_p(doc, "Để đảm bảo tính khách quan và độ tin cậy của số liệu, đề tài đã phối hợp triển khai 3 phương pháp khảo sát khoa học sau:")
    add_body_p(doc, "Tiến hành tiếp xúc, trao đổi trực tiếp và phỏng vấn sâu với các bên liên quan bao gồm: chủ đầu tư cụm sân, nhân viên quản lý điều phối ca, nhân viên thu ngân tại quầy và đội trưởng các đội bóng phong trào.", bold_prefix="a) Phương pháp phỏng vấn trực tiếp: ");

    # Bang 1.1: Ke hoach phong van
    pv_headers = ["STT", "Đối tượng phỏng vấn", "Địa điểm thực hiện", "Thời gian", "Nội dung trọng tâm"]
    pv_rows = [
        ["1", "Anh Lê Văn Hùng (Chủ cụm sân Mỹ Đình Star)", "Văn phòng quản lý sân Mỹ Đình Star", "14h00, 05/02/2026", "Quy trình kinh doanh, khó khăn trong quản lý doanh thu, chính sách cọc và quản lý giá ca theo giờ vàng."],
        ["2", "Chị Nguyễn Thị Mai (Thu ngân ca tối)", "Quầy lễ tân sân Cầu Giấy Arena", "17h30, 06/02/2026", "Thao tác bàn giao ca, ghi nhận phụ phí nước uống, áo lưới và kiểm đếm tiền mặt cuối ca trực."],
        ["3", "Anh Trần Đức Trọng (Đội trưởng FC HaUI)", "Nhà thi đấu ĐH Công nghiệp Hà Nội", "19h00, 07/02/2026", "Thói quen tìm sân, mức độ sẵn sàng thanh toán cọc trực tuyến, mong muốn xem slot trống theo thời gian thực."]
    ]
    add_styled_table(doc, "Bảng 1.1 Kế hoạch phỏng vấn thu thập yêu cầu", pv_headers, pv_rows, [0.6, 2.0, 1.8, 1.4, 2.5])

    # Bang 1.2: Phieu phong van
    pv_form_headers = ["Câu hỏi phỏng vấn", "Ghi nhận phản hồi thực tế từ các bên liên quan"]
    pv_form_rows = [
        ["1. Anh/Chị quản lý lịch đặt sân bằng phương thức nào?", "Chủ yếu ghi vào cuốn sổ bìa cứng để ở quầy thu ngân. Khi có khách gọi điện thoại hoặc nhắn tin Zalo thì mở sổ ra xem có trùng không rồi ghi tên vào."],
        ["2. Tần suất xảy ra sự cố trùng ca hoặc bùng sân là bao nhiêu?", "Mỗi tuần trung bình xảy ra 1 đến 2 vụ việc khách đặt miệng nhưng đến giờ không tới, gây trống sân giờ vàng và thiệt hại khoảng 800.000đ - 1.200.000đ/tuần."],
        ["3. Khó khăn lớn nhất trong việc thu tiền cọc trước là gì?", "Khách e ngại chuyển khoản qua số tài khoản cá nhân vì sợ bị lừa đảo. Mỗi lần chuyển khoản nhân viên phải kiểm tra app ngân hàng rồi chụp màn hình gửi lại, rất mất thời gian."],
        ["4. Mong muốn lớn nhất đối với một phần mềm quản lý sân?", "Có màn hình cảm ứng POS tại quầy trực quan, khách đặt online thì hệ thống tự khóa ca trên POS để nhân viên không bán đè, tích hợp thanh toán mã QR chuẩn VietQR tự động khớp hóa đơn."]
    ]
    add_styled_table(doc, "Bảng 1.2 Phiếu phỏng vấn khảo sát người vận hành sân bóng", pv_form_headers, pv_form_rows, [2.5, 5.0])

    add_body_p(doc, "Xây dựng bảng câu hỏi khảo sát cấu trúc gồm 10 câu hỏi trắc nghiệm và thang đo mức độ hài lòng, phát trực tiếp cho 150 người chơi bóng đá phong trào và quản trị viên tại các cụm sân trên địa bàn Hà Nội.", bold_prefix="b) Phương pháp điều tra bảng hỏi (Questionnaire Survey): ");
    
    # Hinh 1.1: Phieu dieu tra
    add_figure(doc, f"{img_dir}/Hinh_1_1_Phieu_dieu_tra.png", "Hình 1.1 Phiếu điều tra khảo sát nhu cầu đặt lịch sân thể thao", 5.2)

    add_body_p(doc, "Trực tiếp có mặt tại quầy lễ tân các cụm sân trong các khung giờ cao điểm (17h00 - 21h30) để quan sát thao tác nhận khách, kiểm tra thẻ đặt sân, tính tiền dịch vụ đồ uống và xử lý các tình huống phát sinh ngoài thực địa.", bold_prefix="c) Phương pháp quan sát thực địa (Field Observation): ");

    add_h3(doc, "1.2.3 Đối tượng khảo sát và kết quả sơ bộ")
    add_body_p(doc, "Tổng hợp số liệu từ 150 phiếu khảo sát người chơi và 20 cơ sở vận hành sân bãi thể thao cho kết quả sơ bộ nổi bật:")
    add_bullet(doc, "Có tới 82.7% người chơi bóng đá phong trào thừa nhận từng gặp khó khăn khi tìm kiếm sân trống vào các khung giờ vàng từ 17h30 đến 20h30.", "Về hành vi người chơi: ");
    add_bullet(doc, "Có 76.4% người được hỏi sẵn sàng thanh toán đặt cọc trước từ 30% - 50% tiền sân qua cổng thanh toán số an toàn nếu hệ thống xác nhận lịch giữ chỗ ngay lập tức và cấp vé điện tử có mã QR.", "Về thái độ đối với thanh toán trực tuyến: ");
    add_bullet(doc, "Có 85.0% cơ sở kinh doanh sân bóng mong muốn sở hữu một phần mềm kết hợp giữa cổng đặt online và màn hình thu ngân POS tại quầy để quản lý tập trung toàn diện.", "Về nhu cầu của các chủ sân: ");

    # Bang 1.3: So sanh phuong thuc
    cmp_headers = ["Tiêu chí đánh giá", "Phương thức truyền thống (Sổ tay / Zalo)", "Hệ thống số hóa LockPitch"]
    cmp_rows = [
        ["Thời gian tìm và xác nhận sân", "15 - 45 phút (Gặp nhiều cuộc gọi nhỡ, chờ Zalo)", "Dưới 60 giây (Xem trực quan slot trống và đặt ngay)"],
        ["Nguy cơ trùng ca (Double booking)", "Rất cao (Do ghi chép chồng chéo giữa các nhân viên)", "Triệt tiêu 100% (Cơ chế Concurrency Locking tự động)"],
        ["Thủ tục đặt cọc giữ sân", "Chuyển khoản thủ công, đối soát sao kê ngân hàng", "Tự động hóa 100% qua cổng VNPay / mã VietQR"],
        ["Quản lý dịch vụ & phụ phí", "Ghi rời rạc trên giấy, dễ thất thoát tiền mặt", "Tích hợp trực tiếp trên hóa đơn điện tử POS"],
        ["Báo cáo doanh thu & tài chính", "Cộng sổ thủ công cuối tuần, dễ sai lệch số liệu", "Báo cáo thời gian thực, xuất file Excel chuẩn Apache POI"]
    ]
    add_styled_table(doc, "Bảng 1.3 Bảng so sánh phương thức đặt sân truyền thống và hệ thống LockPitch", cmp_headers, cmp_rows, [2.0, 2.7, 2.8])

    # 1.3
    add_h2(doc, "1.3 Khảo sát chi tiết và yêu cầu hệ thống")
    
    add_h3(doc, "1.3.1 Quy trình hoạt động và luồng nghiệp vụ hệ thống")
    add_body_p(doc, "Dựa trên kết quả khảo sát thực tế, luồng nghiệp vụ hoạt động tổng thể của hệ thống LockPitch được thiết kế bao gồm một chu trình khép kín kết nối chặt chẽ giữa Khách hàng trực tuyến, Nhân viên quầy thu ngân (POS) và Quản trị viên cơ sở:")
    
    # Hinh 1.2: Quy trinh nghiep vu
    add_figure(doc, f"{img_dir}/Hinh_1_2_Quy_trinh_nghiep_vu.png", "Hình 1.2 Quy trình nghiệp vụ hoạt động tổng thể hệ thống LockPitch", 5.8)

    add_body_p(doc, "Chu trình nghiệp vụ diễn ra qua các bước chính sau:")
    add_bullet(doc, "Khách hàng truy cập website LockPitch, tìm kiếm cụm sân theo quận huyện, loại sân hoặc khoảng cách địa lý gần nhất. Hệ thống hiển thị ma trận trạng thái ca sân của ngày được chọn.", "Bước 1 - Tìm kiếm & Xem ca sân: ");
    add_bullet(doc, "Khách hàng nhấn chọn ca sân còn trống (màu xanh), lựa chọn các dịch vụ phụ trợ đi kèm (nước uống, thuê áo lưới) và nhập mã phiếu giảm giá (Voucher) nếu có. Hệ thống tính toán tổng tiền và số tiền cọc tối thiểu cần thanh toán.", "Bước 2 - Chọn ca & Dịch vụ: ");
    add_bullet(doc, "Hệ thống tạm khóa ca sân trong 10 phút, chuyển hướng khách hàng sang cổng thanh toán bảo mật VNPay. Khách hàng quét mã VietQR hoặc nhập thông tin ngân hàng để thanh toán.", "Bước 3 - Thanh toán cọc trực tuyến: ");
    add_bullet(doc, "Sau khi nhận tín hiệu IPN xác nhận giao dịch thành công từ máy chủ VNPay, LockPitch cập nhật trạng thái đơn đặt sang ĐÃ XÁC NHẬN, chuyển ca sân sang trạng thái ĐÃ ĐẶT, sinh mã vé điện tử QR Code và tự động gửi email thông báo kèm hóa đơn điện tử cho khách hàng.", "Bước 4 - Cấp vé điện tử & Khóa ca: ");
    add_bullet(doc, "Khi khách hàng đến sân thi đấu, nhân viên tại quầy POS sử dụng camera quét mã QR trên vé của khách để kiểm tra tính hợp lệ và xác nhận nhận sân.", "Bước 5 - Check-in nhận sân tại quầy POS: ");
    add_bullet(doc, "Kết thúc trận đấu, nhân viên thu ngân mở hóa đơn trên màn hình POS, bổ sung các khoản phụ phí phát sinh (nước uống uống thêm, quá giờ thi đấu), tính số tiền còn lại sau khi đã trừ tiền cọc online, nhận thanh toán tiền mặt/chuyển khoản và in hóa đơn giao khách.", "Bước 6 - Quyết toán kết thúc ca & In hóa đơn: ");
    add_bullet(doc, "Khách hàng có thể viết đánh giá, chấm điểm sao (1 - 5 sao) và nhận xét chất lượng mặt cỏ, dịch vụ của cụm sân. Toàn bộ doanh thu và lịch sử đơn hàng được tự động tổng hợp vào báo cáo tài chính của hệ thống.", "Bước 7 - Đánh giá & Cập nhật báo cáo: ");

    add_h3(doc, "1.3.2 Các yêu cầu chức năng của hệ thống")
    add_body_p(doc, "Hệ thống LockPitch được thiết kế phục vụ 3 nhóm tác nhân (Actors) chính với các yêu cầu chức năng cụ thể:")
    
    add_h4(doc, "a) Yêu cầu chức năng phân hệ Khách hàng (Client Portal)")
    add_bullet(doc, "Đăng ký, đăng nhập tài khoản bằng email, mật khẩu; chức năng quên mật khẩu và đặt lại mật khẩu qua mã OTP gửi về email; quản lý thông tin hồ sơ cá nhân và sổ địa chỉ.", "Quản lý tài khoản: ");
    add_bullet(doc, "Tìm kiếm cụm sân theo tên, theo quận huyện, theo loại sân (sân 5, 7, 11 người); tính toán khoảng cách từ vị trí người dùng đến cụm sân; xem hình ảnh, vị trí bản đồ, mô tả tiện ích và điểm đánh giá sao.", "Tra cứu và tìm kiếm sân: ");
    add_bullet(doc, "Xem trực quan sơ đồ ca sân trống theo ngày thi đấu; chọn ca sân, chọn dịch vụ đi kèm; áp dụng mã phiếu giảm giá (Voucher); thanh toán đặt cọc an toàn qua cổng VNPay.", "Đặt lịch sân trực tuyến: ");
    add_bullet(doc, "Xem danh sách các đơn đã đặt, xem chi tiết vé điện tử kèm mã QR Code để check-in tại quầy; hủy lịch đặt theo chính sách thời gian quy định.", "Quản lý vé và lịch sử đặt sân: ");
    add_bullet(doc, "Viết nhận xét, đánh giá chấm điểm chất lượng sân bóng sau khi đã hoàn thành buổi đá bóng.", "Đánh giá và phản hồi: ");

    add_h4(doc, "b) Yêu cầu chức năng phân hệ Nhân viên quầy thu ngân (Staff POS)")
    add_bullet(doc, "Giao diện bàn làm việc trực quan hiển thị ma trận trạng thái các sân con theo thời gian thực (Trống, Đã đặt, Đang thi đấu); hỗ trợ đặt lịch trực tiếp cho khách vãng lai đến tại quầy.", "Bàn làm việc POS: ");
    add_bullet(doc, "Quét mã QR trên vé điện tử của khách hàng để nhận diện đơn đặt và xác nhận nhận sân thi đấu.", "Tiếp nhận và Check-in khách: ");
    add_bullet(doc, "Ghi nhận thêm các dịch vụ phát sinh (nước ngọt, thuê áo tập, bóng thi đấu); tính phụ phí sử dụng đèn chiếu sáng hoặc thi đấu quá giờ.", "Quản lý dịch vụ & Phụ phí: ");
    add_bullet(doc, "Quyết toán hóa đơn, hỗ trợ phương thức thu tiền mặt hoặc sinh mã VietQR động tại quầy; in hóa đơn nhiệt bàn giao khách hàng.", "Thanh toán & In hóa đơn: ");

    add_h4(doc, "c) Yêu cầu chức năng phân hệ Quản trị viên (Admin Portal)")
    add_bullet(doc, "Xem các biểu đồ phân tích doanh thu theo ngày, tuần, tháng, quý; thống kê tỷ lệ lấp đầy ca sân, bộ môn thể thao và dịch vụ bán chạy nhất.", "Bảng điều khiển tổng quan (Dashboard): ");
    add_bullet(doc, "Thêm mới, sửa đổi, cập nhật thông tin cụm sân (Venue), loại sân (Loại 5, 7, 11), sân bóng con (SanBong); cấu hình giờ mở/đóng cửa và tải ảnh lên Cloudinary.", "Quản lý cơ sở sân bãi: ");
    add_bullet(doc, "Định nghĩa danh mục ca (Ca sáng, chiều, tối); thiết lập ma trận bảng giá ca sân (SanCa) linh hoạt theo từng ngày trong tuần và ngày lễ.", "Quản lý ca sân và bảng giá: ");
    add_bullet(doc, "Tạo các chương trình khuyến mại, thiết lập mã voucher, mức giảm (theo % hoặc số tiền cố định), số lượng phát hành và thời hạn hiệu lực.", "Quản lý phiếu giảm giá Voucher: ");
    add_bullet(doc, "Tạo tài khoản nhân viên, phân quyền chức vụ (ROLE_ADMIN, ROLE_STAFF, ROLE_USER); khóa/mở tài khoản vi phạm.", "Quản lý nhân sự và phân quyền: ");
    add_bullet(doc, "Tổng hợp dữ liệu kinh doanh, kết xuất toàn bộ báo cáo doanh thu ra định dạng Microsoft Excel (.xlsx) thông qua thư viện Apache POI.", "Kết xuất báo cáo Excel: ");

    add_h3(doc, "1.3.3 Các yêu cầu phi chức năng của hệ thống")
    add_body_p(doc, "Để đảm bảo hệ thống vận hành tin cậy, an toàn và chuyên nghiệp, các chỉ tiêu phi chức năng được đặt ra như sau:")
    add_bullet(doc, "Thời gian phản hồi trung bình cho các tác vụ tra cứu danh sách sân và xem trạng thái ca sân không vượt quá 500ms; thời gian xử lý giao dịch thanh toán đặt cọc dưới 2 giây trong điều kiện tải bình thường.", "Hiệu năng và tốc độ xử lý: ");
    add_bullet(doc, "Toàn bộ mật khẩu người dùng được mã hóa một chiều an toàn bằng thuật toán BCrypt với độ dài muối (salt) 12 vòng; phiên đăng nhập được xác thực qua cơ chế JWT (JSON Web Token) lưu trữ an toàn trong HttpOnly Cookie để chống tấn công XSS; bảo vệ toàn diện chống CSRF, SQL Injection và Clickjacking.", "An toàn và bảo mật thông tin: ");
    add_bullet(doc, "Giao diện người dùng được thiết kế chuẩn Responsive tương thích linh hoạt trên mọi kích thước màn hình thiết bị (Máy tính để bàn, Laptop, Máy tính bảng, Điện thoại thông minh).", "Tính khả dụng và tương thích giao diện: ");
    add_bullet(doc, "Áp dụng cơ chế khóa mức bản ghi (Pessimistic / Optimistic Locking) trong tầng CSDL MySQL để triệt tiêu hoàn toàn bài toán xung đột tranh chấp slot (Race Condition) khi có nhiều khách hàng cùng nhấn đặt một ca sân tại một thời điểm.", "Tính toàn vẹn dữ liệu và xử lý đồng thời: ");

    # 1.4
    add_h2(doc, "1.4 Cơ sở lý thuyết và công nghệ sử dụng")
    
    add_h3(doc, "1.4.1 Tổng quan kiến trúc hệ thống phân tầng (Layered Architecture)")
    add_body_p(doc, "Hệ thống LockPitch được thiết kế tuân theo mẫu kiến trúc phân tầng kinh điển (Layered Architecture), bảo đảm nguyên lý đơn trách nhiệm (Single Responsibility Principle) và tính độc lập lỏng lẻo (Loose Coupling) giữa các thành phần:")

    # Hinh 1.3: Kien truc tong the
    add_figure(doc, f"{img_dir}/Hinh_1_3_Kien_truc_tong_the.png", "Hình 1.3 Kiến trúc hệ thống phân tầng (Layered Architecture)", 5.8)

    add_body_p(doc, "Cấu trúc phân tầng gồm 4 lớp rõ rệt:")
    add_bullet(doc, "Xây dựng bằng công nghệ Thymeleaf kết hợp Bootstrap 5 và JavaScript ES6. Tầng này chịu trách nhiệm hiển thị giao diện, tiếp nhận tương tác người dùng và gửi yêu cầu HTTP đến máy chủ.", "1. Presentation Tier (Tầng hiển thị): ");
    add_bullet(doc, "Bao gồm các Spring MVC Controllers (@Controller, @RestController) và bộ lọc bảo mật Spring Security JWT. Tầng này thực hiện định tuyến URL, kiểm tra quyền truy cập và phân phối dữ liệu cho giao diện.", "2. Web & Security Controller Tier (Tầng điều khiển): ");
    add_bullet(doc, "Nơi hiện thực hóa toàn bộ logic nghiệp vụ (Business Logic) phức tạp như thuật toán tính giá ca, kiểm tra xung đột slot trống, tạo đơn đặt, ký chữ ký số VNPay và điều phối tiến trình bất đồng bộ gửi email.", "3. Business Service Tier (Tầng nghiệp vụ): ");
    add_bullet(doc, "Bao gồm các Spring Data JPA Repositories giao tiếp trực tiếp với hệ quản trị CSDL MySQL 8.0, cùng các adapter tích hợp với dịch vụ ngoại vi đám mây (VNPay Gateway, Cloudinary Media CDN, SMTP Email Server).", "4. Data Access & External Integration Tier (Tầng truy xuất CSDL & Tích hợp): ");

    add_h3(doc, "1.4.2 Nền tảng Backend: Java 17 và Spring Boot 3")
    add_body_p(doc, "Hệ thống lựa chọn Java 17 LTS – phiên bản hỗ trợ dài hạn của ngôn ngữ lập trình hướng đối tượng phổ biến nhất thế giới – kết hợp với framework Spring Boot 3.2 làm xương sống phía máy chủ:")
    add_bullet(doc, "Cung cấp hiệu năng vượt trội, bộ thu gom rác tối ưu (ZGC), kiểu dữ liệu Record bất biến giúp biểu diễn DTO ngắn gọn, an toàn bộ nhớ và hệ sinh thái thư viện mã nguồn mở phong phú bậc nhất.", "Ưu thế của Java 17 LTS: ");
    add_bullet(doc, "Tự động cấu hình thông minh (Auto-configuration), tích hợp sẵn máy chủ web nhúng Apache Tomcat hiệu năng cao, cơ chế quản lý vòng đời Bean qua Dependency Injection (DI) và Inversion of Control (IoC), loại bỏ hoàn toàn các tệp cấu hình XML rườm rà.", "Ưu thế của Spring Boot 3: ");

    # Hinh 1.4: Mo hinh Spring MVC
    add_figure(doc, f"{img_dir}/Hinh_1_4_Mo_hinh_Spring_MVC.png", "Hình 1.4 Mô hình xử lý luồng trong kiến trúc Spring Boot MVC", 5.8)

    add_h3(doc, "1.4.3 Hệ quản trị cơ sở dữ liệu MySQL 8.0 & Spring Data JPA")
    add_body_p(doc, "MySQL 8.0 là hệ quản trị cơ sở dữ liệu quan hệ mã nguồn mở mạnh mẽ, sử dụng công cụ lưu trữ InnoDB hỗ trợ đầy đủ các tính chất ACID (Atomicity, Consistency, Isolation, Durability) của giao dịch tài chính. Hệ thống LockPitch tận dụng triệt để các tính năng nâng cao của MySQL 8.0 như biểu thức bảng chung (CTE), hàm phân tích cửa sổ (Window Functions) và chỉ mục tổng hợp (Composite Indexes) trên bộ ba trường (san_bong_id, ngay_dat, gio_bat_dau) nhằm đảm bảo tốc độ truy vấn kiểm tra ca trống dưới 50ms.")
    add_body_p(doc, "Tầng Spring Data JPA / Hibernate đóng vai trò cầu nối ORM hiện đại, tự động ánh xạ giữa các thực thể Java (@Entity) và các bảng CSDL quan hệ. Kỹ thuật nạp dữ liệu chủ động (Eager Fetching) bằng JPQL JOIN FETCH hoặc chú thích @EntityGraph được áp dụng triệt để nhằm giải quyết dứt điểm vấn đề kinh điển N+1 Select queries, tối ưu hóa băng thông truyền dữ liệu.")

    add_h3(doc, "1.4.4 Công nghệ giao diện người dùng: Thymeleaf & Bootstrap 5")
    add_body_p(doc, "Thay vì xây dựng ứng dụng SPA (Single Page Application) phức tạp, LockPitch lựa chọn Thymeleaf làm công cụ tạo khuôn mẫu HTML phía máy chủ (Server-Side Rendering - SSR) kết hợp với framework giao diện Bootstrap 5.3:")
    add_bullet(doc, "Cung cấp cú pháp Natural Templating độc đáo, cho phép các tệp mẫu HTML hiển thị tĩnh bình thường trong trình duyệt thiết kế và hoạt động động mượt mà khi nạp dữ liệu từ Spring Model.", "Thymeleaf SSR: ");
    add_bullet(doc, "Hệ thống lưới linh hoạt Grid System 12 cột dựa trên Flexbox, bộ sưu tập thành phần giao diện chuẩn phong phú (Navbar, Cards, Modals, Badges, Tables, Forms) bảo đảm khả năng hiển thị đồng nhất trên mọi thiết bị.", "Bootstrap 5.3: ");
    add_bullet(doc, "Tại các phân hệ đòi hỏi tính tương tác tức thời cao như chọn ca trên ma trận sân bóng và bàn làm việc POS, hệ thống sử dụng JavaScript ES6+ kết hợp Fetch API để thực hiện các yêu cầu AJAX bất đồng bộ ngầm, cập nhật cục bộ DOM mà không cần tải lại toàn bộ trang web.", "Tương tác động AJAX: ");

    add_h3(doc, "1.4.5 Tích hợp cổng thanh toán trực tuyến VNPay")
    add_body_p(doc, "VNPay là cổng thanh toán điện tử hàng đầu tại Việt Nam, kết nối trực tiếp với hơn 40 ngân hàng thương mại lớn và các ví điện tử phổ biến. Để đảm bảo an toàn tuyệt đối cho các giao dịch đặt cọc giữ sân, LockPitch triển khai cơ chế xác thực chữ ký điện tử kép:")

    # Hinh 1.5: Quy trinh VNPay
    add_figure(doc, f"{img_dir}/Hinh_1_5_Quy_trinh_VNPay.png", "Hình 1.5 Quy trình xử lý thanh toán trực tuyến qua cổng VNPay", 5.8)

    add_body_p(doc, "Mỗi yêu cầu thanh toán được máy chủ LockPitch gom toàn bộ tham số nghiệp vụ (vnp_TxnRef, vnp_Amount, vnp_OrderInfo, vnp_ReturnUrl), sắp xếp theo thứ tự bảng chữ cái và mã hóa ký số bằng thuật toán băm HMAC SHA-512 với khóa bí mật bí mật (vnp_HashSecret). Khi người dùng hoàn tất quét mã QR tại ứng dụng ngân hàng, máy chủ VNPay tự động gửi thông báo IPN ngầm và phản hồi kết quả về URL chuyển hướng kèm mã băm chữ ký kiểm tra. LockPitch xác thực tính toàn vẹn của dữ liệu trước khi chính thức kích hoạt khóa ca sân và sinh vé điện tử.")

    add_h3(doc, "1.4.6 Lưu trữ Cloudinary, xuất báo cáo Apache POI và Spring Mail")
    add_body_p(doc, "Hệ thống tích hợp các dịch vụ và thư viện chuyên dụng nhằm gia tăng tính chuyên nghiệp và hiệu năng vận hành:")
    add_bullet(doc, "Dịch vụ đám mây chuyên nghiệp giúp quản lý, tối ưu kích thước và phân phối hình ảnh cụm sân, avatar người dùng qua mạng phân phối nội dung CDN toàn cầu, giảm tải bộ nhớ lưu trữ cho máy chủ ứng dụng.", "Dịch vụ lưu trữ Cloudinary CDN: ");
    add_bullet(doc, "Thư viện Java mã nguồn mở hàng đầu của Apache Software Foundation, sử dụng mô hình Streaming SXSSFWorkbook tối ưu bộ nhớ heap để kết xuất hàng ngàn dòng giao dịch hóa đơn ra tệp bảng tính Microsoft Excel (.xlsx) trong tích tắc.", "Thư viện Apache POI: ");
    add_bullet(doc, "Giao thức truyền thư điện tử SMTP kết hợp mô hình xử lý bất đồng bộ @Async của Spring Framework, tự động gửi thư xác nhận kèm hóa đơn vé điện tử và liên kết đặt lại mật khẩu an toàn mà không làm nghẽn tiến trình người dùng.", "Dịch vụ thông báo Spring Mail: ");

    # Bang 1.4: Tham so cau hinh
    ts_headers = ["Mã tham số", "Tên cấu hình nghiệp vụ", "Giá trị mặc định", "Diễn giải ý nghĩa nghiệp vụ"]
    ts_rows = [
        ["TIEN_COC_MIN", "Tỷ lệ đặt cọc tối thiểu", "50%", "Tỷ lệ % tiền sân khách hàng bắt buộc phải cọc online để giữ chỗ"],
        ["THOI_GIAN_HUY", "Thời hạn hủy sân tối đa", "12 giờ", "Thời gian khách được hủy đơn trước giờ bóng lăn để được hoàn cọc"],
        ["THOI_GIAN_KHOA_SLOT", "Thời gian giữ slot tạm", "10 phút", "Thời gian giữ tạm ca sân trong khi khách đang thanh toán trên VNPay"],
        ["TIEN_PHU_PHI_DEN", "Phụ phí chiếu sáng đèn đêm", "50.000 đ/ca", "Áp dụng tự động cho các ca thi đấu sau 18h00"],
        ["PHU_PHI_QUA_GIO", "Đơn giá phụ phí đá quá giờ", "3.000 đ/phút", "Nhân viên quầy thu ngân áp dụng khi hai đội thi đấu kéo dài quá giờ"]
    ]
    add_styled_table(doc, "Bảng 1.4 Danh sách các tham số cấu hình hệ thống", ts_headers, ts_rows, [1.5, 2.2, 1.3, 2.5])
    doc.add_page_break()
