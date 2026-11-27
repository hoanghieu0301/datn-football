package org.example.datn_football.service;


import org.example.datn_football.dto.NhanVienDTO;
import org.example.datn_football.entity.NhanVien;
import org.example.datn_football.exception.RoleNotFoundException;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.http.ResponseEntity;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

public interface NhanVienService {
    List<NhanVienDTO> getAll();

    List<NhanVienDTO> getByVenueId(Integer venueId);

    Boolean updateNew(NhanVienDTO nv);

    Object addNew(NhanVienDTO nv) throws RoleNotFoundException;

    List<NhanVienDTO> getActiveNV();

    List<NhanVienDTO> getInactiveNV();

    Boolean addMore(MultipartFile file);

    ResponseEntity<?> getOneNv(int id);

    ResponseEntity<?> getForCode(String maNV);

    NhanVienDTO getNV(HttpServletRequest request);
}
