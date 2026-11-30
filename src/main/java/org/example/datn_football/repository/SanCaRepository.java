package org.example.datn_football.repository;

import org.example.datn_football.dto.response.HistoryCustomerBookFieldResponse;
import org.example.datn_football.entity.SanCa;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import java.util.Date;
import java.util.List;

@Repository
public interface SanCaRepository extends JpaRepository<SanCa,Integer> {
    @Query("SELECT sc FROM SanCa sc " +
            "JOIN FETCH sc.ca " +
            "JOIN FETCH sc.sanBong " +
            "JOIN FETCH sc.ngayTrongTuan where sc.deletedAt=false")
    List<SanCa> getAllJoinFetch();

    @Query("SELECT sc FROM SanCa sc " +
            "JOIN FETCH sc.ca c " +
            "JOIN FETCH sc.sanBong sb " +
            "LEFT JOIN FETCH sb.venue v " +
            "LEFT JOIN FETCH sb.sport sp " +
            "LEFT JOIN FETCH sb.loaiSan ls " +
            "LEFT JOIN FETCH ls.sport lssp " +
            "JOIN FETCH sc.ngayTrongTuan ntt " +
            "WHERE (sc.deletedAt = false OR sc.deletedAt IS NULL) " +
            "AND (sb.deletedAt = false) " +
            "AND (c.deletedAt = false OR c.deletedAt IS NULL) " +
            "AND sc.trangThai = 'Còn trống' " +
            "AND ntt.thuTrongTuan = :thuTrongTuan")
    List<SanCa> findActiveByThuTrongTuan(@Param("thuTrongTuan") String thuTrongTuan);

    @Modifying
    @Transactional
    @Query("UPDATE SanCa sc SET sc.deletedAt = TRUE WHERE sc.id = :id")
    void deletedAt(Integer id);

    @Modifying
    @Transactional
    @Query("UPDATE SanCa sc SET sc.deletedAt = TRUE WHERE sc.ca.id = :caId")
    void deleteByCaId(@Param("caId") Integer caId);

    @Modifying
    @Transactional
    @Query("UPDATE SanCa sc SET sc.trangThai = :status WHERE sc.ca.id = :caId")
    void updateStatusByCaId(@Param("caId") Integer caId, @Param("status") String status);

    @Query("SELECT COUNT(sc) FROM SanCa sc WHERE sc.ca.id = :caId")
    long countByCaId(@Param("caId") Integer caId);

    @Modifying
    @Transactional
    @Query("UPDATE SanCa sc SET sc.deletedAt = false, sc.trangThai = 'Còn trống' WHERE sc.ca.id = :caId")
    void activateByCaId(@Param("caId") Integer caId);


    @Query("SELECT sc FROM SanCa sc")
    Page<SanCa> findBySanCaPage(Pageable  pageable);

    @Query("SELECT sc FROM SanCa sc WHERE sc.id = :id OR sc.sanBong.tenSanBong=:keyWords " +
            "OR sc.ca.tenCa=:keyWords OR sc.ngayTrongTuan.thuTrongTuan=:keyWords OR sc.trangThai=:keyWords")
    Page<SanCa> search(@Param("id") Integer id, @Param("keyWords") String keyWords, Pageable pageable);

    @Query("select sc from SanCa sc " +
            "join fetch sc.sanBong sb " +
            "join fetch sc.ca c " +
            "join fetch sc.ngayTrongTuan ntt " +
            "where sc.deletedAt = false and sb.deletedAt = false and c.deletedAt = false " +
            "and c.id = :idCa and ntt.thuTrongTuan = :thuTrongTuan and sc.trangThai = :trangThai")
    List<SanCa> sanHopLe(@Param("idCa") Integer idCa, @Param("thuTrongTuan") String thuTrongTuan, @Param("trangThai") String trangThai);


    @Query("select sc from SanCa sc " +
            "join fetch sc.sanBong sb " +
            "join fetch sc.ca c " +
            "join fetch sc.ngayTrongTuan ntt " +
            "where sc.deletedAt = false " +
            "and sb.deletedAt = false " +
            "and c.deletedAt = false " +
            "and sc.trangThai = 'Còn trống' " +
            "and sb.loaiSan.id = :idLoaiSan " +
            "and ntt.thuTrongTuan in :thuTrongTuanList " +  // So sánh các thứ trong tuần
            "and not exists (" +
            "    select hdct from HoaDonChiTiet hdct " +
            "    where hdct.sanCa.sanBong.id = sc.sanBong.id " +
            "    and hdct.sanCa.ca.id = sc.ca.id " +
            "    and hdct.ngayDenSan between :startDate and :endDate " +
            "    and hdct.trangThai not in ('Đã hủy', 'Đã huỷ') " +
            "    and (hdct.deletedAt = false or hdct.deletedAt is null))")
    List<SanCa> hienThiSanTrong(@Param("idLoaiSan") Integer idLoaiSan,
                                @Param("thuTrongTuanList") List<String> thuTrongTuanList,  // Danh sách các thứ trong tuần
                                @Param("startDate") java.util.Date startDate,
                                @Param("endDate") Date endDate);


//    @Query("SELECT new org.example.datn_football.dto.SanCaDTO(" +
//            "sc.id, sc.gia, c.id, c.tenCa, sb.id, sb.tenSanBong, " +
//            "nt.id, nt.thuTrongTuan, sc.trangThai, ls.tenLoaiSan, " +
//            "c.thoiGianBatDau, c.thoiGianKetThuc, hdct.ngayDenSan) " +
//            "FROM SanCa sc " +
//            "JOIN sc.sanBong sb " +
//            "JOIN sc.ca c " +
//            "JOIN sc.ngayTrongTuan nt " +
//            "JOIN sb.loaiSan ls " +
//            "LEFT JOIN HoaDonChiTiet hdct ON hdct.sanCa.id = sc.id AND hdct.id = :id")
//    List<SanCaDTO> findSanCaAndNgayDenSanByHoaDonChiTietId(@Param("id") Integer id);

