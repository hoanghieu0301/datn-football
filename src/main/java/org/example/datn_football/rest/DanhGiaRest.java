package org.example.datn_football.rest;

import org.example.datn_football.dto.DanhGiaDTO;
import org.example.datn_football.service.DanhGiaService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@CrossOrigin("*")
@RestController
@RequestMapping("api/reviews")
public class DanhGiaRest {

    private final DanhGiaService danhGiaService;

    @Autowired
    public DanhGiaRest(DanhGiaService danhGiaService) {
        this.danhGiaService = danhGiaService;
    }

    @GetMapping("/venue/{venueId}")
    public ResponseEntity<List<DanhGiaDTO>> getByVenueId(@PathVariable("venueId") Integer venueId) {
        return ResponseEntity.ok(danhGiaService.getByVenueId(venueId));
    }

    @PostMapping("")
    public ResponseEntity<DanhGiaDTO> create(
            @RequestBody DanhGiaDTO dto,
            @RequestParam("khachHangId") Integer khachHangId) {
        DanhGiaDTO saved = danhGiaService.create(dto, khachHangId);
        if (saved == null) {
            return ResponseEntity.badRequest().build();
        }
        return ResponseEntity.status(HttpStatus.CREATED).body(saved);
    }
}
