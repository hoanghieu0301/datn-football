package org.example.datn_football.service;

import org.example.datn_football.dto.NuocUongDTO;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;

import java.util.List;

public interface NuocUongService {
    List<NuocUongDTO> getAll();

    List<NuocUongDTO> getByVenueId(Integer venueId);

    NuocUongDTO getOne(Integer id);

    NuocUongDTO save(NuocUongDTO nuocUongDTO);

    NuocUongDTO update(Integer id,NuocUongDTO nuocUongDTO);

    void delete (Integer id);

    Page<NuocUongDTO> phanTrang(Pageable pageable);

    Page<NuocUongDTO> searchNuocUong(
            String keyword,
            String trangThai, Float donGiaMin, Float donGiaMax, Pageable pageable);

    Page<NuocUongDTO> searchNuocUongWithVenue(
            String keyword,
            String trangThai, Integer venueId, Float donGiaMin, Float donGiaMax, Pageable pageable);

    List<NuocUongDTO> getAllJoinFetch2();

    Boolean checkIdDichVuNuocUong(Integer id, Integer idHoaDonChiTiet);

    int getIdNuocUong(Integer idNuocUong, Integer idHoaDonChiTiet );

    List<NuocUongDTO> searchTenNuocUong(String tenNuocUong);

    NuocUongDTO updateSoLuong(Integer id,NuocUongDTO nuocUongDTO);


}
