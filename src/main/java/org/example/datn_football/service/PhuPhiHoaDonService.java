package org.example.datn_football.service;

import org.example.datn_football.dto.PhuPhiHoaDonDTO;
import org.example.datn_football.entity.PhuPhiHoaDon;

import java.util.List;

public interface PhuPhiHoaDonService {
    PhuPhiHoaDonDTO save(PhuPhiHoaDonDTO phuPhiHoaDonDTO);
    String generateMa();

    List<PhuPhiHoaDonDTO> findByHoaDonChiTietId(int hoaDonChiTietId);

    PhuPhiHoaDonDTO updateDeletedAt(int id);
}
