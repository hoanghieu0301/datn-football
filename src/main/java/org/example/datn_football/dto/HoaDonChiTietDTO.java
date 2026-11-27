package org.example.datn_football.dto;

import com.fasterxml.jackson.annotation.JsonFormat;
import jakarta.persistence.Temporal;
import jakarta.persistence.TemporalType;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import lombok.ToString;

import java.time.LocalDateTime;
import java.util.Date;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@ToString
@Builder
public class HoaDonChiTietDTO {

    private Integer id;
    private Integer idHoaDon;
    private String maHoaDon;
    private Integer idNhanVien;
    private String tenNhanVien;
    private String maNhanVien;
    private Integer idNhanVienHoaDon;
    private String tenNhanVienHoaDon;
    private String maNhanVienHoaDon;
    private String maHoaDonChiTiet;
    private Integer idSanCa;

    @Temporal(TemporalType.TIMESTAMP)
    @JsonFormat(shape = JsonFormat.Shape.STRING, pattern = "dd/MM/yyyy")
    private Date ngayTaoHoaDon;

    @Temporal(TemporalType.DATE)
    @JsonFormat(shape = JsonFormat.Shape.STRING, pattern = "dd/MM/yyyy")
    private Date ngayDenSan;

    private String ghiChu;
    private String trangThai;
    private String kieuNgayDat;
    private String tenSanBong;
    private String tenCa;
    private LocalDateTime thoiGianBatDauCa;
    private LocalDateTime thoiGianKetThucCa;
    private Integer idKhachHang;
    private String hoVaTenKhachHang;
    private String soDienThoaiKhachHang;
    private String emailKhachHang;
    private Boolean deletedAt;
    private String tenLoaiSan;
    private Double tongTien;
    private Double tienCocHdct;
    private Double tienGiamGia;
    private Double tongTienThucTe;
    private Integer idphieuGiamGia;
    private String maPhieuGiamGia;
    private String tenPhieuGiamGia;
    private Integer soLuongPhieuGianGia;
    private Float mucGiamPhieuGianGia;
    private Boolean hinhThucGiamGiaPhieuGianGia;
    private Float dieuKienSuDungPhieuGianGia;
    private Float giaTriToiDaPhieuGianGia;
    private Boolean doiTuongApDungPhieuGianGia;
    private Date ngayBatDauPhieuGianGia;
    private Date ngayKetThucPhieuGianGia;
    private String trangThaiPhieuGianGia;
    private Double giaSanCa;
    private Integer idVenue;
    private String tenVenue;
    private Integer idSport;
    private String tenSport;

    public Integer getId() { return id; }
    public void setId(Integer id) { this.id = id; }

    public Integer getIdHoaDon() { return idHoaDon; }
    public void setIdHoaDon(Integer idHoaDon) { this.idHoaDon = idHoaDon; }

    public String getMaHoaDon() { return maHoaDon; }
    public void setMaHoaDon(String maHoaDon) { this.maHoaDon = maHoaDon; }

    public Integer getIdNhanVien() { return idNhanVien; }
    public void setIdNhanVien(Integer idNhanVien) { this.idNhanVien = idNhanVien; }

    public String getTenNhanVien() { return tenNhanVien; }
    public void setTenNhanVien(String tenNhanVien) { this.tenNhanVien = tenNhanVien; }

    public String getMaNhanVien() { return maNhanVien; }
    public void setMaNhanVien(String maNhanVien) { this.maNhanVien = maNhanVien; }

    public Integer getIdNhanVienHoaDon() { return idNhanVienHoaDon; }
    public void setIdNhanVienHoaDon(Integer idNhanVienHoaDon) { this.idNhanVienHoaDon = idNhanVienHoaDon; }

    public String getTenNhanVienHoaDon() { return tenNhanVienHoaDon; }
    public void setTenNhanVienHoaDon(String tenNhanVienHoaDon) { this.tenNhanVienHoaDon = tenNhanVienHoaDon; }

    public String getMaNhanVienHoaDon() { return maNhanVienHoaDon; }
    public void setMaNhanVienHoaDon(String maNhanVienHoaDon) { this.maNhanVienHoaDon = maNhanVienHoaDon; }

    public String getMaHoaDonChiTiet() { return maHoaDonChiTiet; }
    public void setMaHoaDonChiTiet(String maHoaDonChiTiet) { this.maHoaDonChiTiet = maHoaDonChiTiet; }

