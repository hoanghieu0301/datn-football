package org.example.datn_football.repository;

import org.example.datn_football.entity.HoaDon;
import org.example.datn_football.entity.HoaDonChiTiet;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import java.sql.Date;
import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

@Repository
public interface HoaDonChiTietRepository extends JpaRepository<HoaDonChiTiet, Integer> {
    @Query("SELECT hdct FROM HoaDonChiTiet hdct " +
            "JOIN FETCH hdct.hoaDon " +
            "JOIN FETCH hdct.sanCa " +
            "JOIN FETCH hdct.sanCa.sanBong " +
            "JOIN FETCH hdct.sanCa.ca " +
            "JOIN FETCH hdct.sanCa.ngayTrongTuan ")
    List<HoaDonChiTiet> getAllJoinFetch();

    @Query("SELECT hdct FROM HoaDonChiTiet hdct " +
            "JOIN FETCH hdct.hoaDon hd " +
            "LEFT JOIN FETCH hd.khachHang " +
            "JOIN FETCH hdct.sanCa sc " +
            "JOIN FETCH sc.sanBong " +
            "JOIN FETCH sc.ca " +
            "WHERE hd.id = :idHoaDon")
    List<HoaDonChiTiet> searchFromHoaDon(@Param("idHoaDon") Integer idHoaDon);

    @Query("SELECT hdct FROM HoaDonChiTiet hdct " +
            "JOIN FETCH hdct.hoaDon hd " +
            "JOIN FETCH hd.khachHang kh " +
            "JOIN FETCH hdct.sanCa sc " +
            "JOIN FETCH sc.sanBong sb " +
            "JOIN FETCH sc.ca c " +
            "JOIN FETCH sc.ngayTrongTuan nt " +
            "WHERE hdct.trangThai = :trangThai " +
            "AND hdct.ngayDenSan = CURRENT_DATE " +
            "AND (hdct.deletedAt = false OR hdct.deletedAt IS NULL) " +
            "AND (hd.deletedAt = false OR hd.deletedAt IS NULL) " +
            "AND (hd.trangThai NOT LIKE '%hủy%' AND hd.trangThai NOT LIKE '%huỷ%') " +
            "AND (:venueId IS NULL OR sb.venue.id = :venueId) " +
            "AND (:keyWord IS NULL OR kh.soDienThoai LIKE %:keyWord% " +
            "OR hdct.maHoaDonChiTiet LIKE %:keyWord% " +
            "OR kh.hoVaTen LIKE %:keyWord% " +
            "OR kh.email LIKE %:keyWord%)")
    Page<HoaDonChiTiet> findByTrangThai(@Param("trangThai") String trangThai,
                                        @Param("keyWord") String keyWord,
                                        @Param("venueId") Integer venueId,
                                        Pageable pageable);

    @Query("SELECT hdct FROM HoaDonChiTiet hdct " +
            "JOIN FETCH hdct.hoaDon hd " +
            "JOIN FETCH hd.khachHang kh " +
            "JOIN FETCH hdct.sanCa sc " +
            "JOIN FETCH sc.sanBong sb " +
            "JOIN FETCH sc.ca c " +
            "JOIN FETCH sc.ngayTrongTuan nt " +
            "WHERE hdct.id = :id")
    HoaDonChiTiet findHoaDonChiTietById(@Param("id") Integer id);

    @Query("SELECT hdct FROM HoaDonChiTiet hdct " +
            "JOIN FETCH hdct.hoaDon hd " +
            "JOIN FETCH hd.khachHang kh " +
            "JOIN FETCH hdct.sanCa sc " +
            "JOIN FETCH sc.sanBong sb " +
            "JOIN FETCH sc.ca c " +
            "JOIN FETCH sc.ngayTrongTuan nt " +
            "WHERE kh.id = :id")
    List<HoaDonChiTiet> findHoaDonChiTietByIdKhachHang(@Param("id") Integer id);

    @Modifying
    @Transactional
    @Query("update HoaDonChiTiet hdct set hdct.trangThai='Đang hoạt động'  where hdct.id=:id")
    void updateTrangThai(Integer id);

    @Modifying
    @Transactional
    @Query("update HoaDonChiTiet hdct set hdct.trangThai='Đã thanh toán' where hdct.id=:id")
    void updateTrangThaiThanhToan(Integer id);

    @Modifying
    @Transactional
    @Query("update HoaDonChiTiet hdct set hdct.trangThai='Đã hủy' where hdct.id=:id")
    void updateTrangThaiHuy(Integer id);

