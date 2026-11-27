package org.example.datn_football.rest;

import org.example.datn_football.dto.SportDTO;
import org.example.datn_football.service.SportService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@CrossOrigin("*")
@RestController
@RequestMapping("api/sports")
public class SportRest {

    private final SportService sportService;

    @Autowired(required = false)
    private com.cloudinary.Cloudinary cloudinary;

    @Autowired
    public SportRest(SportService sportService) {
        this.sportService = sportService;
    }

    @PostMapping(value = "/upload-icon", consumes = org.springframework.http.MediaType.MULTIPART_FORM_DATA_VALUE)
    public ResponseEntity<?> uploadIcon(@org.springframework.web.bind.annotation.RequestParam("file") org.springframework.web.multipart.MultipartFile file) {
        try {
            if (file == null || file.isEmpty()) {
                return ResponseEntity.badRequest().body(java.util.Map.of("message", "Vui lòng chọn file ảnh!"));
            }
            if (cloudinary != null) {
                java.util.Map uploadResult = cloudinary.uploader().upload(file.getBytes(),
                        com.cloudinary.utils.ObjectUtils.asMap("resource_type", "auto"));
                String imageUrl = uploadResult.get("secure_url").toString();
                return ResponseEntity.ok(java.util.Map.of("url", imageUrl));
            } else {
                String base64 = "data:" + file.getContentType() + ";base64," + java.util.Base64.getEncoder().encodeToString(file.getBytes());
                return ResponseEntity.ok(java.util.Map.of("url", base64));
            }
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(java.util.Map.of("message", "Lỗi tải ảnh: " + e.getMessage()));
        }
    }

    @GetMapping("")
    public ResponseEntity<List<SportDTO>> getAllVisible() {
        return ResponseEntity.ok(sportService.getAllVisible());
    }

    @GetMapping("/all")
    public ResponseEntity<List<SportDTO>> getAllActive() {
        return ResponseEntity.ok(sportService.getAllActive());
    }

    @GetMapping("/{id}")
    public ResponseEntity<SportDTO> getById(@PathVariable("id") Integer id) {
        SportDTO dto = sportService.getById(id);
        if (dto == null) {
            return ResponseEntity.notFound().build();
        }
        return ResponseEntity.ok(dto);
    }

    @GetMapping("/slug/{slug}")
    public ResponseEntity<SportDTO> getBySlug(@PathVariable("slug") String slug) {
        SportDTO dto = sportService.getBySlug(slug);
        if (dto == null) {
            return ResponseEntity.notFound().build();
        }
        return ResponseEntity.ok(dto);
    }

    @PostMapping("")
    public ResponseEntity<?> create(@RequestBody SportDTO sportDTO) {
        try {
            SportDTO created = sportService.create(sportDTO);
            return ResponseEntity.status(HttpStatus.CREATED).body(created);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(java.util.Map.of("message", e.getMessage()));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(java.util.Map.of("message", "Lỗi tạo môn thể thao: " + e.getMessage()));
        }
    }

    @PutMapping("/{id}")
    public ResponseEntity<?> update(@PathVariable("id") Integer id, @RequestBody SportDTO sportDTO) {
        try {
            SportDTO updated = sportService.update(id, sportDTO);
            if (updated == null) {
                return ResponseEntity.notFound().build();
            }
            return ResponseEntity.ok(updated);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(java.util.Map.of("message", e.getMessage()));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(java.util.Map.of("message", "Lỗi cập nhật môn thể thao: " + e.getMessage()));
        }
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable("id") Integer id) {
        sportService.delete(id);
        return ResponseEntity.ok().build();
    }
}
