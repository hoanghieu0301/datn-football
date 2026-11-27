package org.example.datn_football.service.Imp;

import org.example.datn_football.config.VNPay.EmailService;
import org.example.datn_football.config.security.CookieUtils;
import org.example.datn_football.config.security.jwt.JwtUtils;
import org.example.datn_football.dto.*;
import org.example.datn_football.entity.HoaDon;
import org.example.datn_football.entity.HoaDonChiTiet;
import org.example.datn_football.entity.KhachHang;
import org.example.datn_football.entity.NhanVien;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.*;
import org.example.datn_football.service.HoaDonService;
import jakarta.servlet.http.HttpServletRequest;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.Pageable;
import org.springframework.data.repository.query.Param;
import org.springframework.data.rest.webmvc.ResourceNotFoundException;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Service;

import java.security.SecureRandom;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.Collections;
import java.util.Date;
import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

@Service
public class HoaDonServiceImp implements HoaDonService {

    @Autowired
    private HoaDonChiTietRepository hoaDonChiTietRepository;

    @Autowired
    private JwtUtils jwtUtils;

    private NhanVienReposity nhanVienReposity;

    private PhieuGiamGiaRepository phieuGiamGiaRepository;

    private KhachHangRepository khachHangRepository;

    private ModelMapper modelMapper;

    private final EmailService emailService;

    private final HoaDonRepository hoaDonRepository;

    @Autowired
    public HoaDonServiceImp(NhanVienReposity nhanVienReposity,
                            PhieuGiamGiaRepository phieuGiamGiaRepository, KhachHangRepository khachHangRepository,
                            HoaDonRepository hoaDonRepository, EmailService emailService,ModelMapper modelMapper) {
        this.nhanVienReposity = nhanVienReposity;
        this.phieuGiamGiaRepository = phieuGiamGiaRepository;
        this.khachHangRepository = khachHangRepository;
        this.hoaDonRepository = hoaDonRepository;
        this.emailService = emailService;
        this.modelMapper = modelMapper;
    }

    @Override
    public List<HoaDonDTO> getAll() {
        return hoaDonRepository.findAll().stream()
                .map((hoaDon) -> modelMapper.map(hoaDon, HoaDonDTO.class)).collect(Collectors.toList());
    }

    @Override
    public List<HoaDonDTO> getAllJoinFetch() {
        return hoaDonRepository.getAllJoinFetch().stream()
                .map((hoaDon) -> modelMapper.map(hoaDon, HoaDonDTO.class)).collect(Collectors.toList());
    }

    @Override
    public HoaDonDTO getOne(Integer id) {
        HoaDon hoaDon = hoaDonRepository.findByIdWithKhachHang(id);
        if (hoaDon == null) {
            hoaDon = hoaDonRepository.findById(id).orElseThrow(() ->
                    new ResourceNotfound("Không tồn tại id: " + id));
        }
        HoaDonDTO dto = modelMapper.map(hoaDon, HoaDonDTO.class);
        if (hoaDon.getKhachHang() != null) {
            dto.setIdKhachHang(hoaDon.getKhachHang().getId());
            dto.setHoVaTenKhachHang(hoaDon.getKhachHang().getHoVaTen());
            dto.setSoDienThoaiKhachHang(hoaDon.getKhachHang().getSoDienThoai());
            dto.setEmailKhachHang(hoaDon.getKhachHang().getEmail());
        }
        if (hoaDon.getNhanVien() != null) {
            dto.setIdNhanVien(hoaDon.getNhanVien().getId());
            dto.setMaNhanVien(hoaDon.getNhanVien().getMaNhanVien());
            dto.setTenNhanVien(hoaDon.getNhanVien().getTenNhanVien());
        }
        return dto;
    }

