package org.example.datn_football.service;

import org.example.datn_football.dto.LoaiSanDTO;

import java.util.List;

public interface LoaiSanService {

    List<LoaiSanDTO> getAll();

    LoaiSanDTO getOne(Integer id);

    LoaiSanDTO save(LoaiSanDTO loaiSanDTO);

    LoaiSanDTO update(Integer id, LoaiSanDTO loaiSanDTO);

    void delete(Integer id);

    List<LoaiSanDTO> getAllJoinFetch();

    List<LoaiSanDTO> getBySportId(Integer sportId);

    void deletedAt(Integer id);

    Boolean existsByTenLoaiSan(String tenLoaiSan);
}
