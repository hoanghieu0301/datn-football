package org.example.datn_football.service;

import org.example.datn_football.dto.ChiTietHinhThucThanhToanDTO;
import org.example.datn_football.dto.HTTTDto;
import jakarta.servlet.http.HttpServletRequest;

import java.util.List;

public interface CTHTTTService {
//    List<HTTTDto> getHtttById(int id);

//    Boolean addNew(HTTTDto htttDto);

    List<ChiTietHinhThucThanhToanDTO> findByHoaDonChiTietId(int hoaDonChiTietId);

    void deletedSoft(int idHinhThucThanhToan);
    ChiTietHinhThucThanhToanDTO save(ChiTietHinhThucThanhToanDTO chiTietHinhThucThanhToanDTO, HttpServletRequest request);
}
