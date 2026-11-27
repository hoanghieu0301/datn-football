package org.example.datn_football.rest;

import org.example.datn_football.dto.CaDTO;
import org.example.datn_football.service.CaService;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("ca")
public class CaRest {

    private CaService caService;

    public CaRest(CaService caService) {
        this.caService = caService;
    }

    @GetMapping("hien-thi")
    public ResponseEntity<List> getAll(){
        return ResponseEntity.ok(caService.getAllJoinFetch());
    }

    @GetMapping("/{id}")
    public ResponseEntity<CaDTO> getOne(@PathVariable("id") Integer id){
        return ResponseEntity.ok(caService.getOne(id));
    }

    @PostMapping("")
    public ResponseEntity<?> save(@RequestBody CaDTO caDTO){
        try {
            return ResponseEntity.status(HttpStatus.CREATED).body(caService.save(caDTO));
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(e.getMessage());
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body("Lỗi hệ thống: " + e.getMessage());
        }
    }

    @PutMapping("/{id}")
    public ResponseEntity<?> update(@PathVariable("id") Integer id ,@RequestBody CaDTO caDTO){
        try {
            return ResponseEntity.ok(caService.update(id,caDTO));
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(e.getMessage());
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body("Lỗi hệ thống: " + e.getMessage());
        }
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable("id") Integer id){
        caService.deletedAt(id);
        return ResponseEntity.ok().build();
    }

    @PutMapping("/updateTrangThai/{id}")
    public ResponseEntity<String> updateTrangThai(@PathVariable("id") Integer id,
                                                  @RequestParam("status") String status) {
        try {
            caService.updateTrangThai(id, status);
            return ResponseEntity.ok("Trạng thái ca đã được cập nhật thành công.");
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body("Lỗi khi cập nhật trạng thái ca: " + e.getMessage());
        }
    }

    @PostMapping("/auto-generate")
    public ResponseEntity<?> autoGenerate() {
        try {
            return ResponseEntity.ok(caService.autoGenerateFromParameters());
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body("Lỗi tự động tính toán ca: " + e.getMessage());
        }
    }

    @GetMapping("/preview-auto-generate")
    public ResponseEntity<?> previewAutoGenerate() {
        try {
            return ResponseEntity.ok(caService.getAutoCalculatedPreview());
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body("Lỗi xem trước khung giờ ca: " + e.getMessage());
        }
    }
}