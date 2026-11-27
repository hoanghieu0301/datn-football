package org.example.datn_football.repository;

import org.example.datn_football.entity.ChuVu;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository

public interface ChuVuRepository extends JpaRepository<ChuVu,Integer> {
}
