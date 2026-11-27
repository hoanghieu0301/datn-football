package org.example.datn_football.rest;

import org.example.datn_football.dto.ChiTietHinhThucThanhToanDTO;
import org.example.datn_football.dto.HTTTDto;
import org.example.datn_football.dto.PhuPhiHoaDonDTO;
import org.example.datn_football.entity.ChiTietHinhThucThanhToan;
import org.example.datn_football.service.CTHTTTService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.stream.Collectors;

@RestController
@RequestMapping("httt")
public class HinhThucThanhToanRest {

    @Autowired
    private CTHTTTService cthttService;

//    @GetMapping("/{id}")
//    public ResponseEntity<?> getHtttForIdHD(@PathVariable int id) {
//        return ResponseEntity.ok(cthttService.getHtttById(id));
//    }
//
//    @PostMapping("add")
//    public ResponseEntity<?> addNew(@RequestBody HTTTDto htttDto){
//        return ResponseEntity.ok(cthttService.addNew(htttDto));
//    }

    @GetMapping("find-by-id-hdct/{id}")
    public ResponseEntity<?> getChiTietHTTTByHoaDonChiTietId(@PathVariable int id) {
        // Lấy danh sách dựa trên id của HoaDonChiTiet và lọc các bản ghi không bị xóa
        List<ChiTietHinhThucThanhToanDTO> chiTietHinhThucThanhToanDTOS = cthttService.findByHoaDonChiTietId(id);
        return ResponseEntity.ok(chiTietHinhThucThanhToanDTOS);
    }

}
