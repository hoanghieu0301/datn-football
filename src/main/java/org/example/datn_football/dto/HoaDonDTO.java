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

import java.util.Date;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@ToString
@Builder
public class HoaDonDTO {

    private int id;
    private Integer idNhanVien;
    private String tenNhanVien;
    private String maNhanVien;
    private Integer idPhieuGiamGia;
    private Integer idKhachHang;
    private String maHoaDon;
    private String hoVaTenKhachHang;
    private String soDienThoaiKhachHang;
    private String emailKhachHang;
    private Boolean loai;

    @Temporal(TemporalType.DATE)
    @JsonFormat(shape = JsonFormat.Shape.STRING, pattern = "dd/MM/yyyy")
    private Date ngayTao;

    private String ghiChu;
    private String trangThai;
    private Double tongTienSan;
    private Double tienCoc;
    private Double tongTien;

    public int getId() { return id; }
    public void setId(int id) { this.id = id; }

    public Integer getIdNhanVien() { return idNhanVien; }
    public void setIdNhanVien(Integer idNhanVien) { this.idNhanVien = idNhanVien; }

    public String getTenNhanVien() { return tenNhanVien; }
    public void setTenNhanVien(String tenNhanVien) { this.tenNhanVien = tenNhanVien; }

    public String getMaNhanVien() { return maNhanVien; }
    public void setMaNhanVien(String maNhanVien) { this.maNhanVien = maNhanVien; }

    public Integer getIdPhieuGiamGia() { return idPhieuGiamGia; }
    public void setIdPhieuGiamGia(Integer idPhieuGiamGia) { this.idPhieuGiamGia = idPhieuGiamGia; }

    public Integer getIdKhachHang() { return idKhachHang; }
    public void setIdKhachHang(Integer idKhachHang) { this.idKhachHang = idKhachHang; }

    public String getMaHoaDon() { return maHoaDon; }
    public void setMaHoaDon(String maHoaDon) { this.maHoaDon = maHoaDon; }

    public String getHoVaTenKhachHang() { return hoVaTenKhachHang; }
    public void setHoVaTenKhachHang(String hoVaTenKhachHang) { this.hoVaTenKhachHang = hoVaTenKhachHang; }

    public String getSoDienThoaiKhachHang() { return soDienThoaiKhachHang; }
    public void setSoDienThoaiKhachHang(String soDienThoaiKhachHang) { this.soDienThoaiKhachHang = soDienThoaiKhachHang; }

    public String getEmailKhachHang() { return emailKhachHang; }
    public void setEmailKhachHang(String emailKhachHang) { this.emailKhachHang = emailKhachHang; }

    public Boolean getLoai() { return loai; }
    public void setLoai(Boolean loai) { this.loai = loai; }

    public Date getNgayTao() { return ngayTao; }
    public void setNgayTao(Date ngayTao) { this.ngayTao = ngayTao; }

    public String getGhiChu() { return ghiChu; }
    public void setGhiChu(String ghiChu) { this.ghiChu = ghiChu; }

    public String getTrangThai() { return trangThai; }
    public void setTrangThai(String trangThai) { this.trangThai = trangThai; }

    public Double getTongTienSan() { return tongTienSan; }
    public void setTongTienSan(Double tongTienSan) { this.tongTienSan = tongTienSan; }

    public Double getTienCoc() { return tienCoc; }
    public void setTienCoc(Double tienCoc) { this.tienCoc = tienCoc; }

    public Double getTongTien() { return tongTien; }
    public void setTongTien(Double tongTien) { this.tongTien = tongTien; }

    public String getNgayTaoFormatted() {
        if (ngayTao != null) {
            java.text.SimpleDateFormat sdf = new java.text.SimpleDateFormat("dd/MM/yyyy HH:mm");
            sdf.setTimeZone(java.util.TimeZone.getTimeZone("Asia/Ho_Chi_Minh"));
            return sdf.format(ngayTao);
        }
        return "";
    }

    public String getTongTienSanFormatted() {
        double val = tongTienSan != null ? tongTienSan : (tongTien != null ? tongTien : 0);
        return String.format("%,.0f đ", val);
    }

    public String getTienCocFormatted() {
        return tienCoc != null ? String.format("%,.0f đ", tienCoc) : "0 đ";
    }

    public String getTienConLaiFormatted() {
        double total = tongTienSan != null ? tongTienSan : (tongTien != null ? tongTien : 0);
        double coc = tienCoc != null ? tienCoc : 0;
        double remain = Math.max(0, total - coc);
        return String.format("%,.0f đ", remain);
    }
}
