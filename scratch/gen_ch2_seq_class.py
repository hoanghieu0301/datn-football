import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_helpers import gen_robustness_seq, gen_bce_class

def generate_seq_and_class():
    print("Generating Chapter 2 Sequence & Analysis Class diagrams...")

    # 1. Đặt sân trực tuyến
    steps_1 = [
        ('msg', 0, 1, '1: kichVaoChonSan()'),
        ('msg', 1, 2, '2: getThongTinSanCa(ngay, sanId)'),
        ('msg', 2, 3, '3: findAvailableSanCa()'),
        ('ret', 2, 1, '4: hienThiDanhSachCaTrong()'),
        ('msg', 0, 1, '5: chonCaSanVaDichVu()'),
        ('self', 1, '6: tinhToanTamTinh()'),
        ('msg', 0, 1, '7: apDungVoucher(maVoucher)'),
        ('msg', 1, 2, '8: kiemTraVoucher(maVoucher)'),
        ('ret', 2, 1, '9: hienThiSoTienGiam()'),
        ('msg', 0, 1, '10: xacNhanDatSan()'),
        ('msg', 1, 2, '11: taoDonDatSan()'),
        ('msg', 2, 3, '12: saveHoaDon(trangThai=CHO_THANH_TOAN)'),
        ('ret', 2, 1, '13: chuyenHuongTrangThanhToan()')
    ]
    gen_robustness_seq("KhachHang", "DatLichSanUI", "ChonSanController", "SanCa / HoaDon", steps_1, "Hinh_2_4_Seq_Dat_san_online.png")
    
    gen_bce_class(
        ["kichVaoChonSan()", "chonCaSanVaDichVu()", "apDungVoucher()", "xacNhanDatSan()", "hienThiDanhSachCaTrong()"],
        ["getThongTinSanCa()", "kiemTraVoucher()", "taoDonDatSan()", "khoaTamThoiCaSan()"],
        "SanCa",
        ["id: Long", "caId: Long", "sanBongId: Long", "ngayTrongTuan: Integer", "gia: BigDecimal", "trangThai: Integer"],
        ["getId()", "getGia()", "getTrangThai()", "setTrangThai()"],
        "Hinh_2_5_Class_Dat_san_online.png"
    )

    # 2. Thanh toán VNPay
    steps_2 = [
        ('msg', 0, 1, '1: chonPhuongThucVNPay()'),
        ('msg', 1, 2, '2: createVNPayPayment(hoaDonId)'),
        ('msg', 2, 3, '3: getThongTinHoaDon()'),
        ('ret', 2, 1, '4: returnVNPayRedirectUrl()'),
        ('msg', 0, 1, '5: quetMaVietQR()'),
        ('msg', 1, 2, '6: vnpayCallback(params, vnp_SecureHash)'),
        ('self', 2, '7: verifySecureHash()'),
        ('msg', 2, 3, '8: updateTrangThaiHoaDon(DA_THANH_TOAN)'),
        ('msg', 2, 3, '9: lockSanCa(DA_DAT)'),
        ('ret', 2, 1, '10: hienThiThongBaoDatSanThanhCong()')
    ]
    gen_robustness_seq("KhachHang", "ThanhToanUI", "VNPAYController", "HoaDon / CTHTTT", steps_2, "Hinh_2_6_Seq_Thanh_toan_VNPay.png")
    
    gen_bce_class(
        ["chonPhuongThucVNPay()", "quetMaVietQR()", "hienThiThongBaoDatSanThanhCong()"],
        ["createVNPayPayment()", "vnpayCallback()", "verifySecureHash()", "guiEmailXacNhan()"],
        "ChiTietHinhThucThanhToan",
        ["id: Long", "hoaDonChiTietId: Long", "hinhThucThanhToan: String", "soTien: BigDecimal", "maGiaoDich: String", "trangThai: Integer"],
        ["getMaGiaoDich()", "getSoTien()", "setTrangThai()"],
        "Hinh_2_7_Class_Thanh_toan_VNPay.png"
    )

    # 3. Đặt sân tại quầy POS
    steps_3 = [
        ('msg', 0, 1, '1: moGiaoDienBanLamViecPOS()'),
        ('msg', 1, 2, '2: getTrangThaiCacSanHienTai()'),
        ('msg', 2, 3, '3: findSanCaByDate(today)'),
        ('ret', 2, 1, '4: hienThiSoDoSanVaCa()'),
        ('msg', 0, 1, '5: chonSanVaCa(sanId, caId)'),
        ('msg', 0, 1, '6: nhapThongTinKhach(ten, sdt)'),
        ('msg', 0, 1, '7: themDichVu(nuocUong, doThue)'),
        ('self', 1, '8: tinhTongTienVaTienCoc()'),
        ('msg', 0, 1, '9: xacNhanThanhToan(tienMat/QR)'),
        ('msg', 1, 2, '10: taoHoaDonTaiQuay()'),
        ('msg', 2, 3, '11: saveHoaDonChiTiet()'),
        ('ret', 2, 1, '12: inHoaDonVaXacNhanGiuSan()')
    ]
    gen_robustness_seq("NhanVienPOS", "DatLichTaiQuayUI", "DatLichTaiQuayController", "HoaDon / SanCa", steps_3, "Hinh_2_8_Seq_Dat_san_POS.png")

    gen_bce_class(
        ["moGiaoDienBanLamViecPOS()", "chonSanVaCa()", "themDichVu()", "xacNhanThanhToan()", "inHoaDon()"],
        ["getTrangThaiCacSanHienTai()", "taoHoaDonTaiQuay()", "xacNhanNhanSan()", "tinhPhuPhiQuaGio()"],
        "HoaDonChiTiet",
        ["id: Long", "hoaDonId: Long", "sanCaId: Long", "ngayDat: LocalDate", "tienSan: BigDecimal", "tienCoc: BigDecimal", "trangThai: Integer"],
        ["getId()", "getTienSan()", "getTienCoc()", "setTrangThai()"],
        "Hinh_2_9_Class_Dat_san_POS.png"
    )

    # 4. Quản lý hóa đơn & Phụ phí
    steps_4 = [
        ('msg', 0, 1, '1: kichVaoQuanLyHoaDon()'),
        ('msg', 1, 2, '2: getDanhSachHoaDon(filter)'),
        ('msg', 2, 3, '3: findAllHoaDon()'),
        ('ret', 2, 1, '4: hienThiDanhSachHoaDon()'),
        ('msg', 0, 1, '5: xemChiTietHoaDon(maHD)'),
        ('msg', 1, 2, '6: getHoaDonChiTiet(maHD)'),
        ('ret', 2, 1, '7: hienThiChiTietHoaDon()'),
        ('msg', 0, 1, '8: themPhuPhi(maHD, loai, soTien)'),
        ('msg', 1, 2, '9: savePhuPhiHoaDon()'),
        ('msg', 2, 3, '10: savePhuPhi()'),
        ('ret', 2, 1, '11: hienThiThongBaoThanhCong()')
    ]
    gen_robustness_seq("NhanVien/Admin", "QuanLyHoaDonUI", "HoaDonController", "HoaDon / PhuPhi", steps_4, "Hinh_2_10_Seq_Quan_ly_hoa_don.png")

    gen_bce_class(
        ["kichVaoQuanLyHoaDon()", "xemChiTietHoaDon()", "themPhuPhi()", "hienThiChiTietHoaDon()"],
        ["getDanhSachHoaDon()", "getHoaDonChiTiet()", "savePhuPhiHoaDon()", "capNhatTrangThaiHoaDon()"],
        "PhuPhiHoaDon",
        ["id: Long", "hoaDonChiTietId: Long", "ma: String", "ten: String", "tienPhuPhi: BigDecimal", "ghiChu: String"],
        ["getTienPhuPhi()", "setTienPhuPhi()", "getGhiChu()"],
        "Hinh_2_11_Class_Quan_ly_hoa_don.png"
    )

    # 5. Quản lý sân bóng & cơ sở
    steps_5 = [
        ('msg', 0, 1, '1: kichVaoQuanLySanBong()'),
        ('msg', 1, 2, '2: getDanhSachSanBong()'),
        ('msg', 2, 3, '3: findAllSanBong()'),
        ('ret', 2, 1, '4: hienThiDanhSachSanBong()'),
        ('msg', 0, 1, '5: kichThemSanBong()'),
        ('self', 1, '6: hienThiFormThemMoi()'),
        ('msg', 0, 1, '7: nhapThongTinSan(tenSan, loaiSan, venueId)'),
        ('msg', 0, 1, '8: kichLuuSanBong()'),
        ('msg', 1, 2, '9: luuSanBong(sanDTO)'),
        ('msg', 2, 3, '10: save(SanBong)'),
        ('ret', 2, 1, '11: hienThiThongBaoLuuThanhCong()')
    ]
    gen_robustness_seq("Admin", "QuanLySanBongUI", "SanBongController", "SanBong", steps_5, "Hinh_2_12_Seq_Quan_ly_san_bong.png")

    gen_bce_class(
        ["kichVaoQuanLySanBong()", "kichThemSanBong()", "kichLuuSanBong()", "hienThiDanhSachSanBong()"],
        ["getDanhSachSanBong()", "luuSanBong()", "capNhatSanBong()", "xoaSanBong()"],
        "SanBong",
        ["id: Long", "tenSanBong: String", "loaiSanId: Long", "venueId: Long", "trangThai: Integer", "createdAt: Timestamp"],
        ["getTenSanBong()", "setTenSanBong()", "getTrangThai()", "setTrangThai()"],
        "Hinh_2_13_Class_Quan_ly_san_bong.png"
    )

    # 6. Quản lý ca sân & bảng giá ca
    steps_6 = [
        ('msg', 0, 1, '1: kichVaoQuanLyCaSan()'),
        ('msg', 1, 2, '2: getDanhSachCaVaGia()'),
        ('msg', 2, 3, '3: findAllSanCa()'),
        ('ret', 2, 1, '4: hienThiDanhSachCaSan()'),
        ('msg', 0, 1, '5: thietLapGiaCa(sanId, caId, thu, gia)'),
        ('msg', 1, 2, '6: capNhatGiaSanCa()'),
        ('msg', 2, 3, '7: updateSanCaGia()'),
        ('ret', 2, 1, '8: hienThiThongBaoCapNhatThanhCong()')
    ]
    gen_robustness_seq("Admin", "QuanLyCaUI", "CaController / SanCaController", "Ca / SanCa", steps_6, "Hinh_2_14_Seq_Quan_ly_ca_san.png")

    gen_bce_class(
        ["kichVaoQuanLyCaSan()", "thietLapGiaCa()", "hienThiDanhSachCaSan()"],
        ["getDanhSachCaVaGia()", "capNhatGiaSanCa()", "themCaMoi()"],
        "Ca",
        ["id: Long", "tenCa: String", "thoiGianBatDau: Time", "thoiGianKetThuc: Time", "trangThai: Integer"],
        ["getTenCa()", "getThoiGianBatDau()", "getThoiGianKetThuc()"],
        "Hinh_2_15_Class_Quan_ly_ca_san.png"
    )

    # 7. Quản lý dịch vụ phụ trợ
    steps_7 = [
        ('msg', 0, 1, '1: kichVaoQuanLyDichVu()'),
        ('msg', 1, 2, '2: getDanhSachDichVu()'),
        ('msg', 2, 3, '3: findAllDoThueVaNuocUong()'),
        ('ret', 2, 1, '4: hienThiDanhSachDichVu()'),
        ('msg', 0, 1, '5: themDichVuMoi(ten, donGia, soLuong)'),
        ('msg', 1, 2, '6: luuDichVu(dto)'),
        ('msg', 2, 3, '7: saveDoThue / saveNuocUong()'),
        ('ret', 2, 1, '8: hienThiThongBaoThemThanhCong()')
    ]
    gen_robustness_seq("Admin", "QuanLyDichVuUI", "DichVuController", "DoThue / NuocUong", steps_7, "Hinh_2_16_Seq_Quan_ly_dich_vu.png")

    gen_bce_class(
        ["kichVaoQuanLyDichVu()", "themDichVuMoi()", "hienThiDanhSachDichVu()"],
        ["getDanhSachDichVu()", "luuDichVu()", "capNhatTonKho()"],
        "DichVuSanBong",
        ["id: Long", "doThueId: Long", "nuocUongId: Long", "hoaDonChiTietId: Long", "soLuong: Integer", "tongTien: BigDecimal"],
        ["getSoLuong()", "getTongTien()", "setSoLuong()"],
        "Hinh_2_17_Class_Quan_ly_dich_vu.png"
    )

    # 8. Quản lý phiếu giảm giá Voucher
    steps_8 = [
        ('msg', 0, 1, '1: kichVaoQuanLyVoucher()'),
        ('msg', 1, 2, '2: getDanhSachVoucher()'),
        ('msg', 2, 3, '3: findAllPhieuGiamGia()'),
        ('ret', 2, 1, '4: hienThiDanhSachVoucher()'),
        ('msg', 0, 1, '5: taoVoucherMoi(ma, mucGiam, soLuong, hanDung)'),
        ('msg', 1, 2, '6: savePhieuGiamGia()'),
        ('msg', 2, 3, '7: save(PhieuGiamGia)'),
        ('ret', 2, 1, '8: hienThiThongBaoTaoVoucherThanhCong()')
    ]
    gen_robustness_seq("Admin", "QuanLyPGGUI", "PhieuGiamGiaController", "PhieuGiamGia", steps_8, "Hinh_2_18_Seq_Quan_ly_voucher.png")

    gen_bce_class(
        ["kichVaoQuanLyVoucher()", "taoVoucherMoi()", "hienThiDanhSachVoucher()"],
        ["getDanhSachVoucher()", "savePhieuGiamGia()", "khoaVoucher()"],
        "PhieuGiamGia",
        ["id: Long", "maPhieuGiamGia: String", "tenPhieuGiamGia: String", "mucGiam: BigDecimal", "soLuong: Integer", "trangThai: Integer"],
        ["getMaPhieuGiamGia()", "getMucGiam()", "getSoLuong()", "setSoLuong()"],
        "Hinh_2_19_Class_Quan_ly_voucher.png"
    )

    # 9. Đăng nhập & Xác thực
    steps_9 = [
        ('msg', 0, 1, '1: moTrangDangNhap()'),
        ('msg', 0, 1, '2: nhapEmailVaMatKhau()'),
        ('msg', 1, 2, '3: submitLogin(email, password)'),
        ('msg', 2, 3, '4: loadUserByUsername(email)'),
        ('self', 2, '5: authenticate(BCryptPasswordEncoder)'),
        ('self', 2, '6: generateJwtToken()'),
        ('ret', 2, 1, '7: setJwtCookieAndRedirect()')
    ]
    gen_robustness_seq("NguoiDung", "DangNhapUI", "AuthControllerLog", "Account / User", steps_9, "Hinh_2_20_Seq_Dang_nhap.png")

    gen_bce_class(
        ["moTrangDangNhap()", "nhapEmailVaMatKhau()", "hienThiThongBaoLoi()"],
        ["submitLogin()", "authenticate()", "generateJwtToken()", "handleLogout()"],
        "KhachHang",
        ["id: Long", "maKhachHang: String", "email: String", "matKhau: String", "hoVaTen: String", "trangThai: Integer"],
        ["getEmail()", "getMatKhau()", "getHoVaTen()", "getTrangThai()"],
        "Hinh_2_21_Class_Dang_nhap.png"
    )

    # 10. Đánh giá sân bóng
    steps_10 = [
        ('msg', 0, 1, '1: kichVaoDanhGiaSan(venueId)'),
        ('self', 1, '2: hienThiModalDanhGia()'),
        ('msg', 0, 1, '3: chonSoSaoVaVietNhanXet(rating, cmt)'),
        ('msg', 1, 2, '4: guiDanhGia(venueId, rating, cmt)'),
        ('msg', 2, 3, '5: saveDanhGia()'),
        ('ret', 2, 1, '6: hienThiThongBaoCamOn()')
    ]
    gen_robustness_seq("KhachHang", "DanhGiaUI", "VenueController", "DanhGia", steps_10, "Hinh_2_22_Seq_Danh_gia.png")

    gen_bce_class(
        ["kichVaoDanhGiaSan()", "chonSoSaoVaVietNhanXet()", "hienThiThongBaoCamOn()"],
        ["guiDanhGia()", "getDanhGiaByVenue()", "xoaDanhGiaSpam()"],
        "DanhGia",
        ["id: Long", "khachHangId: Long", "venueId: Long", "rating: Integer", "comment: String", "createdAt: Timestamp"],
        ["getRating()", "getComment()", "setRating()", "setComment()"],
        "Hinh_2_23_Class_Danh_gia.png"
    )

    # 11. Thống kê doanh thu & Xuất Excel
    steps_11 = [
        ('msg', 0, 1, '1: kichVaoThongKeDoanhThu()'),
        ('msg', 1, 2, '2: getBaoCaoDoanhThu(fromDate, toDate)'),
        ('msg', 2, 3, '3: calculateRevenueSummary()'),
        ('ret', 2, 1, '4: hienThiBieuDoDoanhThu()'),
        ('msg', 0, 1, '5: kichXuatBaoCaoExcel()'),
        ('msg', 1, 2, '6: exportRevenueToExcel()'),
        ('self', 2, '7: buildWorkbookApachePOI()'),
        ('ret', 2, 1, '8: taiTepExcelDoanhThu.xlsx()')
    ]
    gen_robustness_seq("Admin", "ThongKeUI", "ThongKeController", "HoaDon / POI", steps_11, "Hinh_2_24_Seq_Thong_ke_doanh_thu.png")

    gen_bce_class(
        ["kichVaoThongKeDoanhThu()", "kichXuatBaoCaoExcel()", "hienThiBieuDoDoanhThu()"],
        ["getBaoCaoDoanhThu()", "exportRevenueToExcel()", "buildWorkbookApachePOI()"],
        "HoaDon",
        ["id: Long", "maHoaDon: String", "ngayTao: Timestamp", "tongTien: BigDecimal", "loaiHoaDon: Integer", "trangThai: Integer"],
        ["getMaHoaDon()", "getTongTien()", "getNgayTao()", "getTrangThai()"],
        "Hinh_2_25_Class_Thong_ke_doanh_thu.png"
    )

if __name__ == "__main__":
    generate_seq_and_class()
