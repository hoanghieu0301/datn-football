package org.example.datn_football.service;

import org.example.datn_football.dto.KhachHangDTO;
import org.example.datn_football.dto.NgayTrongTuanDTO;
import org.example.datn_football.dto.SanBongDTO;

import java.util.List;

public interface NgayTrongTuanService {

    List<NgayTrongTuanDTO> getAll();

    NgayTrongTuanDTO getOne(Integer id);

    NgayTrongTuanDTO save(NgayTrongTuanDTO ngayTrongTuanDTO);

    NgayTrongTuanDTO update(Integer id,NgayTrongTuanDTO ngayTrongTuanDTO);

    void delete (Integer id);

    NgayTrongTuanDTO findByNgayTrongTuan(String ngayTrongTuan);
}