    @Override
    public HoaDonDTO save(HoaDonDTO hoaDonDTO) {
        // Tìm khách hàng theo ID
        KhachHang khachHang = khachHangRepository.findById(hoaDonDTO.getIdKhachHang())
                .orElseThrow(() -> new RuntimeException("Khách hàng không tồn tại với ID: " + hoaDonDTO.getIdKhachHang()));

        // Khởi tạo đối tượng NhanVien
        NhanVien nhanVien = null;
        HoaDon hoaDon = modelMapper.map(hoaDonDTO, HoaDon.class);

        // Kiểm tra điều kiện trước khi tìm nhân viên
        if (hoaDonDTO.getIdNhanVien() != null) {
            nhanVien = nhanVienReposity.findById(hoaDonDTO.getIdNhanVien())
                    .orElseThrow(() -> new RuntimeException("Nhân viên không tồn tại với ID: " + hoaDonDTO.getIdNhanVien()));
            hoaDon.setTrangThai("Chờ thanh toán");
            hoaDon.setLoai(hoaDonDTO.getLoai() != null ? hoaDonDTO.getLoai() : true);
        } else {
            hoaDon.setTrangThai("Chờ đặt cọc");
            hoaDon.setLoai(hoaDonDTO.getLoai() != null ? hoaDonDTO.getLoai() : false);
        }

        hoaDon.setMaHoaDon(generateMaHoaDon());
        hoaDon.setId(hoaDonDTO.getId());
        // Thiết lập trạng thái dựa trên idNhanVien
        Date now = Date.from(Instant.now());
        hoaDon.setKhachHang(khachHang);
        hoaDon.setTongTienSan(hoaDonDTO.getTongTienSan());
        hoaDon.setTongTien(hoaDonDTO.getTongTien());
        hoaDon.setTienCoc(hoaDonDTO.getTienCoc());
        hoaDon.setNhanVien(nhanVien); // Nếu nhân viên null thì set null
        hoaDon.setNgayTao(now);
        hoaDon.setDeletedAt(false);

        HoaDon hoaDonSave = hoaDonRepository.save(hoaDon);

        HoaDonDTO res = modelMapper.map(hoaDonSave, HoaDonDTO.class);
        if (hoaDonSave.getKhachHang() != null) {
            res.setIdKhachHang(hoaDonSave.getKhachHang().getId());
            res.setHoVaTenKhachHang(hoaDonSave.getKhachHang().getHoVaTen());
            res.setSoDienThoaiKhachHang(hoaDonSave.getKhachHang().getSoDienThoai());
            res.setEmailKhachHang(hoaDonSave.getKhachHang().getEmail());
        }
        return res;
    }


    @Override
    public void updateThanhToan(Integer idHoaDonChiTiet) {
        HoaDonChiTiet hoaDonChiTiet = hoaDonChiTietRepository.findById(idHoaDonChiTiet).orElseThrow();
        HoaDon hoaDon = hoaDonRepository.findById(hoaDonChiTiet.getHoaDon().getId())
                .orElseThrow(() -> new RuntimeException("Khách hàng không tồn tại với ID: " + hoaDonChiTiet.getHoaDon().getId()));
        // Kiểm tra xem HoaDon có tồn tại hay không
        if (hoaDon != null) {
//            // Thực hiện các thao tác như tính toán tiền sân, tiền cọc...
//            float tienSan = Float.parseFloat(hoaDonChiTiet.getTienSan());
//            float tienCoc = tienSan * 0.5f;
//            float tienConLai = hoaDon.getTongTien() - tienCoc;
//
//            if (tienConLai > 0) {
//                hoaDon.setTrangThai("Đã hoàn thành 1 phần");
//            } else {
//                hoaDon.setTrangThai("Đã hoàn thành");
//                tienConLai = 0;
//            }
//
//            hoaDon.setTienCoc(tienCoc);
//            hoaDon.setTienConLai(tienConLai);
//
//            // Lưu hóa đơn đã cập nhật vào cơ sở dữ liệu
//            hoaDonRepository.save(hoaDon);

        }
    }