    @Query("SELECT sc FROM SanCa sc " +
            "WHERE sc.sanBong.id = :idSanBong " +
            "AND sc.ngayTrongTuan.id = :idNgayTrongTuan")
    List<SanCa> findSanCaBySan(@Param("idSanBong") Integer idSanBong,
                               @Param("idNgayTrongTuan") Integer idNgayTrongTuan);

    @Query("SELECT sc FROM SanCa sc " +
            "WHERE sc.sanBong.id = :idSanBong " +
            "AND sc.ngayTrongTuan.id = :idNgayTrongTuan " +
            "AND sc.ca.id = :idCa " +
            "AND (sc.deletedAt = false OR sc.deletedAt IS NULL)")
    SanCa getOneSanCaByAll(@Param("idSanBong") Integer idSanBong,
                               @Param("idNgayTrongTuan") Integer idNgayTrongTuan,
                               @Param("idCa") Integer idCa);

    //Ly them
    @Query("SELECT sc FROM SanCa sc " +
            "WHERE sc.sanBong.id = :idSanBong " +
            "AND sc.ngayTrongTuan.id IN :listIdNgayTrongTuan")
    List<SanCa> findSanCaByNhieuNgay(@Param("idSanBong") Integer idSanBong,
                                     @Param("listIdNgayTrongTuan") List<Integer> listIdNgayTrongTuan);

    @Query("SELECT sc.sanBong.id, MIN(sc.gia), MAX(sc.gia) FROM SanCa sc WHERE sc.deletedAt = false AND sc.gia IS NOT NULL AND sc.gia > 0 GROUP BY sc.sanBong.id")
    List<Object[]> findMinMaxGiaGroupBySanBong();

    @Query("SELECT sc FROM SanCa sc " +
            "WHERE sc.sanBong.loaiSan.id = :idLoaiSan " +
            "AND sc.sanBong.id IN :idSanBong " +
            "AND sc.ngayTrongTuan.id IN :idNgayTrongTuan " + // Sử dụng IN cho danh sách
            "AND sc.ca.id IN :idCa") // Sử dụng IN cho danh sách
    List<SanCa> getListSanCaExits(@Param("idLoaiSan") Integer idLoaiSan,
                                  @Param("idSanBong") List<Integer>  idSanBong,
                                  @Param("idNgayTrongTuan") List<Integer> idNgayTrongTuan,
                                  @Param("idCa") List<Integer> idCa);


    @Query("SELECT sc FROM SanCa  sc WHERE sc.ngayTrongTuan.id = :idNgayTrongTuan " +
                    "AND sc.ca.id = :idCa " +
                    "AND sc.sanBong.loaiSan.id = :idLoaiSan")
    List<SanCa> getAllSanCaByLoaiSan(@Param("idLoaiSan") Integer idLoaiSan,
                                     @Param("idNgayTrongTuan") Integer idNgayTrongTuan,
                                     @Param("idCa") Integer idCa);

    @Query(value = """

            SELECT
               san.ten_san_bong as tenSanBong,
               ca.thoi_gian_bat_dau as thoiGianBatDau,
               ca.thoi_gian_ket_thuc as thoiGianKetThuc,
        	   COALESCE(hd.ngay_tao, hdc.created_at) as ngayDat,
        	   hdc.ngay_den_san as ngayDenSan,
               hdc.trang_thai as trangThaiCheckIn,
               hd.ma_hoa_don as maHoaDon,
               hd.id as idHoaDon,
               hd.tien_coc as tienCoc,
               hdc.tien_coc_hdct as tienCocCa,
               hd.trang_thai as trangThaiHoaDon,
               hdc.deleted_at as cancel,
               hd.tong_tien as tongTien,
               hdc.tong_tien as giaCa,
               SUM(hdc.tien_giam_gia) AS tongGiamGia,
               hdc.id as idHdct
        FROM lichbongda.san_ca sc
        JOIN lichbongda.san_bong san ON san.id = sc.id_san_bong
        JOIN lichbongda.ca ca ON ca.id = sc.id_ca
        JOIN lichbongda.hoa_don_chi_tiet hdc ON sc.id = hdc.id_san_ca
        JOIN lichbongda.hoa_don hd ON hdc.id_hoa_don = hd.id
        WHERE hd.id_khach_hang = :id
        GROUP BY sc.id,
                 idHdct,
                 tenSanBong,
                 thoiGianBatDau,
                 thoiGianKetThuc,
                 ngayDenSan,
                 trangThaiCheckIn,
                 maHoaDon,
                 idHoaDon,
                 tienCoc,
                 tienCocCa,
                 cancel,
                 trangThaiHoaDon,
                 tongTien,
                 giaCa,
        		 hd.ngay_tao,
        		 hdc.created_at
        ORDER BY   ngayDat DESC, idHdct DESC
        
        """, nativeQuery = true)
    List<HistoryCustomerBookFieldResponse> findHistoryCustomerBookFieldResponse(@Param("id") Integer id);
}