    public Integer getIdSanCa() { return idSanCa; }
    public void setIdSanCa(Integer idSanCa) { this.idSanCa = idSanCa; }

    public Date getNgayTaoHoaDon() { return ngayTaoHoaDon; }
    public void setNgayTaoHoaDon(Date ngayTaoHoaDon) { this.ngayTaoHoaDon = ngayTaoHoaDon; }

    public Date getNgayDenSan() { return ngayDenSan; }
    public void setNgayDenSan(Date ngayDenSan) { this.ngayDenSan = ngayDenSan; }

    public String getGhiChu() { return ghiChu; }
    public void setGhiChu(String ghiChu) { this.ghiChu = ghiChu; }

    public String getTrangThai() { return trangThai; }
    public void setTrangThai(String trangThai) { this.trangThai = trangThai; }

    public String getKieuNgayDat() { return kieuNgayDat; }
    public void setKieuNgayDat(String kieuNgayDat) { this.kieuNgayDat = kieuNgayDat; }

    public String getTenSanBong() { return tenSanBong; }
    public void setTenSanBong(String tenSanBong) { this.tenSanBong = tenSanBong; }

    public String getTenCa() { return tenCa; }
    public void setTenCa(String tenCa) { this.tenCa = tenCa; }

    public LocalDateTime getThoiGianBatDauCa() { return thoiGianBatDauCa; }
    public void setThoiGianBatDauCa(LocalDateTime thoiGianBatDauCa) { this.thoiGianBatDauCa = thoiGianBatDauCa; }

    public LocalDateTime getThoiGianKetThucCa() { return thoiGianKetThucCa; }
    public void setThoiGianKetThucCa(LocalDateTime thoiGianKetThucCa) { this.thoiGianKetThucCa = thoiGianKetThucCa; }

    public Integer getIdKhachHang() { return idKhachHang; }
    public void setIdKhachHang(Integer idKhachHang) { this.idKhachHang = idKhachHang; }

    public String getHoVaTenKhachHang() { return hoVaTenKhachHang; }
    public void setHoVaTenKhachHang(String hoVaTenKhachHang) { this.hoVaTenKhachHang = hoVaTenKhachHang; }

    public String getSoDienThoaiKhachHang() { return soDienThoaiKhachHang; }
    public void setSoDienThoaiKhachHang(String soDienThoaiKhachHang) { this.soDienThoaiKhachHang = soDienThoaiKhachHang; }

    public String getEmailKhachHang() { return emailKhachHang; }
    public void setEmailKhachHang(String emailKhachHang) { this.emailKhachHang = emailKhachHang; }

    public Boolean getDeletedAt() { return deletedAt; }
    public void setDeletedAt(Boolean deletedAt) { this.deletedAt = deletedAt; }

    public String getTenLoaiSan() { return tenLoaiSan; }
    public void setTenLoaiSan(String tenLoaiSan) { this.tenLoaiSan = tenLoaiSan; }

    public Double getTongTien() { return tongTien; }
    public void setTongTien(Double tongTien) { this.tongTien = tongTien; }

    public Double getTienCocHdct() { return tienCocHdct; }
    public void setTienCocHdct(Double tienCocHdct) { this.tienCocHdct = tienCocHdct; }

    public Double getTienGiamGia() { return tienGiamGia; }
    public void setTienGiamGia(Double tienGiamGia) { this.tienGiamGia = tienGiamGia; }

    public Double getTongTienThucTe() { return tongTienThucTe; }
    public void setTongTienThucTe(Double tongTienThucTe) { this.tongTienThucTe = tongTienThucTe; }

    public Integer getIdphieuGiamGia() { return idphieuGiamGia; }
    public void setIdphieuGiamGia(Integer idphieuGiamGia) { this.idphieuGiamGia = idphieuGiamGia; }

    public String getMaPhieuGiamGia() { return maPhieuGiamGia; }
    public void setMaPhieuGiamGia(String maPhieuGiamGia) { this.maPhieuGiamGia = maPhieuGiamGia; }

    public String getTenPhieuGiamGia() { return tenPhieuGiamGia; }
    public void setTenPhieuGiamGia(String tenPhieuGiamGia) { this.tenPhieuGiamGia = tenPhieuGiamGia; }

