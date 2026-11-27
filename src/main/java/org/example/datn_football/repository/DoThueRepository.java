package org.example.datn_football.repository;

import org.example.datn_football.entity.DoThue;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface DoThueRepository extends JpaRepository<DoThue,Integer> {
    @Query("SELECT dt FROM DoThue dt  " +
            "where dt.deletedAt=false and dt.soLuongs>0")
    Page<DoThue> getAllJoinFetch(Pageable pageable);

    @Query("SELECT dt FROM DoThue dt  " +
            "where dt.deletedAt=false and dt.soLuongs>0")
    List<DoThue> getAllJoinFetch2();

    @Query("SELECT dt FROM DoThue dt " +
            "WHERE (:keyword IS NULL OR dt.tenDoThue LIKE %:keyword%) " +
            "AND (:trangThai IS NULL OR dt.trangThai = :trangThai) " +
            "AND (:donGiaMin IS NULL OR :donGiaMax IS NULL OR dt.donGias BETWEEN :donGiaMin AND :donGiaMax ) " +
            "AND dt.deletedAt=false and dt.soLuongs>0 ")
    Page<DoThue> searchDoThue(
            @Param("keyword") String keyword,
            @Param("trangThai") String trangThai,
            @Param("donGiaMin") Float donGiaMin,
            @Param("donGiaMax") Float donGiaMax,
            Pageable pageable);

    @Query("SELECT dt FROM DoThue dt " +
            "WHERE (:keyword IS NULL OR dt.tenDoThue LIKE %:keyword%) " +
            "AND (:trangThai IS NULL OR dt.trangThai = :trangThai) " +
            "AND (:venueId IS NULL OR dt.venue.id = :venueId) " +
            "AND (:donGiaMin IS NULL OR :donGiaMax IS NULL OR dt.donGias BETWEEN :donGiaMin AND :donGiaMax ) " +
            "AND dt.deletedAt=false")
    Page<DoThue> searchDoThueWithVenue(
            @Param("keyword") String keyword,
            @Param("trangThai") String trangThai,
            @Param("venueId") Integer venueId,
            @Param("donGiaMin") Float donGiaMin,
            @Param("donGiaMax") Float donGiaMax,
            Pageable pageable);

    @Query("SELECT dt FROM DoThue dt WHERE (:venueId IS NULL OR dt.venue.id = :venueId) AND dt.deletedAt = false")
    List<DoThue> findByVenueId(@Param("venueId") Integer venueId);



    @Query("SELECT dt FROM DoThue dt WHERE LOWER(TRIM(dt.tenDoThue)) = LOWER(TRIM(:tenDoThue)) AND dt.venue.id = :venueId AND dt.deletedAt = false")
    List<DoThue> findByTenAndVenue(@Param("tenDoThue") String tenDoThue, @Param("venueId") Integer venueId);

    @Query("SELECT dt FROM DoThue dt  " +
            "where dt.deletedAt=false")
    List<DoThue> getAll();

    @Query("SELECT dt FROM DoThue dt  " +
            "WHERE dt.id = :id AND dt.id IN  (SELECT  dvsb.doThue.id FROM DichVuSanBong dvsb" +
            " where dt.deletedAt=false and dvsb.hoaDonChiTiet.id=:idHoaDonChiTiet and dvsb.doThue.id=:id and dvsb.doThue.trangThai like '%Đã chọn%')")
    Optional<DoThue> checkIdDichVuDoThue(Integer id,Integer idHoaDonChiTiet);

    @Query("SELECT dvsb.id FROM DichVuSanBong dvsb where dvsb.doThue.id=:idDoThue and dvsb.hoaDonChiTiet.id=:idHoaDonChiTiet ")
    int getIdDoThue(Integer idDoThue, Integer idHoaDonChiTiet );

    @Query("SELECT dt FROM DoThue dt where dt.tenDoThue like %:tenDoThue% and dt.soLuongs>0 and dt.deletedAt=false")
    List<DoThue> searchTenDoThue(@Param("tenDoThue") String tenDoThue);


}
