package org.example.datn_football.repository;

import org.example.datn_football.entity.ChiTietHinhThucThanhToan;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.time.LocalDateTime;
import java.util.List;

@Repository
public interface ChiTietHinhThucThanhToanRepository extends JpaRepository<ChiTietHinhThucThanhToan,Integer> {
    @Query("SELECT c FROM ChiTietHinhThucThanhToan c WHERE c.hoaDonChiTiet.id = :idHoaDonChiTiet and c.deletedAt = false")
    List<ChiTietHinhThucThanhToan> findByIdHdct(@Param("idHoaDonChiTiet") int id);
    List<ChiTietHinhThucThanhToan> findByHoaDonChiTiet_Id(int hoaDonChiTietId);

    @Query(value = "SELECT * FROM duantotngiep.chi_tiet_hinh_thuc_thanh_toan WHERE id_nhan_vien = :id AND created_at = :createdAt", nativeQuery = true)
    List<ChiTietHinhThucThanhToan> findListByIdNhanVien(@Param("id") int id, @Param("createdAt")LocalDateTime createdAt);
}

