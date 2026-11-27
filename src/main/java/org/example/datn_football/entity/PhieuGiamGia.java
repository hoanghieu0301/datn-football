package org.example.datn_football.entity;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Table;
import jakarta.persistence.Temporal;
import jakarta.persistence.TemporalType;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import lombok.ToString;
import org.hibernate.annotations.CreationTimestamp;
import org.hibernate.annotations.UpdateTimestamp;

import java.sql.Date;
import java.time.LocalDateTime;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@Builder
@ToString
@Entity
@JsonIgnoreProperties(ignoreUnknown = true)
@Table(name = "phieu_giam_gia")
public class PhieuGiamGia {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private int id;

    @Column(name = "ma_phieu_giam_gia", length = 100)
    private String maPhieuGiamGia;

    @Column(name = "ten_phieu_giam_gia", length = 100)
    private String tenPhieuGiamGia;

    @Column(name = "so_luong", length = 100)
    private Integer soLuong;

    @Column(name = "muc_giam", length = 100)
    private Float mucGiam;

    @Column(name = "hinh_thuc_giam_gia")
    private Boolean hinhThucGiamGia;

    @Column(name = "dieu_kien_su_dung", length = 100)
    private Float dieuKienSuDung;

    @Column(name = "gia_tri_toi_da", length = 100)
    private Float giaTriToiDa;

    @Column(name = "doi_tuong_ap_dung", length = 100)
    private Boolean doiTuongApDung;

    @Column(name = "ngay_bat_dau")
    @Temporal(TemporalType.DATE)
    private Date ngayBatDau;

    @Column(name = "ngay_ket_thuc")
    @Temporal(TemporalType.DATE)
    private Date ngayKetThuc;

    @Column(name = "trang_thai")
    private String trangThai;

    @Column(name = "ghi_chu")
    private String ghiChu;

    @CreationTimestamp
    @Column(name = "created_at", nullable = false, updatable = false)
    private LocalDateTime createdAt;

    @UpdateTimestamp
    @Column(name = "updated_at", nullable = false)
    private LocalDateTime updatedAt;

    @Column(name = "deleted_at")
    private Boolean deletedAt;

    public int getId() { return id; }
    public void setId(int id) { this.id = id; }

    public String getMaPhieuGiamGia() { return maPhieuGiamGia; }
    public void setMaPhieuGiamGia(String maPhieuGiamGia) { this.maPhieuGiamGia = maPhieuGiamGia; }

    public String getTenPhieuGiamGia() { return tenPhieuGiamGia; }
    public void setTenPhieuGiamGia(String tenPhieuGiamGia) { this.tenPhieuGiamGia = tenPhieuGiamGia; }

    public Integer getSoLuong() { return soLuong; }
    public void setSoLuong(Integer soLuong) { this.soLuong = soLuong; }

    public Float getMucGiam() { return mucGiam; }
    public void setMucGiam(Float mucGiam) { this.mucGiam = mucGiam; }

    public Boolean getHinhThucGiamGia() { return hinhThucGiamGia; }
    public void setHinhThucGiamGia(Boolean hinhThucGiamGia) { this.hinhThucGiamGia = hinhThucGiamGia; }

    public Float getDieuKienSuDung() { return dieuKienSuDung; }
    public void setDieuKienSuDung(Float dieuKienSuDung) { this.dieuKienSuDung = dieuKienSuDung; }

    public Float getGiaTriToiDa() { return giaTriToiDa; }
    public void setGiaTriToiDa(Float giaTriToiDa) { this.giaTriToiDa = giaTriToiDa; }

    public Boolean getDoiTuongApDung() { return doiTuongApDung; }
    public void setDoiTuongApDung(Boolean doiTuongApDung) { this.doiTuongApDung = doiTuongApDung; }

    public Date getNgayBatDau() { return ngayBatDau; }
    public void setNgayBatDau(Date ngayBatDau) { this.ngayBatDau = ngayBatDau; }

    public Date getNgayKetThuc() { return ngayKetThuc; }
    public void setNgayKetThuc(Date ngayKetThuc) { this.ngayKetThuc = ngayKetThuc; }

    public String getTrangThai() { return trangThai; }
    public void setTrangThai(String trangThai) { this.trangThai = trangThai; }

    public String getGhiChu() { return ghiChu; }
    public void setGhiChu(String ghiChu) { this.ghiChu = ghiChu; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }

    public LocalDateTime getUpdatedAt() { return updatedAt; }
    public void setUpdatedAt(LocalDateTime updatedAt) { this.updatedAt = updatedAt; }

    public Boolean getDeletedAt() { return deletedAt; }
    public void setDeletedAt(Boolean deletedAt) { this.deletedAt = deletedAt; }
}