    public Integer getSoLuongPhieuGianGia() { return soLuongPhieuGianGia; }
    public void setSoLuongPhieuGianGia(Integer soLuongPhieuGianGia) { this.soLuongPhieuGianGia = soLuongPhieuGianGia; }

    public Float getMucGiamPhieuGianGia() { return mucGiamPhieuGianGia; }
    public void setMucGiamPhieuGianGia(Float mucGiamPhieuGianGia) { this.mucGiamPhieuGianGia = mucGiamPhieuGianGia; }

    public Boolean getHinhThucGiamGiaPhieuGianGia() { return hinhThucGiamGiaPhieuGianGia; }
    public void setHinhThucGiamGiaPhieuGianGia(Boolean hinhThucGiamGiaPhieuGianGia) { this.hinhThucGiamGiaPhieuGianGia = hinhThucGiamGiaPhieuGianGia; }

    public Float getDieuKienSuDungPhieuGianGia() { return dieuKienSuDungPhieuGianGia; }
    public void setDieuKienSuDungPhieuGianGia(Float dieuKienSuDungPhieuGianGia) { this.dieuKienSuDungPhieuGianGia = dieuKienSuDungPhieuGianGia; }

    public Float getGiaTriToiDaPhieuGianGia() { return giaTriToiDaPhieuGianGia; }
    public void setGiaTriToiDaPhieuGianGia(Float giaTriToiDaPhieuGianGia) { this.giaTriToiDaPhieuGianGia = giaTriToiDaPhieuGianGia; }

    public Boolean getDoiTuongApDungPhieuGianGia() { return doiTuongApDungPhieuGianGia; }
    public void setDoiTuongApDungPhieuGianGia(Boolean doiTuongApDungPhieuGianGia) { this.doiTuongApDungPhieuGianGia = doiTuongApDungPhieuGianGia; }

    public Date getNgayBatDauPhieuGianGia() { return ngayBatDauPhieuGianGia; }
    public void setNgayBatDauPhieuGianGia(Date ngayBatDauPhieuGianGia) { this.ngayBatDauPhieuGianGia = ngayBatDauPhieuGianGia; }

    public Date getNgayKetThucPhieuGianGia() { return ngayKetThucPhieuGianGia; }
    public void setNgayKetThucPhieuGianGia(Date ngayKetThucPhieuGianGia) { this.ngayKetThucPhieuGianGia = ngayKetThucPhieuGianGia; }

    public String getTrangThaiPhieuGianGia() { return trangThaiPhieuGianGia; }
    public void setTrangThaiPhieuGianGia(String trangThaiPhieuGianGia) { this.trangThaiPhieuGianGia = trangThaiPhieuGianGia; }

    public Double getGiaSanCa() { return giaSanCa; }
    public void setGiaSanCa(Double giaSanCa) { this.giaSanCa = giaSanCa; }

    public Integer getIdVenue() { return idVenue; }
    public void setIdVenue(Integer idVenue) { this.idVenue = idVenue; }

    public String getTenVenue() { return tenVenue; }
    public void setTenVenue(String tenVenue) { this.tenVenue = tenVenue; }

    public Integer getIdSport() { return idSport; }
    public void setIdSport(Integer idSport) { this.idSport = idSport; }

    public String getTenSport() { return tenSport; }
    public void setTenSport(String tenSport) { this.tenSport = tenSport; }

    public String getGioDaSan() {
        if (thoiGianBatDauCa != null && thoiGianKetThucCa != null) {
            return String.format("%02d:%02d - %02d:%02d",
                    thoiGianBatDauCa.getHour(), thoiGianBatDauCa.getMinute(),
                    thoiGianKetThucCa.getHour(), thoiGianKetThucCa.getMinute());
        }
        return tenCa != null ? tenCa : "Tiêu chuẩn";
    }

    public String getNgayDenSanFormatted() {
        if (ngayDenSan != null) {
            java.text.SimpleDateFormat sdf = new java.text.SimpleDateFormat("dd/MM/yyyy");
            return sdf.format(ngayDenSan);
        }
        return "N/A";
    }

    public String getTongTienFormatted() {
        return tongTien != null ? String.format("%,.0f đ", tongTien) : "0 đ";
    }

    public String getTienCocHdctFormatted() {
        return tienCocHdct != null ? String.format("%,.0f đ", tienCocHdct) : "0 đ";
    }
}
