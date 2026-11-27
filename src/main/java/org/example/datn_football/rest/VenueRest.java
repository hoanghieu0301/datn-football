package org.example.datn_football.rest;

import com.cloudinary.Cloudinary;
import com.cloudinary.utils.ObjectUtils;
import org.example.datn_football.dto.VenueDTO;
import org.example.datn_football.service.VenueService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;
import java.util.Map;

@CrossOrigin("*")
@RestController
@RequestMapping("api/venues")
public class VenueRest {

    private final VenueService venueService;
    private final Cloudinary cloudinary;

    @Autowired
    public VenueRest(VenueService venueService, Cloudinary cloudinary) {
        this.venueService = venueService;
        this.cloudinary = cloudinary;
    }

    @GetMapping("")
    public ResponseEntity<List<VenueDTO>> getAllVisible() {
        return ResponseEntity.ok(venueService.getAllVisible());
    }

    @GetMapping("/all")
    public ResponseEntity<List<VenueDTO>> getAllActive() {
        return ResponseEntity.ok(venueService.getAllActive());
    }

    @GetMapping("/nearby")
    public ResponseEntity<List<VenueDTO>> getNearby(
            @RequestParam(value = "latitude", required = false) Double latitude,
            @RequestParam(value = "longitude", required = false) Double longitude,
            @RequestParam(value = "sportId", required = false) Integer sportId,
            @RequestParam(value = "radius", required = false) Double radius,
            @RequestParam(value = "sortBy", defaultValue = "distance") String sortBy) {

        List<VenueDTO> nearbyList = venueService.getNearbyVenues(latitude, longitude, sportId, radius, sortBy);
        return ResponseEntity.ok(nearbyList);
    }

    @GetMapping("/search")
    public ResponseEntity<List<VenueDTO>> search(
            @RequestParam(value = "latitude", required = false) Double latitude,
            @RequestParam(value = "longitude", required = false) Double longitude,
            @RequestParam(value = "sportId", required = false) Integer sportId,
            @RequestParam(value = "keyword", required = false) String keyword,
            @RequestParam(value = "area", required = false) String area,
            @RequestParam(value = "courtType", required = false) String courtType,
            @RequestParam(value = "minPrice", required = false) Double minPrice,
            @RequestParam(value = "maxPrice", required = false) Double maxPrice,
            @RequestParam(value = "sortBy", defaultValue = "distance") String sortBy) {

        List<VenueDTO> list = venueService.searchVenues(latitude, longitude, sportId, keyword, area, courtType, minPrice, maxPrice, sortBy);
        return ResponseEntity.ok(list);
    }

    @GetMapping("/{id}")
    public ResponseEntity<VenueDTO> getById(
            @PathVariable("id") Integer id,
            @RequestParam(value = "latitude", required = false) Double latitude,
            @RequestParam(value = "longitude", required = false) Double longitude) {

        VenueDTO dto = venueService.getById(id, latitude, longitude);
        if (dto == null) {
            return ResponseEntity.notFound().build();
        }
        return ResponseEntity.ok(dto);
    }

    @GetMapping("/slug/{slug}")
    public ResponseEntity<VenueDTO> getBySlug(@PathVariable("slug") String slug) {
        VenueDTO dto = venueService.getBySlug(slug);
        if (dto == null) {
            return ResponseEntity.notFound().build();
        }
        return ResponseEntity.ok(dto);
    }

    @PostMapping("")
    public ResponseEntity<?> create(@RequestBody VenueDTO venueDTO) {
        try {
            VenueDTO created = venueService.create(venueDTO);
            return ResponseEntity.status(HttpStatus.CREATED).body(created);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(Map.of("error", "Lỗi tạo cơ sở: " + e.getMessage()));
        }
    }

    @PutMapping("/{id}")
    public ResponseEntity<?> update(@PathVariable("id") Integer id, @RequestBody VenueDTO venueDTO) {
        try {
            VenueDTO updated = venueService.update(id, venueDTO);
            if (updated == null) {
                return ResponseEntity.notFound().build();
            }
            return ResponseEntity.ok(updated);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(Map.of("error", "Lỗi cập nhật cơ sở: " + e.getMessage()));
        }
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable("id") Integer id) {
        venueService.delete(id);
        return ResponseEntity.ok().build();
    }

    @PostMapping("/upload-avatar")
    public ResponseEntity<?> uploadAvatar(@RequestParam("file") MultipartFile file) {
        try {
            if (file == null || file.isEmpty()) {
                return ResponseEntity.badRequest().body(Map.of("error", "Vui lòng chọn file ảnh hợp lệ!"));
            }
            Map uploadResult = cloudinary.uploader().upload(file.getBytes(),
                    ObjectUtils.asMap("resource_type", "auto"));
            String url = uploadResult.get("secure_url").toString();
            return ResponseEntity.ok(Map.of("url", url));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Lỗi upload ảnh: " + e.getMessage()));
        }
    }
}
