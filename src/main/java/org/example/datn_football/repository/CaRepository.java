package org.example.datn_football.repository;

import org.example.datn_football.entity.Ca;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Repository
public interface CaRepository extends JpaRepository<Ca,Integer> {

    @Query("SELECT c FROM Ca c WHERE c.deletedAt = false ORDER BY c.thoiGianBatDau ASC")
    List<Ca> getAllJoinFetch();

    @Modifying
    @Transactional
    @Query("UPDATE Ca c SET c.deletedAt = true WHERE c.id = :id")
    void deletedAt(@Param("id") Integer id);

    @Modifying
    @Transactional
    @Query("UPDATE Ca c SET c.trangThai = :status WHERE c.id = :id")
    void updateTrangThai(@Param("id") Integer id, @Param("status") String status);

    @Query("SELECT c FROM Ca c WHERE c.deletedAt = false ORDER BY c.thoiGianBatDau ASC")
    Page<Ca> findByCaPage(Pageable pageable);

    @Query("SELECT c FROM Ca c WHERE c.deletedAt = false AND (c.id = :id OR c.tenCa LIKE %:keyWords% OR c.trangThai LIKE %:keyWords%)")
    Page<Ca> search(@Param("id") Integer id, @Param("keyWords") String keyWords, Pageable pageable);

}
