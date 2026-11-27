package org.example.datn_football.service;

import org.example.datn_football.dto.PhieuGiamGiaChiTietDTO;
import org.example.datn_football.dto.PhieuGiamGiaDTO;
import org.example.datn_football.entity.PhieuGiamGiaChiTiet;

import java.util.List;

public interface PhieuGiamGiaChiTietService {
    List<PhieuGiamGiaChiTietDTO> getAll();

    PhieuGiamGiaChiTietDTO save(PhieuGiamGiaChiTietDTO phieuGiamGiaChiTietDTO);

    PhieuGiamGiaChiTietDTO update(Integer id, PhieuGiamGiaChiTietDTO phieuGiamGiaChiTietDTO);

    PhieuGiamGiaChiTietDTO getOne(Integer id);

    List<PhieuGiamGiaChiTietDTO> findByIdPGG(Integer ids);

    List<PhieuGiamGiaChiTietDTO> findByIdKhachHang(Integer idKhachHang);

    List<PhieuGiamGiaChiTietDTO> getAllPGGCTCongKhai(Double tongTien, String keyWord);

    List<PhieuGiamGiaChiTietDTO> getAllPGGCTCaNhan(Integer idKhachHang, Double tongTien, String keyWord);

    void updateDeletedAt(Integer id, Integer idKhachHang, Boolean deletedAt);

    PhieuGiamGiaChiTietDTO findByIdPGGAndKhachHang(Integer id, Integer idKhachHang);

}