    @Query("SELECT hdct FROM HoaDonChiTiet hdct " +
            "JOIN FETCH hdct.hoaDon hd " +
            "JOIN FETCH hd.khachHang kh " +
            "JOIN FETCH hdct.sanCa sc " +
            "JOIN FETCH sc.sanBong sb " +
            "JOIN FETCH sc.ca c " +
            "JOIN FETCH sc.ngayTrongTuan nt " +
            "WHERE " +
            "hdct.ngayDenSan = :ngayDenSan " +
            "AND hdct.deletedAt = false " +
            "And hd.deletedAt = false ")
    List<HoaDonChiTiet> findByNgayDenSan(@Param("ngayDenSan") Date ngayDenSan);

    @Query("SELECT COUNT(hdct) FROM HoaDonChiTiet hdct " +
            "JOIN hdct.sanCa sc " +
            "WHERE sc.sanBong.id = (SELECT targetSc.sanBong.id FROM SanCa targetSc WHERE targetSc.id = :idSanCa) " +
            "AND sc.ca.id = (SELECT targetSc.ca.id FROM SanCa targetSc WHERE targetSc.id = :idSanCa) " +
            "AND hdct.ngayDenSan = :ngayDenSan " +
            "AND hdct.trangThai NOT IN ('Đã hủy', 'Đã huỷ') " +
            "AND (hdct.deletedAt = false OR hdct.deletedAt IS NULL)")
    Long countByIdSanCaAndNgayDenSan(@Param("idSanCa") Long idSanCa,
                                     @Param("ngayDenSan") LocalDate ngayDenSan);

    @Query("SELECT COUNT(hdct) FROM HoaDonChiTiet hdct " +
            "JOIN hdct.sanCa sc " +
            "WHERE sc.sanBong.id = :sanBongId " +
            "AND sc.ca.id = :caId " +
            "AND hdct.ngayDenSan = :ngayDenSan " +
            "AND hdct.trangThai NOT IN ('Đã hủy', 'Đã huỷ') " +
            "AND (hdct.deletedAt = false OR hdct.deletedAt IS NULL)")
    Long countBySanBongAndCaAndNgayDenSan(@Param("sanBongId") Integer sanBongId,
                                         @Param("caId") Integer caId,
                                         @Param("ngayDenSan") LocalDate ngayDenSan);

    @Query("SELECT hdct FROM HoaDonChiTiet hdct join fetch HoaDon hd ON hdct.hoaDon.id = hd.id WHERE hd.id = :idHoaDon")
    HoaDonChiTiet findByIdHoaDon(@Param("idHoaDon") Integer idHoaDon);

    @Query("SELECT hdct FROM HoaDonChiTiet hdct " +
            "JOIN FETCH hdct.hoaDon hd " +
            "LEFT JOIN FETCH hd.khachHang kh " +
            "JOIN FETCH hdct.sanCa sc " +
            "JOIN FETCH sc.sanBong sb " +
            "JOIN FETCH sc.ca c " +
            "WHERE hdct.ngayDenSan BETWEEN :startDate AND :endDate " +
            "AND (hdct.deletedAt = false OR hdct.deletedAt IS NULL) " +
            "AND (hd.deletedAt = false OR hd.deletedAt IS NULL)")
    List<HoaDonChiTiet> findByNgayDenSanBetween(@Param("startDate") LocalDate startDate, @Param("endDate") LocalDate endDate);

    @Query("SELECT hdct FROM HoaDonChiTiet hdct " +
            "JOIN FETCH hdct.hoaDon hd " +
            "JOIN FETCH hd.khachHang kh " +
            "JOIN FETCH hdct.sanCa sc " +
            "JOIN FETCH sc.ca c " +
            "WHERE hdct.trangThai = 'Chờ nhận sân' " +
            "AND hdct.ngayDenSan = :ngayDenSan " +
            "AND hdct.deletedAt = false " +
            "AND hd.deletedAt = false")
    List<HoaDonChiTiet> findRemindersForTomorrow(@Param("ngayDenSan") LocalDate ngayDenSan);

    @Query("SELECT COUNT(hdct) FROM HoaDonChiTiet hdct " +
            "JOIN hdct.sanCa sc " +
            "WHERE sc.sanBong.id = :sanBongId " +
            "AND hdct.ngayDenSan >= CURRENT_DATE " +
            "AND hdct.trangThai NOT IN ('Đã hủy', 'Đã huỷ') " +
            "AND hdct.deletedAt = false")
    Long countActiveBookingsBySanBongId(@Param("sanBongId") Integer sanBongId);
}