    private String generateMaHoaDon() {
        String PREFIX = "HD";
        String CHARACTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
        int RANDOM_PART_LENGTH = 8; // Độ dài của phần ngẫu nhiên, để tổng độ dài là 10
        SecureRandom RANDOM = new SecureRandom();
        StringBuilder sb = new StringBuilder(PREFIX);
        for (int i = 0; i < RANDOM_PART_LENGTH; i++) {
            int index = RANDOM.nextInt(CHARACTERS.length());
            sb.append(CHARACTERS.charAt(index));
        }
        return sb.toString();
    }

    @Override
    public HoaDonDTO update(Integer id, HoaDonDTO hoaDonDTO) {
        return null;
    }

    @Override
    public void delete(Integer id) {

    }

    @Override
    public void deletedAt(Integer id) {

    }

    @Override
    public List<HoaDonDTO> getHDforNV(int id) {
        LocalDate today = LocalDate.now();
        List<HoaDon> list = hoaDonRepository.findByIdNV(id,today);
        if (!list.isEmpty()){
            return hoaDonRepository.findByIdNV(id,today).stream().map(hoaDon -> modelMapper.map(hoaDon,HoaDonDTO.class)).toList();
        }
        return null;
    }


    @Override
    public Page<HoaDonDTO> searchAndFilter(@Param("loai") Boolean loai,
                                           @Param("trangThai") String trangThai,
                                           @Param("keyword") String keyword,
                                           @Param("tongTienMin") Float tongTienMin,
                                           @Param("tongTienMax") Float tongTienMax,
                                           @Param("ngayTaoMin") LocalDateTime ngayTaoMin,
                                           @Param("ngayTaoMax") LocalDateTime ngayTaoMax,
                                           Pageable pageable) {
        // Chuẩn hóa trangThai tìm kiếm (hỗ trợ cả có dấu và không dấu từ giao diện tab)
        if (trangThai != null && !trangThai.trim().isEmpty()) {
            String lower = trangThai.toLowerCase().trim();
            if (lower.equals("da thanh toan") || lower.equals("đã thanh toán") || lower.equals("da hoan thanh") || lower.equals("đã hoàn thành")) {
                trangThai = "%thanh toán%";
            } else if (lower.equals("da thanh toan mot phan") || lower.equals("đã thanh toán một phần") || lower.equals("da hoan thanh mot phan") || lower.equals("đã hoàn thành một phần")) {
                trangThai = "%thanh toán một phần%";
            } else if (lower.equals("da huy") || lower.equals("đã hủy") || lower.equals("đã huỷ")) {
                trangThai = "%hủy%";
            } else if (lower.equals("cho thanh toan") || lower.equals("chờ thanh toán")) {
                trangThai = "%Chờ thanh toán%";
            } else if (lower.equals("da hoan tien coc") || lower.equals("đã hoàn tiền cọc")) {
                trangThai = "%hoàn tiền cọc%";
            }
        }

        List<HoaDon> hoaDonList = hoaDonRepository.searchAndFilter(loai, trangThai, keyword, tongTienMin, tongTienMax, ngayTaoMin, ngayTaoMax);

        // Phân trang thủ công
        int pageSize = pageable.getPageSize();
        int currentPage = pageable.getPageNumber();
        int startItem = currentPage * pageSize;
        List<HoaDon> list;

        if (hoaDonList.size() < startItem) {
            list = Collections.emptyList();
        } else {
            int toIndex = Math.min(startItem + pageSize, hoaDonList.size());
            list = hoaDonList.subList(startItem, toIndex);
        }

        List<HoaDonDTO> hoaDonDTOList = list.stream()
                .map(hoaDon -> {
                    HoaDonDTO dto = modelMapper.map(hoaDon, HoaDonDTO.class);
                    if (hoaDon.getNhanVien() != null) {
                        dto.setIdNhanVien(hoaDon.getNhanVien().getId());
                        dto.setMaNhanVien(hoaDon.getNhanVien().getMaNhanVien());
                        dto.setTenNhanVien(hoaDon.getNhanVien().getTenNhanVien());
                    } else {
                        dto.setMaNhanVien("---");
                        dto.setTenNhanVien("---");
                    }
                    if (hoaDon.getKhachHang() != null) {
                        dto.setIdKhachHang(hoaDon.getKhachHang().getId());
                        dto.setHoVaTenKhachHang(hoaDon.getKhachHang().getHoVaTen());
                        dto.setSoDienThoaiKhachHang(hoaDon.getKhachHang().getSoDienThoai());
                        dto.setEmailKhachHang(hoaDon.getKhachHang().getEmail());
                    }
                    return dto;
                })
                .collect(Collectors.toList());

        return new PageImpl<>(hoaDonDTOList, pageable, hoaDonList.size());
    }
    @Override
    public void updateTrangThaiHoaDon(Integer idHoaDon, String trangThai) {
        HoaDon hoaDon = hoaDonRepository.findById(idHoaDon)
                .orElseThrow(() -> new ResourceNotFoundException("Không tìm thấy hóa đơn với id " + idHoaDon));
        hoaDon.setTrangThai(trangThai);
        hoaDonRepository.save(hoaDon);
    }

