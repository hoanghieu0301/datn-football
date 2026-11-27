package org.example.datn_football.repository;

import org.example.datn_football.entity.DanhGia;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface DanhGiaRepository extends JpaRepository<DanhGia, Integer> {

    @Query("SELECT d FROM DanhGia d WHERE d.deletedAt = false AND d.venue.id = :venueId ORDER BY d.createdAt DESC")
    List<DanhGia> findByVenueId(@Param("venueId") Integer venueId);

    @Query("SELECT AVG(d.rating) FROM DanhGia d WHERE d.deletedAt = false AND d.venue.id = :venueId")
    Double getAverageRatingForVenue(@Param("venueId") Integer venueId);

    @Query("SELECT COUNT(d.id) FROM DanhGia d WHERE d.deletedAt = false AND d.venue.id = :venueId")
    Integer countReviewsForVenue(@Param("venueId") Integer venueId);
}
