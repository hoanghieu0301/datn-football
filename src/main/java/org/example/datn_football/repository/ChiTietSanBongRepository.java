package org.example.datn_football.repository;

import org.example.datn_football.entity.ChiTietSanBong;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository

public interface ChiTietSanBongRepository extends JpaRepository<ChiTietSanBong,Integer> {

}
