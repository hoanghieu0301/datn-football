package org.example.datn_football.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import lombok.ToString;

import java.sql.Date;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@ToString
@Builder
public class PhieuGiamGiaChiTietDTO {

    private int id;
    private Integer idKhachHang;
    private Integer idPhieuGiamGia;
    private String hoVaTenKhachHang;
    private Boolean trangThai;
    private Boolean doiTuongApDungPhieuGiamGia;
    private String emailKhachHang;
    private String soDienThoaiKhachHang;
    private String tenPhieuGiamGia;
    private String mucGiamPhieuGiamGia;
    private String maPhieuGiamGia;
    private String trangThaiPhieuGiamGia;
    private String hinhThucGiamGiaPhieuGiamGia;
    private Integer soLuongPhieuGiamGia;
    private Float giaTriToiDaPhieuGiamGia;
    private Date ngayBatDauPhieuGiamGia;
    private Date ngayKetThucPhieuGiamGia;
    private Boolean deletedAt;

    public int getId() { return id; }
    public void setId(int id) { this.id = id; }

    public Integer getIdKhachHang() { return idKhachHang; }
    public void setIdKhachHang(Integer idKhachHang) { this.idKhachHang = idKhachHang; }

    public Integer getIdPhieuGiamGia() { return idPhieuGiamGia; }
    public void setIdPhieuGiamGia(Integer idPhieuGiamGia) { this.idPhieuGiamGia = idPhieuGiamGia; }

    public String getHoVaTenKhachHang() { return hoVaTenKhachHang; }
    public void setHoVaTenKhachHang(String hoVaTenKhachHang) { this.hoVaTenKhachHang = hoVaTenKhachHang; }

    public Boolean getTrangThai() { return trangThai; }
    public void setTrangThai(Boolean trangThai) { this.trangThai = trangThai; }

    public Boolean getDoiTuongApDungPhieuGiamGia() { return doiTuongApDungPhieuGiamGia; }
    public void setDoiTuongApDungPhieuGiamGia(Boolean doiTuongApDungPhieuGiamGia) { this.doiTuongApDungPhieuGiamGia = doiTuongApDungPhieuGiamGia; }

    public String getEmailKhachHang() { return emailKhachHang; }
    public void setEmailKhachHang(String emailKhachHang) { this.emailKhachHang = emailKhachHang; }

    public String getSoDienThoaiKhachHang() { return soDienThoaiKhachHang; }
    public void setSoDienThoaiKhachHang(String soDienThoaiKhachHang) { this.soDienThoaiKhachHang = soDienThoaiKhachHang; }

    public String getTenPhieuGiamGia() { return tenPhieuGiamGia; }
    public void setTenPhieuGiamGia(String tenPhieuGiamGia) { this.tenPhieuGiamGia = tenPhieuGiamGia; }

    public String getMucGiamPhieuGiamGia() { return mucGiamPhieuGiamGia; }
    public void setMucGiamPhieuGiamGia(String mucGiamPhieuGiamGia) { this.mucGiamPhieuGiamGia = mucGiamPhieuGiamGia; }

    public String getMaPhieuGiamGia() { return maPhieuGiamGia; }
    public void setMaPhieuGiamGia(String maPhieuGiamGia) { this.maPhieuGiamGia = maPhieuGiamGia; }

    public String getTrangThaiPhieuGiamGia() { return trangThaiPhieuGiamGia; }
    public void setTrangThaiPhieuGiamGia(String trangThaiPhieuGiamGia) { this.trangThaiPhieuGiamGia = trangThaiPhieuGiamGia; }

    public String getHinhThucGiamGiaPhieuGiamGia() { return hinhThucGiamGiaPhieuGiamGia; }
    public void setHinhThucGiamGiaPhieuGiamGia(String hinhThucGiamGiaPhieuGiamGia) { this.hinhThucGiamGiaPhieuGiamGia = hinhThucGiamGiaPhieuGiamGia; }

    public Integer getSoLuongPhieuGiamGia() { return soLuongPhieuGiamGia; }
    public void setSoLuongPhieuGiamGia(Integer soLuongPhieuGiamGia) { this.soLuongPhieuGiamGia = soLuongPhieuGiamGia; }

    public Float getGiaTriToiDaPhieuGiamGia() { return giaTriToiDaPhieuGiamGia; }
    public void setGiaTriToiDaPhieuGiamGia(Float giaTriToiDaPhieuGiamGia) { this.giaTriToiDaPhieuGiamGia = giaTriToiDaPhieuGiamGia; }

    public Date getNgayBatDauPhieuGiamGia() { return ngayBatDauPhieuGiamGia; }
    public void setNgayBatDauPhieuGiamGia(Date ngayBatDauPhieuGiamGia) { this.ngayBatDauPhieuGiamGia = ngayBatDauPhieuGiamGia; }

    public Date getNgayKetThucPhieuGiamGia() { return ngayKetThucPhieuGiamGia; }
    public void setNgayKetThucPhieuGiamGia(Date ngayKetThucPhieuGiamGia) { this.ngayKetThucPhieuGiamGia = ngayKetThucPhieuGiamGia; }

    public Boolean getDeletedAt() { return deletedAt; }
    public void setDeletedAt(Boolean deletedAt) { this.deletedAt = deletedAt; }
}
