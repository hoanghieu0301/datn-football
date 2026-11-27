package org.example.datn_football.repository;

import org.example.datn_football.entity.KhachHang;
import org.example.datn_football.entity.NgayTrongTuan;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface NgayTrongTuanRepository extends JpaRepository<NgayTrongTuan,Integer> {
    @Query("SELECT n FROM NgayTrongTuan n WHERE n.thuTrongTuan = :thuTrongTuan and (n.deletedAt = false or n.deletedAt is null)")
    NgayTrongTuan findNgayTrongTuanByThuTrongTuan(@Param("thuTrongTuan") String thuTrongTuan);

    @Query("SELECT n FROM NgayTrongTuan n WHERE (n.deletedAt = false or n.deletedAt is null)")
    List<NgayTrongTuan> findAllActive();
}
