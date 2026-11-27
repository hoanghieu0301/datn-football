package org.example.datn_football.repository;

import org.example.datn_football.entity.Sport;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.Optional;

@Repository
public interface SportRepository extends JpaRepository<Sport, Integer> {

    @Query("SELECT s FROM Sport s WHERE s.deletedAt = false ORDER BY s.id ASC")
    List<Sport> findAllActive();

    @Query("SELECT s FROM Sport s WHERE s.deletedAt = false AND s.status = 'ACTIVE' ORDER BY s.id ASC")
    List<Sport> findAllVisible();

    Optional<Sport> findBySlugAndDeletedAtFalse(String slug);

    Boolean existsBySlug(String slug);

    Boolean existsByName(String name);

    @Modifying
    @Transactional
    @Query("UPDATE Sport s SET s.deletedAt = true WHERE s.id = :id")
    void softDelete(@Param("id") Integer id);
}
