package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.DanhGiaDTO;
import org.example.datn_football.entity.DanhGia;
import org.example.datn_football.entity.KhachHang;
import org.example.datn_football.entity.SanBong;
import org.example.datn_football.entity.Venue;
import org.example.datn_football.repository.DanhGiaRepository;
import org.example.datn_football.repository.KhachHangRepository;
import org.example.datn_football.repository.SanBongRepository;
import org.example.datn_football.repository.VenueRepository;
import org.example.datn_football.service.DanhGiaService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class DanhGiaServiceImpl implements DanhGiaService {

    private final DanhGiaRepository danhGiaRepository;
    private final KhachHangRepository khachHangRepository;
    private final VenueRepository venueRepository;
    private final SanBongRepository sanBongRepository;

    @Autowired
    public DanhGiaServiceImpl(DanhGiaRepository danhGiaRepository,
                             KhachHangRepository khachHangRepository,
                             VenueRepository venueRepository,
                             SanBongRepository sanBongRepository) {
        this.danhGiaRepository = danhGiaRepository;
        this.khachHangRepository = khachHangRepository;
        this.venueRepository = venueRepository;
        this.sanBongRepository = sanBongRepository;
    }

    private DanhGiaDTO toDTO(DanhGia entity) {
        if (entity == null) return null;
        return DanhGiaDTO.builder()
                .id(entity.getId())
                .idKhachHang(entity.getKhachHang() != null ? entity.getKhachHang().getId() : null)
                .tenKhachHang(entity.getKhachHang() != null ? entity.getKhachHang().getHoVaTen() : "Khách hàng")
                .idVenue(entity.getVenue() != null ? entity.getVenue().getId() : null)
                .tenVenue(entity.getVenue() != null ? entity.getVenue().getName() : null)
                .idSanBong(entity.getSanBong() != null ? entity.getSanBong().getId() : null)
                .tenSanBong(entity.getSanBong() != null ? entity.getSanBong().getTenSanBong() : null)
                .rating(entity.getRating())
                .comment(entity.getComment())
                .imageUrl(entity.getImageUrl())
                .createdAt(entity.getCreatedAt())
                .build();
    }

    @Override
    public List<DanhGiaDTO> getByVenueId(Integer venueId) {
        return danhGiaRepository.findByVenueId(venueId).stream()
                .map(this::toDTO)
                .collect(Collectors.toList());
    }

    @Override
    public DanhGiaDTO create(DanhGiaDTO dto, Integer khachHangId) {
        KhachHang khachHang = khachHangRepository.findById(khachHangId).orElse(null);
        if (khachHang == null) return null;

        Venue venue = null;
        if (dto.getIdVenue() != null) {
            venue = venueRepository.findById(dto.getIdVenue()).orElse(null);
        }

        SanBong sanBong = null;
        if (dto.getIdSanBong() != null) {
            sanBong = sanBongRepository.findById(dto.getIdSanBong()).orElse(null);
        }

        DanhGia entity = DanhGia.builder()
                .khachHang(khachHang)
                .venue(venue)
                .sanBong(sanBong)
                .rating(dto.getRating() != null ? dto.getRating() : 5)
                .comment(dto.getComment())
                .imageUrl(dto.getImageUrl())
                .deletedAt(false)
                .build();

        DanhGia saved = danhGiaRepository.save(entity);
        return toDTO(saved);
    }

    @Override
    public Double getAverageRating(Integer venueId) {
        Double avg = danhGiaRepository.getAverageRatingForVenue(venueId);
        return avg != null ? Math.round(avg * 10.0) / 10.0 : 4.8;
    }
}