    @Override
    @org.springframework.transaction.annotation.Transactional
    public HoaDonDTO huyLichDat(Integer id) {
        HoaDon hoaDon = hoaDonRepository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Không tìm thấy hóa đơn với id " + id));
        hoaDon.setTrangThai("Đã hủy");
        hoaDonRepository.save(hoaDon);

        // Đồng bộ hủy tất cả các hóa đơn chi tiết thuộc hóa đơn này để giải phóng sân
        List<HoaDonChiTiet> details = hoaDonChiTietRepository.searchFromHoaDon(id);
        if (details != null && !details.isEmpty()) {
            for (HoaDonChiTiet dt : details) {
                dt.setTrangThai("Đã hủy");
                dt.setDeletedAt(true);
            }
            hoaDonChiTietRepository.saveAll(details);
        }

        return modelMapper.map(hoaDon, HoaDonDTO.class);
    }

    @Async
    @Override
    public void sendInvoiceEmail(HoaDonDTO hoaDonDTO, List<HoaDonChiTietDTO> hoaDonChiTietList) {
        emailService.sendInvoiceEmail(hoaDonDTO, hoaDonChiTietList);
    }

    @Override
    public NhanVienDTO getNhanVienTrongCa(HttpServletRequest request) {
        String token = CookieUtils.getCookie(request, "authToken");
        NhanVien nv = null;
        if (token != null && jwtUtils.validateJwtToken(token) && jwtUtils.checkBlackList(token)) {
            String username = jwtUtils.getUserNameFromJwtToken(token);
            nv = nhanVienReposity.findByUsername(username);
            if (nv == null) {
                nv = nhanVienReposity.findByMaNhanVien(username);
            }
        }
        // Nếu là tài khoản Admin hoặc không tìm thấy theo username, lấy nhân viên active đầu tiên trong hệ thống
        if (nv == null) {
            nv = nhanVienReposity.findAllActive().stream().findFirst()
                    .orElseGet(() -> nhanVienReposity.findAll().stream().findFirst().orElse(null));
        }
        if (nv != null) {
            return modelMapper.map(nv, NhanVienDTO.class);
        }
        return null;
    }

    @Override
    public Page<HoaDonDTO> phanTrang(Pageable pageable) {
        List<HoaDon> hoaDonList = hoaDonRepository.getAllJoinFetch();

        // Phân trang thủ công
        int pageSize = pageable.getPageSize();
        int currentPage = pageable.getPageNumber();
        int startItem = currentPage * pageSize;
        List<HoaDon> list;

        if (hoaDonList.size() < startItem) {
            list = Collections.emptyList();
        } else {
            int toIndex = Math.min(startItem + pageSize, hoaDonList.size());
            list = hoaDonList.subList(startItem, toIndex);
        }

        List<HoaDonDTO> hoaDonDTOList = list.stream()
                .map(hoaDon -> modelMapper.map(hoaDon, HoaDonDTO.class))
                .collect(Collectors.toList());

        return new PageImpl<>(hoaDonDTOList, pageable, hoaDonList.size());
    }


}
