package org.example.datn_football.entity;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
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

import java.time.LocalDateTime;
import java.util.Date;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@Builder
@ToString
@Entity
@Table(name="hoa_don_chi_tiet")
public class HoaDonChiTiet {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @ManyToOne
    @JoinColumn(name = "id_hoa_don")
    private HoaDon hoaDon;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "id_phieu_giam_gia", nullable = false)
    private PhieuGiamGia phieuGiamGia;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "id_nhan_vien", nullable = false)
    private NhanVien nhanVien;

    @Column(name = "ma_hoa_don_chi_tiet")
    private String maHoaDonChiTiet;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "id_san_ca")
    private SanCa sanCa;

    @Column(name = "tong_tien")
    private Double tongTien;

    @Column(name = "tien_coc_hdct")
    private Double tienCocHdct;

    @Column(name = "tien_giam_gia")
    private Double tienGiamGia;

    @Column(name = "tong_tien_thuc_te")
    private Double tongTienThucTe;

    @Column(name = "kieu_ngay_dat")
    private String kieuNgayDat;

    @Column(name = "ghi_chu", length = 200)
    private String ghiChu;

    @Temporal(TemporalType.DATE)
    @Column(name = "ngay_den_san")
    private Date ngayDenSan;

    @CreationTimestamp
    @Column(name = "created_at")
    private LocalDateTime createdAt;

    @UpdateTimestamp
    @Column(name = "updated_at")
    private LocalDateTime updatedAt;

    @Column(name = "deleted_at")
    private Boolean deletedAt;

    @Column(name = "trang_thai", length = 100)
    private String trangThai;

    public Integer getId() { return id; }
    public void setId(Integer id) { this.id = id; }

    public HoaDon getHoaDon() { return hoaDon; }
    public void setHoaDon(HoaDon hoaDon) { this.hoaDon = hoaDon; }

    public PhieuGiamGia getPhieuGiamGia() { return phieuGiamGia; }
    public void setPhieuGiamGia(PhieuGiamGia phieuGiamGia) { this.phieuGiamGia = phieuGiamGia; }

    public NhanVien getNhanVien() { return nhanVien; }
    public void setNhanVien(NhanVien nhanVien) { this.nhanVien = nhanVien; }

    public String getMaHoaDonChiTiet() { return maHoaDonChiTiet; }
    public void setMaHoaDonChiTiet(String maHoaDonChiTiet) { this.maHoaDonChiTiet = maHoaDonChiTiet; }

    public SanCa getSanCa() { return sanCa; }
    public void setSanCa(SanCa sanCa) { this.sanCa = sanCa; }

    public Double getTongTien() { return tongTien; }
    public void setTongTien(Double tongTien) { this.tongTien = tongTien; }

    public Double getTienCocHdct() { return tienCocHdct; }
    public void setTienCocHdct(Double tienCocHdct) { this.tienCocHdct = tienCocHdct; }

    public Double getTienGiamGia() { return tienGiamGia; }
    public void setTienGiamGia(Double tienGiamGia) { this.tienGiamGia = tienGiamGia; }

    public Double getTongTienThucTe() { return tongTienThucTe; }
    public void setTongTienThucTe(Double tongTienThucTe) { this.tongTienThucTe = tongTienThucTe; }

    public String getKieuNgayDat() { return kieuNgayDat; }
    public void setKieuNgayDat(String kieuNgayDat) { this.kieuNgayDat = kieuNgayDat; }

    public String getGhiChu() { return ghiChu; }
    public void setGhiChu(String ghiChu) { this.ghiChu = ghiChu; }

    public Date getNgayDenSan() { return ngayDenSan; }
    public void setNgayDenSan(Date ngayDenSan) { this.ngayDenSan = ngayDenSan; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }

    public LocalDateTime getUpdatedAt() { return updatedAt; }
    public void setUpdatedAt(LocalDateTime updatedAt) { this.updatedAt = updatedAt; }

    public Boolean getDeletedAt() { return deletedAt; }
    public void setDeletedAt(Boolean deletedAt) { this.deletedAt = deletedAt; }

    public String getTrangThai() { return trangThai; }
    public void setTrangThai(String trangThai) { this.trangThai = trangThai; }
}
