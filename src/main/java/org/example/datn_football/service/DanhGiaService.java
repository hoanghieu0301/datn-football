package org.example.datn_football.service;

import org.example.datn_football.dto.DanhGiaDTO;

import java.util.List;

public interface DanhGiaService {

    List<DanhGiaDTO> getByVenueId(Integer venueId);

    DanhGiaDTO create(DanhGiaDTO dto, Integer khachHangId);

    Double getAverageRating(Integer venueId);
}
