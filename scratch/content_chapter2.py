import docx
from docx.shared import Inches, Pt
from docx_utils import add_h1, add_h2, add_h3, add_h4, add_body_p, add_bullet, add_figure, add_styled_table

def build_chapter2(doc, img_dir="scratch/generated_diagrams"):
    add_h1(doc, "CHƯƠNG 2: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG")

    # ==================== 2.1 BIỂU ĐỒ USE CASE ====================
    add_h2(doc, "2.1 Biểu đồ use case")
    add_body_p(doc, "Biểu đồ use case (Use Case Diagram) là công cụ mô hình hóa trực quan quan trọng trong giai đoạn phân tích hệ thống hướng đối tượng bằng UML. Biểu đồ này xác định rõ ranh giới hệ thống, các tác nhân bên ngoài tương tác với hệ thống và danh mục các ca sử dụng mà hệ thống cung cấp.")
    add_body_p(doc, "Hệ thống LockPitch bao gồm 3 nhóm tác nhân chính:")
    add_bullet(doc, "Khách hàng (Customer): Người chơi bóng đá hoặc đại diện đội bóng có nhu cầu tìm kiếm cụm sân, xem lịch trống, đặt sân trực tuyến, thanh toán cọc qua VNPay, theo dõi lịch sử vé đặt và viết nhận xét đánh giá.")
    add_bullet(doc, "Nhân viên trực sân / Thu ngân (Staff POS): Người làm việc trực tiếp tại quầy lễ tân các cụm sân, sử dụng giao diện bàn làm việc POS để tiếp nhận khách đến sân, check-in vé QR, ghi nhận dịch vụ đồ uống, giải quyết phụ phí và in hóa đơn thanh toán.")
    add_bullet(doc, "Quản trị viên hệ thống (Admin): Chủ đầu tư hoặc người quản lý vận hành toàn bộ hệ sinh thái sân bãi, có toàn quyền quản trị danh mục cơ sở, định nghĩa ca sân, cấu hình bảng giá, quản lý phiếu giảm giá, quản lý tài khoản nhân viên và theo dõi báo cáo doanh thu tài chính.")

    # Hinh 2.1: Usecase tong quan
    add_figure(doc, f"{img_dir}/Hinh_2_1_Usecase_tong_quan.png", "Hình 2.1 Biểu đồ Use Case tổng quát hệ thống LockPitch", 5.8)

    # ==================== 2.2 CÁC USE CASE CHÍNH ====================
    add_h2(doc, "2.2 Các use case chính")
    add_body_p(doc, "Trong hệ thống LockPitch, các ca sử dụng được phân nhóm rõ ràng theo quyền hạn và vai trò nghiệp vụ. Các use case cốt lõi bao gồm:")
    add_bullet(doc, "Đăng ký / Đăng nhập: Cho phép người dùng tạo tài khoản mới, xác thực đăng nhập qua chuẩn Spring Security và khôi phục mật khẩu.")
    add_bullet(doc, "Tìm kiếm và xem chi tiết sân: Cho phép khách hàng tra cứu cụm sân theo quận huyện, loại sân bóng hoặc khoảng cách địa lý.")
    add_bullet(doc, "Đặt lịch sân trực tuyến: Khách hàng lựa chọn ca sân còn trống trên ma trận trực quan thời gian thực, chọn dịch vụ nước uống, đồ thuê và áp dụng mã giảm giá.")
    add_bullet(doc, "Thanh toán trực tuyến VNPay: Kết nối cổng VNPay để thanh toán tiền đặt cọc giữ chỗ 50%, nhận vé điện tử kèm mã QR Code check-in tại quầy.")
    add_bullet(doc, "Đặt lịch tại quầy POS: Nhân viên trực sân sử dụng màn hình cảm ứng POS để bán hàng trực tiếp cho khách vãng lai, check-in vé đặt và tính phụ phí phát sinh.")

    add_h3(doc, "2.2.1 Các use case phần quản trị và quầy POS")
    add_body_p(doc, "Phân hệ quản trị và điều hành quầy POS tập trung các chức năng nghiệp vụ then chốt giúp tối ưu hóa công tác vận hành hàng ngày của cơ sở sân bóng:")

    # Hinh 2.2: Usecase quan tri
    add_figure(doc, f"{img_dir}/Hinh_2_2_Usecase_quan_tri.png", "Hình 2.2 Biểu đồ Use Case phân hệ Quản trị và điều hành POS", 5.8)

    add_h3(doc, "2.2.2 Phân rã một số use case nghiệp vụ phức tạp")
    add_body_p(doc, "Để làm rõ các bước xử lý nghiệp vụ sâu bên trong các ca sử dụng phức tạp, biểu đồ phân rã dưới đây minh họa chi tiết mối quan hệ bao hàm (<<include>>) và mở rộng (<<extend>>) giữa use case Đặt lịch sân bóng và các ca sử dụng thành phần:")

    # Hinh 2.3: Phan ra usecase
    add_figure(doc, f"{img_dir}/Hinh_2_3_Phan_ra_usecase_dat_san.png", "Hình 2.3 Biểu đồ phân rã Use Case Đặt sân và Thanh toán", 5.8)

    # ==================== 2.3 MÔ TẢ CHI TIẾT CÁC USE CASE ====================
    add_h2(doc, "2.3 Mô tả chi tiết các use case")
    add_body_p(doc, "Mô tả chi tiết use case là tài liệu diễn giải cụ thể từng bước tương tác giữa tác nhân và hệ thống, bao gồm tiền điều kiện, hậu điều kiện, luồng sự kiện chính và các luồng ngoại lệ. Dưới đây là mô tả chi tiết của 11 use case cốt lõi trong hệ thống LockPitch:")

    # 2.3.1
    add_h3(doc, "2.3.1 Mô tả use case Đặt lịch sân trực tuyến")
    add_body_p(doc, "Tên usecase: Đặt lịch sân trực tuyến")
    add_body_p(doc, "Mô tả vắn tắt: Usecase cho phép khách hàng tra cứu cụm sân, chọn ngày thi đấu, chọn ca sân còn trống trên ma trận lịch trực quan, chọn dịch vụ phụ trợ đi kèm, nhập mã giảm giá và tạo đơn đặt sân tạm thời.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Khách hàng truy cập trang chi tiết sân bóng và chọn ngày muốn đặt lịch.")
    add_body_p(doc, "2. Hệ thống tải dữ liệu ma trận ca sân từ bảng SAN_CA và hiển thị trạng thái các khung giờ (Trống / Đã đặt / Chờ duyệt).")
    add_body_p(doc, "3. Khách hàng nhấp chọn một ca sân còn trống và bấm nút 'Tiếp tục đặt sân'.")
    add_body_p(doc, "4. Hệ thống chuyển hướng sang màn hình xác nhận thông tin đơn đặt sân.")
    add_body_p(doc, "5. Khách hàng chọn thêm các dịch vụ phụ trợ như nước uống, thuê bóng thi đấu hoặc thuê áo pitch tập luyện.")
    add_body_p(doc, "6. Khách hàng nhập mã giảm giá Voucher (nếu có) và bấm 'Áp dụng'.")
    add_body_p(doc, "7. Hệ thống tính toán tổng tiền, số tiền cần đặt cọc 50% và tạo bản ghi hóa đơn ở trạng thái CHỜ THANH TOÁN.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "2a. Không có ca sân nào còn trống trong ngày đã chọn: Hệ thống thông báo cụm sân đã kín lịch vào ngày này và gợi ý khách hàng chọn ngày khác hoặc cụm sân lân cận.")
    add_body_p(doc, "6a. Mã voucher không hợp lệ hoặc đã hết hạn: Hệ thống hiển thị cảnh báo lỗi màu đỏ, giữ nguyên giá gốc của đơn đặt và cho phép khách hàng tiếp tục thao tác.")
    add_body_p(doc, "Tiền điều kiện: Khách hàng có kết nối mạng internet và truy cập website LockPitch.")
    add_body_p(doc, "Hậu điều kiện: Đơn đặt sân được tạo thành công với trạng thái CHỜ THANH TOÁN, giữ chỗ tạm thời trong vòng 15 phút.")

    # 2.3.2
    add_h3(doc, "2.3.2 Mô tả use case Thanh toán trực tuyến VNPay")
    add_body_p(doc, "Tên usecase: Thanh toán trực tuyến VNPay")
    add_body_p(doc, "Mô tả vắn tắt: Thực hiện giao dịch thanh toán trực tuyến tiền đặt cọc giữ chỗ 50% thông qua cổng thanh toán VNPay bằng mã VietQR hoặc thẻ ngân hàng nội địa / quốc tế.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Khách hàng chọn phương thức thanh toán 'Cổng VNPay' và bấm nút 'Thanh toán ngay'.")
    add_body_p(doc, "2. Máy chủ LockPitch thu thập các tham số đơn hàng, tạo chữ ký số HMAC SHA-512 và sinh URL thanh toán VNPay.")
    add_body_p(doc, "3. Trình duyệt chuyển hướng sang giao diện cổng thanh toán an toàn của VNPay.")
    add_body_p(doc, "4. Khách hàng mở ứng dụng ngân hàng quét mã VietQR và xác thực chuyển tiền.")
    add_body_p(doc, "5. Ngân hàng trừ tiền tài khoản thành công, máy chủ VNPay gửi tín hiệu IPN xác thực chữ ký về máy chủ LockPitch.")
    add_body_p(doc, "6. LockPitch cập nhật trạng thái đơn hàng sang ĐÃ THANH TOÁN, cấp vé điện tử kèm mã QR Code và hiển thị màn hình chúc mừng.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "4a. Khách hàng hủy giao dịch trên VNPay: Cổng VNPay trả về mã lỗi, LockPitch mở khóa ca sân và chuyển khách về trang giỏ hàng.")
    add_body_p(doc, "4b. Quá 15 phút không thanh toán: Hệ thống tự động giải phóng ca sân cho người khác đặt.")
    add_body_p(doc, "Tiền điều kiện: Khách hàng đã hoàn thành bước chọn ca sân và đơn hàng ở trạng thái CHỜ THANH TOÁN.")
    add_body_p(doc, "Hậu điều kiện: Đơn đặt sân được cập nhật trạng thái ĐÃ XÁC NHẬN, ca sân chuyển sang trạng thái ĐÃ ĐẶT, gửi vé điện tử QR Code qua email.")

    # 2.3.3
    add_h3(doc, "2.3.3 Mô tả use case Đặt lịch tại quầy POS")
    add_body_p(doc, "Tên usecase: Đặt lịch tại quầy POS")
    add_body_p(doc, "Mô tả vắn tắt: Hỗ trợ nhân viên trực sân tiếp nhận lịch đặt trực tiếp của khách vãng lai, bán vé tại quầy và quản lý bàn làm việc quầy thu ngân.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Nhân viên mở giao diện bàn làm việc POS hiển thị sơ đồ ca sân thời gian thực hôm nay.")
    add_body_p(doc, "2. Khách vãng lai yêu cầu thuê sân, nhân viên nhấp chọn ca sân còn trống trên sơ đồ.")
    add_body_p(doc, "3. Nhân viên nhập tên khách hàng, số điện thoại liên hệ.")
    add_body_p(doc, "4. Nhân viên chọn thêm nước giải khát, bóng hoặc áo lưới khách lấy tại quầy.")
    add_body_p(doc, "5. Hệ thống hiển thị tổng hóa đơn. Khách hàng thanh toán bằng tiền mặt hoặc quét mã QR quầy.")
    add_body_p(doc, "6. Nhân viên nhấn nút 'Xác nhận & In hóa đơn' để hoàn tất giao dịch.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "2a. Ca sân vừa có khách đặt online giữ chỗ trước: Hệ thống hiển thị cảnh báo đỏ và khóa không cho bán đúp.")
    add_body_p(doc, "Tiền điều kiện: Nhân viên đã đăng nhập tài khoản có quyền ROLE_STAFF hoặc ROLE_ADMIN.")
    add_body_p(doc, "Hậu điều kiện: Hóa đơn đặt sân tại quầy được lưu vào CSDL, ca sân được chuyển sang trạng thái ĐÃ ĐẶT hoặc ĐANG THI ĐẤU.")

    # 2.3.4
    add_h3(doc, "2.3.4 Mô tả use case Quản lý hóa đơn và phụ phí")
    add_body_p(doc, "Tên usecase: Quản lý hóa đơn và phụ phí")
    add_body_p(doc, "Mô tả vắn tắt: Tra cứu danh sách hóa đơn, xem chi tiết giao dịch, ghi nhận chi phí phát sinh và cập nhật trạng thái thanh toán.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Người dùng bấm vào mục 'Quản lý hóa đơn' trên thanh điều hướng.")
    add_body_p(doc, "2. Hệ thống hiển thị bảng danh sách các hóa đơn gồm đầy đủ thông tin: Mã hóa đơn, khách hàng, sân bóng, ngày thi đấu, ca đá, tiền cọc, tổng tiền và trạng thái.")
    add_body_p(doc, "3. Người dùng nhấp chọn một hóa đơn cụ thể để xem chi tiết.")
    add_body_p(doc, "4. Khi kết thúc ca đấu, người dùng bấm 'Thêm phụ phí' (quá giờ thi đấu, nước uống thêm).")
    add_body_p(doc, "5. Hệ thống tính lại số tiền còn phải thu sau khi khấu trừ tiền cọc.")
    add_body_p(doc, "6. Người dùng xác nhận thu tiền và xuất hóa đơn ra file PDF giao khách.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "3a. Hóa đơn không tồn tại: Hệ thống hiển thị thông báo lỗi và quay lại trang danh sách.")
    add_body_p(doc, "Tiền điều kiện: Người dùng đã đăng nhập hệ thống với quyền nhân viên hoặc quản trị viên.")
    add_body_p(doc, "Hậu điều kiện: Hóa đơn được cập nhật chính xác các khoản phụ phí và trạng thái thanh toán cuối cùng.")

    # 2.3.5
    add_h3(doc, "2.3.5 Mô tả use case Quản lý danh mục sân bóng")
    add_body_p(doc, "Tên usecase: Quản lý danh mục sân bóng")
    add_body_p(doc, "Mô tả vắn tắt: Cho phép Admin thêm mới sân bóng, chỉnh sửa thông tin sân, gắn sân vào cơ sở cụm sân và cập nhật trạng thái hoạt động.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Admin truy cập màn hình 'Quản lý sân bóng'.")
    add_body_p(doc, "2. Hệ thống tải và hiển thị danh sách các sân bóng con thuộc từng cụm sân.")
    add_body_p(doc, "3. Admin nhấn nút 'Thêm sân mới'.")
    add_body_p(doc, "4. Hệ thống hiển thị biểu mẫu (Modal) thêm mới sân.")
    add_body_p(doc, "5. Admin nhập tên sân (Sân 7A, Sân 5B), chọn loại sân (5, 7, 11 người), chọn cụm sân cơ sở, tải hình ảnh và nhấn 'Lưu'.")
    add_body_p(doc, "6. Hệ thống kiểm tra tính hợp lệ của dữ liệu, lưu vào CSDL và cập nhật bảng danh sách.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "5a. Tên sân bóng bị trùng trong cùng một cơ sở: Hệ thống báo lỗi và yêu cầu nhập tên khác.")
    add_body_p(doc, "Tiền điều kiện: Admin đã đăng nhập tài khoản có quyền ROLE_ADMIN.")
    add_body_p(doc, "Hậu điều kiện: Bản ghi sân bóng mới được thêm hoặc thông tin sân được cập nhật trong bảng SAN_BONG.")

    # 2.3.6
    add_h3(doc, "2.3.6 Mô tả use case Quản lý ca sân và bảng giá")
    add_body_p(doc, "Tên usecase: Quản lý ca sân và bảng giá")
    add_body_p(doc, "Mô tả vắn tắt: Định nghĩa danh mục khung giờ ca và thiết lập ma trận bảng giá ca sân theo từng thời điểm trong tuần và dịp lễ tết.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Admin chọn mục 'Quản lý ca sân' trên thanh menu.")
    add_body_p(doc, "2. Hệ thống hiển thị danh sách các ca chuẩn và bảng giá hiện tại của từng sân con.")
    add_body_p(doc, "3. Admin chọn một sân con cần chỉnh giá.")
    add_body_p(doc, "4. Admin điều chỉnh giá tiền cho từng ca (Ví dụ: ca sáng 300k, ca tối vàng 450k) và áp dụng theo ngày trong tuần.")
    add_body_p(doc, "5. Admin bấm 'Lưu cấu hình bảng giá'.")
    add_body_p(doc, "6. Hệ thống cập nhật bảng SAN_CA và thông báo thành công.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "4a. Giá tiền nhập vào là số âm hoặc để trống: Hệ thống hiển thị cảnh báo yêu cầu nhập số dương hợp lệ.")
    add_body_p(doc, "Tiền điều kiện: Admin đã đăng nhập tài khoản có quyền ROLE_ADMIN.")
    add_body_p(doc, "Hậu điều kiện: Bảng giá ca sân được cấu hình chuẩn xác trong bảng SAN_CA.")

    # 2.3.7
    add_h3(doc, "2.3.7 Mô tả use case Quản lý dịch vụ phụ trợ")
    add_body_p(doc, "Tên usecase: Quản lý dịch vụ phụ trợ")
    add_body_p(doc, "Mô tả vắn tắt: Quản lý danh mục đồ thuê (áo lưới, bóng) và nước uống giải khát, quản lý đơn giá và số lượng tồn kho.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Admin truy cập màn hình 'Quản lý dịch vụ'.")
    add_body_p(doc, "2. Hệ thống hiển thị danh sách mặt hàng dịch vụ gồm tên mặt hàng, đơn giá, đơn vị tính và số lượng tồn kho.")
    add_body_p(doc, "3. Admin nhấn 'Thêm dịch vụ mới'.")
    add_body_p(doc, "4. Admin điền tên đồ uống/dụng cụ, nhập đơn giá bán, số lượng nhập kho ban đầu và chọn ảnh đại diện.")
    add_body_p(doc, "5. Admin nhấn nút 'Lưu dịch vụ'.")
    add_body_p(doc, "6. Hệ thống lưu vào bảng DICH_VU_SAN_BONG và cập nhật giao diện.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "4a. Dữ liệu giá hoặc tồn kho không hợp lệ: Hệ thống hiển thị thông báo lỗi chi tiết.")
    add_body_p(doc, "Tiền điều kiện: Admin đã đăng nhập hệ thống.")
    add_body_p(doc, "Hậu điều kiện: Dữ liệu dịch vụ phụ trợ được cập nhật trong bảng DO_THUE và NUOC_UONG.")

    # 2.3.8
    add_h3(doc, "2.3.8 Mô tả use case Quản lý phiếu giảm giá Voucher")
    add_body_p(doc, "Tên usecase: Quản lý phiếu giảm giá Voucher")
    add_body_p(doc, "Mô tả vắn tắt: Tạo mã voucher khuyến mại, thiết lập phần trăm giảm giá, ngày hiệu lực và số lượt sử dụng tối đa.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Admin chọn 'Quản lý khuyến mại' trên menu điều khiển.")
    add_body_p(doc, "2. Hệ thống tải danh sách các mã voucher đang hoạt động và đã hết hạn.")
    add_body_p(doc, "3. Admin bấm nút 'Tạo mã voucher mới'.")
    add_body_p(doc, "4. Admin nhập mã code (Ví dụ: SUMMER2026), chọn hình thức giảm (% hoặc số tiền cố định), giá trị giảm, mức giảm tối đa, hạn sử dụng và số lượng phát hành.")
    add_body_p(doc, "5. Admin bấm 'Kích hoạt voucher'.")
    add_body_p(doc, "6. Hệ thống lưu mã vào bảng PHIEU_GIAM_GIA và hiển thị thông báo phát hành thành công.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "4a. Mã code đã tồn tại trên hệ thống: Hệ thống yêu cầu đổi mã code khác.")
    add_body_p(doc, "Tiền điều kiện: Người dùng đăng nhập tài khoản quyền Admin.")
    add_body_p(doc, "Hậu điều kiện: Voucher mới được kích hoạt và khách hàng có thể áp dụng khi đặt sân trực tuyến.")

    # 2.3.9
    add_h3(doc, "2.3.9 Mô tả use case Đăng ký và Đăng nhập")
    add_body_p(doc, "Tên usecase: Đăng ký và Đăng nhập")
    add_body_p(doc, "Mô tả vắn tắt: Cho phép người dùng đăng ký tài khoản mới và xác thực đăng nhập vào hệ thống để sử dụng các dịch vụ đặt sân.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Người dùng bấm vào nút 'Đăng nhập' trên thanh điều hướng.")
    add_body_p(doc, "2. Hệ thống hiển thị biểu mẫu đăng nhập gồm ô Email và Mật khẩu.")
    add_body_p(doc, "3. Người dùng nhập thông tin tài khoản và bấm 'Đăng nhập ngay'.")
    add_body_p(doc, "4. Máy chủ Spring Security đối soát mật khẩu bằng BCryptPasswordEncoder.")
    add_body_p(doc, "5. Thông tin chính xác: Hệ thống tạo chuỗi JWT Token chứa thông tin vai trò (Roles), đặt vào HttpOnly Cookie và chuyển hướng trang.")
    add_body_p(doc, "6. Giao diện cập nhật tên người dùng và quyền truy cập tương ứng.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "4a. Sai email hoặc mật khẩu: Hệ thống hiển thị thông báo lỗi 'Tài khoản hoặc mật khẩu không chính xác'.")
    add_body_p(doc, "4b. Tài khoản bị khóa: Hệ thống hiển thị thông báo 'Tài khoản đã bị tạm khóa, vui lòng liên hệ quản trị viên'.")
    add_body_p(doc, "Tiền điều kiện: Người dùng có kết nối mạng và truy cập website LockPitch.")
    add_body_p(doc, "Hậu điều kiện: Hệ thống thiết lập phiên làm việc, lưu JWT trong Cookie và chuyển hướng đến trang chức năng phù hợp với quyền hạn.")

    # 2.3.10
    add_h3(doc, "2.3.10 Mô tả use case Đánh giá sân bóng")
    add_body_p(doc, "Tên usecase: Đánh giá sân bóng")
    add_body_p(doc, "Mô tả vắn tắt: Cho phép khách hàng để lại bình luận và chấm điểm chất lượng cụm sân sau khi đã hoàn thành buổi thi đấu.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Khách hàng vào mục 'Lịch sử đặt sân', tìm đơn đã hoàn thành và bấm nút 'Đánh giá sao'.")
    add_body_p(doc, "2. Hệ thống hiển thị cửa sổ hộp thoại (Modal) đánh giá.")
    add_body_p(doc, "3. Khách hàng nhấp chọn số sao (từ 1 đến 5 sao) và nhập lời nhận xét về chất lượng mặt sân, đèn chiếu sáng, thái độ nhân viên.")
    add_body_p(doc, "4. Khách hàng bấm 'Gửi đánh giá'.")
    add_body_p(doc, "5. Hệ thống lưu bản ghi đánh giá vào CSDL, tính lại điểm trung bình của sân và thông báo cảm ơn.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "3a. Khách hàng chưa chọn số sao: Hệ thống yêu cầu chấm điểm trước khi gửi.")
    add_body_p(doc, "Tiền điều kiện: Khách hàng đã có đơn đặt sân ở trạng thái HOÀN THÀNH tại cụm sân đó.")
    add_body_p(doc, "Hậu điều kiện: Đánh giá mới được ghi nhận vào bảng DANH_GIA, điểm số trung bình của cụm sân được tự động tính lại.")

    # 2.3.11
    add_h3(doc, "2.3.11 Mô tả use case Thống kê báo cáo doanh thu")
    add_body_p(doc, "Tên usecase: Thống kê báo cáo doanh thu")
    add_body_p(doc, "Mô tả vắn tắt: Tổng hợp số liệu kinh doanh, vẽ biểu đồ trực quan và kết xuất báo cáo tài chính ra tệp Excel.")
    add_body_p(doc, "Luồng sự kiện:")
    add_body_p(doc, "Luồng cơ bản:")
    add_body_p(doc, "1. Admin chọn mục 'Thống kê doanh thu' trên menu điều khiển.")
    add_body_p(doc, "2. Hệ thống hiển thị bảng điều khiển tài chính gồm tổng doanh thu tháng, số lượt đặt, biểu đồ doanh thu theo ngày.")
    add_body_p(doc, "3. Admin chọn khoảng thời gian cần lọc báo cáo (Từ ngày - Đến ngày) và bấm 'Xem báo cáo'.")
    add_body_p(doc, "4. Hệ thống tính toán và cập nhật biểu đồ cột và bảng chi tiết giao dịch.")
    add_body_p(doc, "5. Admin nhấn nút 'Xuất báo cáo Excel'.")
    add_body_p(doc, "6. Máy chủ kích hoạt thư viện Apache POI tổng hợp dữ liệu, tạo file Excel định dạng chuẩn và gửi về trình duyệt tải xuống.")
    add_body_p(doc, "Luồng rẽ nhánh:")
    add_body_p(doc, "3a. Khoảng thời gian chọn không hợp lệ (Ngày bắt đầu lớn hơn ngày kết thúc): Hệ thống báo lỗi yêu cầu chọn lại.")
    add_body_p(doc, "Tiền điều kiện: Admin đã đăng nhập hệ thống với quyền ROLE_ADMIN.")
    add_body_p(doc, "Hậu điều kiện: Báo cáo thống kê được hiển thị trực quan và tệp Excel .xlsx được tải về máy tính của Admin.")

    # ==================== 2.4 PHÂN TÍCH CÁC USE CASE ====================
    add_h2(doc, "2.4 Phân tích các use case")
    add_body_p(doc, "Phân tích use case là quá trình chuyển dịch từ đặc tả yêu cầu nghiệp vụ sang cấu trúc đối tượng kỹ thuật trong phần mềm. Nhằm bảo đảm tính chuẩn mực cao nhất của phương pháp phân tích hướng đối tượng, đồ án áp dụng mô hình phân tích phân tầng BCE (Boundary - Control - Entity):")
    add_bullet(doc, "Đối tượng Biên (Boundary UI): Đóng vai trò giao diện tiếp xúc trực tiếp với người dùng, tiếp nhận sự kiện kích chuột, bàn phím và hiển thị dữ liệu kết quả phản hồi.")
    add_bullet(doc, "Đối tượng Điều khiển (Control / Controller): Đóng vai trò điều phối luồng nghiệp vụ, kiểm tra ràng buộc logic, điều hướng giao dịch và làm cầu nối giữa giao diện và các thực thể dữ liệu.")
    add_bullet(doc, "Đối tượng Thực thể (Entity): Đóng vai trò đại diện cho các thực thể dữ liệu bền vững được lưu trữ trong cơ sở dữ liệu quan hệ SQL Server.")
    add_body_p(doc, "Với mỗi use case trọng tâm, hệ thống cung cấp cặp biểu đồ hoàn chỉnh gồm: Biểu đồ trình tự phân tích (Sequence Diagram) thể hiện luồng thông điệp theo thời gian và Biểu đồ lớp phân tích (Analysis Class Diagram) thể hiện thuộc tính, phương thức của các đối tượng liên quan:")

    # 11 Pairs
    # 2.4.1
    add_h3(doc, "2.4.1 Use case Đặt lịch sân trực tuyến")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_4_Seq_Dat_san_online.png", "Hình 2.4 Biểu đồ trình tự use case Đặt lịch sân trực tuyến", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_5_Class_Dat_san_online.png", "Hình 2.5 Biểu đồ lớp use case Đặt lịch sân trực tuyến", 5.6)

    # 2.4.2
    add_h3(doc, "2.4.2 Use case Thanh toán trực tuyến VNPay")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_6_Seq_Thanh_toan_VNPay.png", "Hình 2.6 Biểu đồ trình tự use case Thanh toán trực tuyến VNPay", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_7_Class_Thanh_toan_VNPay.png", "Hình 2.7 Biểu đồ lớp use case Thanh toán trực tuyến VNPay", 5.6)

    # 2.4.3
    add_h3(doc, "2.4.3 Use case Đặt lịch tại quầy POS")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_8_Seq_Dat_san_POS.png", "Hình 2.8 Biểu đồ trình tự use case Đặt lịch tại quầy POS", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_9_Class_Dat_san_POS.png", "Hình 2.9 Biểu đồ lớp use case Đặt lịch tại quầy POS", 5.6)

    # 2.4.4
    add_h3(doc, "2.4.4 Use case Quản lý hóa đơn và phụ phí")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_10_Seq_Quan_ly_hoa_don.png", "Hình 2.10 Biểu đồ trình tự use case Quản lý hóa đơn và phụ phí", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_11_Class_Quan_ly_hoa_don.png", "Hình 2.11 Biểu đồ lớp use case Quản lý hóa đơn và phụ phí", 5.6)

    # 2.4.5
    add_h3(doc, "2.4.5 Use case Quản lý sân bóng")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_12_Seq_Quan_ly_san_bong.png", "Hình 2.12 Biểu đồ trình tự use case Quản lý sân bóng", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_13_Class_Quan_ly_san_bong.png", "Hình 2.13 Biểu đồ lớp use case Quản lý sân bóng", 5.6)

    # 2.4.6
    add_h3(doc, "2.4.6 Use case Quản lý ca sân và bảng giá")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_14_Seq_Quan_ly_ca_san.png", "Hình 2.14 Biểu đồ trình tự use case Quản lý ca sân và bảng giá", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_15_Class_Quan_ly_ca_san.png", "Hình 2.15 Biểu đồ lớp use case Quản lý ca sân và bảng giá", 5.6)

    # 2.4.7
    add_h3(doc, "2.4.7 Use case Quản lý dịch vụ phụ trợ")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_16_Seq_Quan_ly_dich_vu.png", "Hình 2.16 Biểu đồ trình tự use case Quản lý dịch vụ phụ trợ", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_17_Class_Quan_ly_dich_vu.png", "Hình 2.17 Biểu đồ lớp use case Quản lý dịch vụ phụ trợ", 5.6)

    # 2.4.8
    add_h3(doc, "2.4.8 Use case Quản lý phiếu giảm giá Voucher")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_18_Seq_Quan_ly_voucher.png", "Hình 2.18 Biểu đồ trình tự use case Quản lý phiếu giảm giá Voucher", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_19_Class_Quan_ly_voucher.png", "Hình 2.19 Biểu đồ lớp use case Quản lý phiếu giảm giá Voucher", 5.6)

    # 2.4.9
    add_h3(doc, "2.4.9 Use case Đăng ký và Đăng nhập")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_20_Seq_Dang_nhap.png", "Hình 2.20 Biểu đồ trình tự use case Đăng ký và Đăng nhập", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_21_Class_Dang_nhap.png", "Hình 2.21 Biểu đồ lớp use case Đăng ký và Đăng nhập", 5.6)

    # 2.4.10
    add_h3(doc, "2.4.10 Use case Đánh giá sân bóng")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_22_Seq_Danh_gia.png", "Hình 2.22 Biểu đồ trình tự use case Đánh giá sân bóng", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_23_Class_Danh_gia.png", "Hình 2.23 Biểu đồ lớp use case Đánh giá sân bóng", 5.6)

    # 2.4.11
    add_h3(doc, "2.4.11 Use case Thống kê báo cáo doanh thu")
    add_body_p(doc, "Biểu đồ trình tự:")
    add_figure(doc, f"{img_dir}/Hinh_2_24_Seq_Thong_ke_doanh_thu.png", "Hình 2.24 Biểu đồ trình tự use case Thống kê báo cáo doanh thu", 5.6)
    add_body_p(doc, "Biểu đồ lớp:")
    add_figure(doc, f"{img_dir}/Hinh_2_25_Class_Thong_ke_doanh_thu.png", "Hình 2.25 Biểu đồ lớp use case Thống kê báo cáo doanh thu", 5.6)

    # ==================== 2.5 THIẾT KẾ GIAO DIỆN ====================
    add_h2(doc, "2.5 Thiết kế giao diện")
    add_body_p(doc, "Thiết kế giao diện người dùng (UI Wireframe Mockup) đóng vai trò định hình bố cục trực quan, phân bổ các khối chức năng và tạo tiền đề cho quá trình lập trình giao diện HTML/Bootstrap 5. Toàn bộ thiết kế tuân thủ nguyên tắc thiết kế tối giản, trực quan và dễ tiếp cận cho người dùng phổ thông:")

    wireframes = [
        ("2.5.1 Màn hình Trang chủ LockPitch", f"{img_dir}/Hinh_2_26_Wireframe_Trang_chu.png", "Hình 2.26 Màn hình Trang chủ LockPitch", "Hiển thị thanh tìm kiếm thông minh theo quận huyện, banner quảng bá sự kiện thể thao, danh sách các sân bóng nổi bật và cụm nút điều hướng nhanh."),
        ("2.5.2 Màn hình Danh sách sân & bộ lọc tìm kiếm", f"{img_dir}/Hinh_2_27_Wireframe_Danh_sach_san.png", "Hình 2.27 Màn hình Danh sách sân & Bộ lọc tìm kiếm", "Bố cục cột trái là bộ lọc đa năng (loại sân 5/7/11, khoảng giá, tiện ích đi kèm), cột phải là lưới thẻ card các sân bóng kèm điểm đánh giá sao."),
        ("2.5.3 Màn hình Chi tiết sân bóng & Chọn ca sân", f"{img_dir}/Hinh_2_28_Wireframe_Chi_tiet_san_ca.png", "Hình 2.28 Màn hình Chi tiết sân bóng & Chọn ca sân", "Hiển thị album ảnh chất lượng cao, thông tin cơ sở vật chất, bảng chọn ngày và ma trận ca sân trực quan với mã màu phân biệt trạng thái."),
        ("2.5.4 Màn hình Xác nhận đặt sân & Thanh toán đặt cọc", f"{img_dir}/Hinh_2_29_Wireframe_Thanh_toan_dat_coc.png", "Hình 2.29 Màn hình Xác nhận đặt sân & Thanh toán đặt cọc", "Trình bày tóm tắt chi phí ca sân, các dịch vụ phụ trợ lựa chọn thêm, ô nhập mã giảm giá Voucher và lựa chọn phương thức thanh toán cổng VNPay."),
        ("2.5.5 Màn hình Đăng ký / Đăng nhập tài khoản", f"{img_dir}/Hinh_2_30_Wireframe_Dang_nhap_dang_ky.png", "Hình 2.30 Màn hình Đăng ký / Đăng nhập tài khoản", "Bao gồm hai khung biểu mẫu sạch sẽ: Đăng ký tài khoản mới và Đăng nhập hệ thống kèm chức năng ghi nhớ mật khẩu và quên mật khẩu."),
        ("2.5.6 Màn hình Lịch sử đặt sân & Chi tiết vé", f"{img_dir}/Hinh_2_31_Wireframe_Lich_su_dat_san.png", "Hình 2.31 Màn hình Lịch sử đặt sân & Chi tiết vé điện tử", "Giao diện quản lý danh sách vé đặt của khách hàng, hiển thị mã QR Code định danh duy nhất để check-in tại quầy sân."),
        ("2.5.7 Màn hình Bàn làm việc bán hàng POS tại quầy", f"{img_dir}/Hinh_2_32_Wireframe_POS_ban_lam_viec.png", "Hình 2.32 Màn hình Bàn làm việc bán hàng POS tại quầy", "Giao diện tối ưu cảm ứng cho nhân viên quầy thu ngân: bên trái là sơ đồ ca sân thời gian thực, bên phải là giỏ hàng thanh toán nhanh và nút in hóa đơn."),
        ("2.5.8 Màn hình Dashboard quản trị viên", f"{img_dir}/Hinh_2_33_Wireframe_Admin_Dashboard.png", "Hình 2.33 Màn hình Dashboard quản trị viên", "Bảng điều khiển trung tâm với các thẻ thống kê tổng quan (doanh thu tháng, đơn đặt hôm nay, tỷ lệ lấp đầy sân), biểu đồ doanh thu và danh sách đơn mới nhất."),
        ("2.5.9 Màn hình Quản lý sân bóng & Ca sân", f"{img_dir}/Hinh_2_34_Wireframe_Quan_ly_san_ca.png", "Hình 2.34 Màn hình Quản lý sân bóng & Ca sân", "Màn hình dạng bảng dữ liệu quản lý toàn diện các sân bóng con, tích hợp các bộ lọc và nút thao tác thêm mới, sửa đổi, cập nhật trạng thái sân."),
        ("2.5.10 Màn hình Thống kê doanh thu & Báo cáo", f"{img_dir}/Hinh_2_35_Wireframe_Thong_ke_bao_cao.png", "Hình 2.35 Màn hình Thống kê doanh thu & Báo cáo", "Báo cáo phân tích tài chính chuyên sâu với bộ lọc thời gian tùy biến, biểu đồ doanh thu và nút kết xuất báo cáo Excel chuẩn định dạng.")
    ]

    for title, path, cap, desc in wireframes:
        add_h3(doc, title)
        add_body_p(doc, desc)
        add_figure(doc, path, cap, 5.8)

    # ==================== 2.6 THIẾT KẾ SƠ BỘ CÁC LUỒNG MÀN HÌNH ====================
    add_h2(doc, "2.6 Thiết kế sơ bộ các luồng màn hình")
    add_body_p(doc, "Nhằm bảo đảm tính liên kết mạch lạc và trải nghiệm mượt mà giữa các giao diện trong hệ thống, sơ đồ điều hướng màn hình dưới đây tổng hợp toàn bộ các nhánh tương tác giữa phân hệ Khách hàng, phân hệ Thu ngân POS và phân hệ Quản trị:")

    # Hinh 2.36: Dieu huong man hinh
    add_figure(doc, f"{img_dir}/Hinh_2_36_Dieu_huong_man_hinh.png", "Hình 2.36 Biểu đồ điều hướng màn hình hệ thống LockPitch", 5.8)

    add_body_p(doc, "Các luồng tương tác màn hình chính được mô hình hóa chi tiết bằng biểu đồ trình tự luồng màn hình dưới đây:")

    screen_flows = [
        ("2.6.1 Luồng đặt sân trực tuyến", f"{img_dir}/Hinh_2_37_Luong_dat_san_online.png", "Hình 2.37 Biểu đồ trình tự mô hình hóa luồng đặt sân trực tuyến"),
        ("2.6.2 Luồng thanh toán VNPay", f"{img_dir}/Hinh_2_38_Luong_thanh_toan_vnpay.png", "Hình 2.38 Biểu đồ trình tự mô hình hóa luồng thanh toán VNPay"),
        ("2.6.3 Luồng đặt sân tại quầy POS", f"{img_dir}/Hinh_2_39_Luong_dat_san_pos.png", "Hình 2.39 Biểu đồ trình tự mô hình hóa luồng đặt sân tại quầy POS"),
        ("2.6.4 Luồng tìm kiếm sân bóng", f"{img_dir}/Hinh_2_40_Luong_tim_kiem_san.png", "Hình 2.40 Biểu đồ trình tự mô hình hóa luồng tìm kiếm sân bóng"),
        ("2.6.5 Luồng quản lý ca sân", f"{img_dir}/Hinh_2_41_Luong_quan_ly_san_ca.png", "Hình 2.41 Biểu đồ trình tự mô hình hóa luồng quản lý sân ca"),
        ("2.6.6 Luồng thống kê doanh thu", f"{img_dir}/Hinh_2_42_Luong_thong_ke_doanh_thu.png", "Hình 2.42 Biểu đồ trình tự mô hình hóa luồng thống kê doanh thu")
    ]

    for title, path, cap in screen_flows:
        add_h3(doc, title)
        add_figure(doc, path, cap, 5.8)

    # ==================== 2.7 THIẾT KẾ CƠ SỞ DỮ LIỆU ====================
    add_h2(doc, "2.7 Thiết kế cơ sở dữ liệu")
    add_body_p(doc, "Cơ sở dữ liệu của hệ thống LockPitch được thiết kế chuẩn hóa đạt dạng chuẩn 3 (3NF), loại bỏ tối đa sự trùng lặp dữ liệu và bảo đảm toàn vẹn tham chiếu. Hệ thống được triển khai trên hệ quản trị cơ sở dữ liệu quan hệ Microsoft SQL Server:")

    # Hinh 2.43: Physical ERD
    add_figure(doc, f"{img_dir}/Hinh_2_43_Physical_ERD.png", "Hình 2.43 Mô hình thiết kế dữ liệu vật lý (Physical ERD)", 5.8)

    add_body_p(doc, "Dưới đây là cấu trúc từ điển dữ liệu chi tiết của 8 bảng cốt lõi trong hệ thống cơ sở dữ liệu LockPitch:")

    db_tables = [
        ("Bảng 2.1 Cấu trúc bảng VENUE (Cơ sở sân bãi)", [
            ["id", "BIGINT", "PK, IDENTITY", "Mã định danh duy nhất của cơ sở"],
            ["ten_venue", "NVARCHAR(150)", "NOT NULL", "Tên cụm sân thể thao"],
            ["dia_chi", "NVARCHAR(255)", "NOT NULL", "Địa chỉ chi tiết cơ sở"],
            ["quan_huyen", "NVARCHAR(100)", "NOT NULL", "Quận / Huyện thuộc Hà Nội"],
            ["so_dien_thoai", "VARCHAR(20)", "NOT NULL", "Hotline liên hệ của sân"],
            ["mo_ta", "NVARCHAR(MAX)", "NULL", "Mô tả cơ sở vật chất và tiện ích"],
            ["trang_thai", "BIT", "DEFAULT 1", "Trạng thái hoạt động (1: Mở, 0: Đóng)"]
        ]),
        ("Bảng 2.2 Cấu trúc bảng SAN_BONG (Sân bóng con)", [
            ["id", "BIGINT", "PK, IDENTITY", "Mã định danh sân bóng con"],
            ["venue_id", "BIGINT", "FK -> VENUE(id)", "Thuộc cụm sân cơ sở nào"],
            ["ten_san", "NVARCHAR(100)", "NOT NULL", "Tên sân (Sân 7A, Sân 5B)"],
            ["loai_san", "INT", "NOT NULL", "Loại sân (5, 7 hoặc 11 người)"],
            ["chat_luong_co", "NVARCHAR(100)", "NULL", "Loại cỏ nhân tạo"],
            ["trang_thai", "VARCHAR(30)", "DEFAULT 'ACTIVE'", "Trạng thái hoạt động của sân"]
        ]),
        ("Bảng 2.3 Cấu trúc bảng CA (Khung giờ đá)", [
            ["id", "BIGINT", "PK, IDENTITY", "Mã định danh ca đá"],
            ["ten_ca", "NVARCHAR(50)", "NOT NULL", "Tên ca (Ca 1, Ca 2, ...)"],
            ["gio_bat_dau", "TIME", "NOT NULL", "Giờ bắt đầu thi đấu"],
            ["gio_ket_thuc", "TIME", "NOT NULL", "Giờ kết thúc ca đá"],
            ["la_gio_vang", "BIT", "DEFAULT 0", "1: Giờ cao điểm, 0: Giờ thường"]
        ]),
        ("Bảng 2.4 Cấu trúc bảng SAN_CA (Lịch ca sân & Giá)", [
            ["id", "BIGINT", "PK, IDENTITY", "Mã định danh ca sân cụ thể"],
            ["san_bong_id", "BIGINT", "FK -> SAN_BONG(id)", "Sân bóng thi đấu"],
            ["ca_id", "BIGINT", "FK -> CA(id)", "Khung giờ đá"],
            ["ngay_da", "DATE", "NOT NULL", "Ngày diễn ra trận đấu"],
            ["gia_ca", "DECIMAL(18,2)", "NOT NULL", "Giá thuê ca sân (VNĐ)"],
            ["trang_thai", "VARCHAR(30)", "DEFAULT 'TRONG'", "Trạng thái: TRONG, CHO_THANH_TOAN, DA_DAT"]
        ]),
        ("Bảng 2.5 Cấu trúc bảng HOA_DON (Hóa đơn đặt sân)", [
            ["id", "BIGINT", "PK, IDENTITY", "Mã định danh hóa đơn"],
            ["ma_hoa_don", "VARCHAR(50)", "UNIQUE, NOT NULL", "Mã hóa đơn duy nhất"],
            ["khach_hang_id", "BIGINT", "FK -> KHACH_HANG(id)", "Khách hàng thực hiện đặt sân"],
            ["tong_tien", "DECIMAL(18,2)", "NOT NULL", "Tổng tiền hóa đơn thanh toán"],
            ["tien_coc", "DECIMAL(18,2)", "NOT NULL", "Tiền đặt cọc đã thanh toán qua VNPay"],
            ["ngay_tao", "DATETIME2", "NOT NULL", "Thời điểm tạo hóa đơn"],
            ["trang_thai", "VARCHAR(30)", "NOT NULL", "Trạng thái: CHO_THANH_TOAN, DA_COC, HOAN_THANH, DA_HUY"]
        ]),
        ("Bảng 2.6 Cấu trúc bảng HOA_DON_CHI_TIET (Chi tiết hóa đơn)", [
            ["id", "BIGINT", "PK, IDENTITY", "Mã chi tiết hóa đơn"],
            ["hoa_don_id", "BIGINT", "FK -> HOA_DON(id)", "Thuộc hóa đơn nào"],
            ["san_ca_id", "BIGINT", "FK -> SAN_CA(id)", "Ca sân được đặt"],
            ["don_gia", "DECIMAL(18,2)", "NOT NULL", "Đơn giá tiền sân tại thời điểm đặt"],
            ["ghi_chu", "NVARCHAR(255)", "NULL", "Ghi chú yêu cầu riêng của khách"]
        ]),
        ("Bảng 2.7 Cấu trúc bảng DICH_VU_SAN_BONG (Dịch vụ phụ trợ)", [
            ["id", "BIGINT", "PK, IDENTITY", "Mã định danh dịch vụ"],
            ["ten_dich_vu", "NVARCHAR(150)", "NOT NULL", "Tên dịch vụ / mặt hàng"],
            ["loai_dich_vu", "VARCHAR(50)", "NOT NULL", "NUOC_UONG, DO_THUE, PHU_KIEN"],
            ["don_gia", "DECIMAL(18,2)", "NOT NULL", "Đơn giá bán lẻ"],
            ["so_luong_ton", "INT", "DEFAULT 0", "Số lượng tồn kho tại quầy"],
            ["trang_thai", "BIT", "DEFAULT 1", "1: Đang kinh doanh, 0: Tạm ngưng"]
        ]),
        ("Bảng 2.8 Cấu trúc bảng PHIEU_GIAM_GIA (Voucher khuyến mại)", [
            ["id", "BIGINT", "PK, IDENTITY", "Mã định danh voucher"],
            ["ma_voucher", "VARCHAR(50)", "UNIQUE, NOT NULL", "Mã code áp dụng khuyến mại"],
            ["loai_giam", "VARCHAR(20)", "NOT NULL", "PERCENT (%) hoặc CASH (Số tiền)"],
            ["gia_tri_giam", "DECIMAL(18,2)", "NOT NULL", "Giá trị giảm"],
            ["giam_toi_da", "DECIMAL(18,2)", "NULL", "Mức giảm tiền tối đa"],
            ["ngay_bat_dau", "DATETIME2", "NOT NULL", "Ngày bắt đầu hiệu lực"],
            ["ngay_ket_thuc", "DATETIME2", "NOT NULL", "Ngày hết hạn voucher"],
            ["trang_thai", "BIT", "DEFAULT 1", "1: Khả dụng, 0: Đã vô hiệu hóa"]
        ])
    ]

    tbl_headers = ["Tên trường", "Kiểu dữ liệu", "Ràng buộc", "Mô tả ý nghĩa"]
    for caption, rows in db_tables:
        add_styled_table(doc, caption, tbl_headers, rows, [1.4, 1.4, 1.6, 2.8])

    doc.add_page_break()
