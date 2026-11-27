package org.example.datn_football.repository;

import org.example.datn_football.entity.SanYeuThich;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface SanYeuThichRepository extends JpaRepository<SanYeuThich, Integer> {

    @Query("SELECT s FROM SanYeuThich s WHERE s.khachHang.id = :khachHangId")
    List<SanYeuThich> findByKhachHangId(@Param("khachHangId") Integer khachHangId);

    Optional<SanYeuThich> findByKhachHangIdAndVenueId(Integer khachHangId, Integer venueId);

    Boolean existsByKhachHangIdAndVenueId(Integer khachHangId, Integer venueId);
}
