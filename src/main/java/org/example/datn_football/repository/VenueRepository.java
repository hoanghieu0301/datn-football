package org.example.datn_football.repository;

import org.example.datn_football.entity.Venue;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.Optional;

@Repository
public interface VenueRepository extends JpaRepository<Venue, Integer> {

    @Query("SELECT v FROM Venue v WHERE v.deletedAt = false ORDER BY v.id ASC")
    List<Venue> findAllActive();

    @Query("SELECT v FROM Venue v WHERE v.deletedAt = false AND v.status = 'ACTIVE'")
    List<Venue> findAllVisible();

    @Query("SELECT DISTINCT v FROM Venue v JOIN v.sanBongs sb WHERE v.deletedAt = false AND v.status = 'ACTIVE' AND sb.deletedAt = false AND (sb.sport.id = :sportId OR (sb.sport IS NULL AND sb.loaiSan.sport.id = :sportId)) AND (LOWER(sb.trangThai) LIKE '%hoạt động%' OR LOWER(sb.trangThai) LIKE '%active%')")
    List<Venue> findVenuesBySportId(@Param("sportId") Integer sportId);

    Optional<Venue> findBySlugAndDeletedAtFalse(String slug);

    @Query("SELECT v FROM Venue v WHERE LOWER(TRIM(v.name)) = LOWER(TRIM(:name)) AND v.deletedAt = false")
    List<Venue> findByNameIgnoreCaseAndDeletedAtFalse(@Param("name") String name);

    @Modifying
    @Transactional
    @Query("UPDATE Venue v SET v.deletedAt = true WHERE v.id = :id")
    void softDelete(@Param("id") Integer id);
}
