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
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import lombok.ToString;
import org.hibernate.annotations.CreationTimestamp;
import org.hibernate.annotations.UpdateTimestamp;

import java.time.LocalDateTime;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@Builder
@ToString
@Entity
@Table(name="san_ca")
public class SanCa {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @ManyToOne(fetch=FetchType.LAZY)
    @JoinColumn(name = "id_ca", nullable = false)
    private Ca ca;

    @ManyToOne(fetch=FetchType.LAZY)
    @JoinColumn(name = "id_san_bong", nullable = false)
    private SanBong sanBong;

    @ManyToOne(fetch=FetchType.LAZY)
    @JoinColumn(name = "id_ngay_trong_tuan", nullable = false)
    private NgayTrongTuan ngayTrongTuan;

    @Column(name = "gia")
    private Double gia;

    @Column(name = "trang_thai", length = 50)
    private String trangThai;

    @CreationTimestamp
    @Column(name = "created_at", nullable = false, updatable = false)
    private LocalDateTime createdAt;

    @UpdateTimestamp
    @Column(name = "updated_at", nullable = false)
    private LocalDateTime updatedAt;

    @Column(name = "deleted_at", columnDefinition = "BIT(1) DEFAULT 0")
    private boolean deletedAt;

    public Integer getId() { return id; }
    public void setId(Integer id) { this.id = id; }

    public Ca getCa() { return ca; }
    public void setCa(Ca ca) { this.ca = ca; }

    public SanBong getSanBong() { return sanBong; }
    public void setSanBong(SanBong sanBong) { this.sanBong = sanBong; }

    public NgayTrongTuan getNgayTrongTuan() { return ngayTrongTuan; }
    public void setNgayTrongTuan(NgayTrongTuan ngayTrongTuan) { this.ngayTrongTuan = ngayTrongTuan; }

    public Double getGia() { return gia; }
    public void setGia(Double gia) { this.gia = gia; }

    public String getTrangThai() { return trangThai; }
    public void setTrangThai(String trangThai) { this.trangThai = trangThai; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }

    public LocalDateTime getUpdatedAt() { return updatedAt; }
    public void setUpdatedAt(LocalDateTime updatedAt) { this.updatedAt = updatedAt; }

    public boolean isDeletedAt() { return deletedAt; }
    public void setDeletedAt(boolean deletedAt) { this.deletedAt = deletedAt; }
}
