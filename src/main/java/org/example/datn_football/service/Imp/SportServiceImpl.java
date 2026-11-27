package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.SportDTO;
import org.example.datn_football.entity.LoaiSan;
import org.example.datn_football.entity.SanBong;
import org.example.datn_football.entity.Sport;
import org.example.datn_football.repository.LoaiSanRepository;
import org.example.datn_football.repository.SanBongRepository;
import org.example.datn_football.repository.SportRepository;
import org.example.datn_football.service.SportService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.text.Normalizer;
import java.util.List;
import java.util.Locale;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

@Service
public class SportServiceImpl implements SportService {

    private final SportRepository sportRepository;
    private final SanBongRepository sanBongRepository;
    private final LoaiSanRepository loaiSanRepository;

    private static final Pattern NONLATIN = Pattern.compile("[^\\w-]");
    private static final Pattern WHITESPACE = Pattern.compile("[\\s]");

    @Autowired
    public SportServiceImpl(SportRepository sportRepository,
                            SanBongRepository sanBongRepository,
                            LoaiSanRepository loaiSanRepository) {
        this.sportRepository = sportRepository;
        this.sanBongRepository = sanBongRepository;
        this.loaiSanRepository = loaiSanRepository;
    }

    @Override
    public List<SportDTO> getAllActive() {
        return sportRepository.findAllActive().stream()
                .map(this::toDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<SportDTO> getAllVisible() {
        return sportRepository.findAllVisible().stream()
                .map(this::toDTO)
                .filter(dto -> dto != null && dto.getTotalCourts() != null && dto.getTotalCourts() > 0)
                .collect(Collectors.toList());
    }

    @Override
    public SportDTO getById(Integer id) {
        return sportRepository.findById(id)
                .map(this::toDTO)
                .orElse(null);
    }

    @Override
    public SportDTO getBySlug(String slug) {
        return sportRepository.findBySlugAndDeletedAtFalse(slug)
                .map(this::toDTO)
                .orElse(null);
    }

    @Override
    public SportDTO create(SportDTO sportDTO) {
        if (sportDTO == null || sportDTO.getName() == null || sportDTO.getName().trim().isEmpty()) {
            throw new IllegalArgumentException("Tên môn thể thao không được để trống!");
        }
        String cleanName = sportDTO.getName().trim();
        if (cleanName.length() < 2 || cleanName.length() > 50) {
            throw new IllegalArgumentException("Tên môn thể thao phải từ 2 đến 50 ký tự!");
        }
        List<Sport> all = sportRepository.findAllActive();
        if (all.stream().anyMatch(s -> s.getName() != null && s.getName().trim().equalsIgnoreCase(cleanName))) {
            throw new IllegalArgumentException("Môn thể thao \"" + cleanName + "\" đã tồn tại trong hệ thống!");
        }

        Sport sport = toEntity(sportDTO);
        sport.setName(cleanName);
        if (sport.getSlug() == null || sport.getSlug().trim().isEmpty()) {
            sport.setSlug(toSlug(sport.getName()));
        }
        sport.setDeletedAt(false);
        if (sport.getStatus() == null) {
            sport.setStatus("ACTIVE");
        }
        Sport saved = sportRepository.save(sport);
        return toDTO(saved);
    }

    @Override
    public SportDTO update(Integer id, SportDTO sportDTO) {
        if (sportDTO == null || sportDTO.getName() == null || sportDTO.getName().trim().isEmpty()) {
            throw new IllegalArgumentException("Tên môn thể thao không được để trống!");
        }
        String cleanName = sportDTO.getName().trim();
        if (cleanName.length() < 2 || cleanName.length() > 50) {
            throw new IllegalArgumentException("Tên môn thể thao phải từ 2 đến 50 ký tự!");
        }
        List<Sport> all = sportRepository.findAllActive();
        if (all.stream().anyMatch(s -> !s.getId().equals(id) && s.getName() != null && s.getName().trim().equalsIgnoreCase(cleanName))) {
            throw new IllegalArgumentException("Môn thể thao \"" + cleanName + "\" đã được sử dụng bởi môn khác!");
        }

        Sport existing = sportRepository.findById(id).orElse(null);
        if (existing == null) {
            return null;
        }
        existing.setName(cleanName);
        if (sportDTO.getSlug() != null && !sportDTO.getSlug().trim().isEmpty()) {
            existing.setSlug(sportDTO.getSlug());
        }
        existing.setIcon(sportDTO.getIcon());
        existing.setImage(sportDTO.getImage());
        existing.setDescription(sportDTO.getDescription());
        existing.setStatus(sportDTO.getStatus());
        Sport updated = sportRepository.save(existing);
        return toDTO(updated);
    }

    @Override
    public void delete(Integer id) {
        Sport sport = sportRepository.findById(id).orElse(null);
        if (sport == null) {
            return;
        }

        // 1. Kiểm tra số sân bóng đang liên kết với môn thể thao này
        List<SanBong> sbs = sanBongRepository.findBySportId(id);
        if (sbs != null && !sbs.isEmpty()) {
            throw new IllegalStateException("Không thể xóa môn thể thao \"" + sport.getName() + 
                    "\" vì hiện đang có " + sbs.size() + " sân bóng liên kết! Vui lòng chuyển hoặc xóa các sân bóng trước.");
        }

        // 2. Kiểm tra số loại sân đang thuộc môn thể thao này
        List<LoaiSan> loaiSans = loaiSanRepository.findBySportId(id);
        if (loaiSans != null && !loaiSans.isEmpty()) {
            throw new IllegalStateException("Không thể xóa môn thể thao \"" + sport.getName() + 
                    "\" vì hiện đang có " + loaiSans.size() + " loại sân liên kết! Vui lòng xóa hoặc chuyển các loại sân trước.");
        }

        sportRepository.softDelete(id);
    }

    @Override
    public SportDTO toDTO(Sport sport) {
        if (sport == null) return null;
        int count = 0;
        if (sanBongRepository != null) {
            List<SanBong> sbs = sanBongRepository.findBySportId(sport.getId());
            if (sbs != null) {
                count = (int) sbs.stream()
                        .filter(sb -> !Boolean.TRUE.equals(sb.isDeletedAt()))
                        .filter(sb -> sb.getTrangThai() != null && (sb.getTrangThai().toLowerCase().contains("hoạt động") || sb.getTrangThai().toLowerCase().contains("active")))
                        .count();
            }
        } else if (sport.getSanBongs() != null) {
            count = (int) sport.getSanBongs().stream()
                    .filter(sb -> !Boolean.TRUE.equals(sb.isDeletedAt()))
                    .filter(sb -> sb.getTrangThai() != null && (sb.getTrangThai().toLowerCase().contains("hoạt động") || sb.getTrangThai().toLowerCase().contains("active")))
                    .count();
        }
        return SportDTO.builder()
                .id(sport.getId())
                .name(sport.getName())
                .slug(sport.getSlug())
                .icon(sport.getIcon())
                .image(sport.getImage())
                .description(sport.getDescription())
                .status(sport.getStatus())
                .totalCourts(count)
                .createdAt(sport.getCreatedAt())
                .updatedAt(sport.getUpdatedAt())
                .build();
    }

    @Override
    public Sport toEntity(SportDTO dto) {
        if (dto == null) return null;
        return Sport.builder()
                .id(dto.getId())
                .name(dto.getName())
                .slug(dto.getSlug())
                .icon(dto.getIcon())
                .image(dto.getImage())
                .description(dto.getDescription())
                .status(dto.getStatus())
                .build();
    }

    private String toSlug(String input) {
        if (input == null) return "";
        String nowhitespace = WHITESPACE.matcher(input).replaceAll("-");
        String normalized = Normalizer.normalize(nowhitespace, Normalizer.Form.NFD);
        String slug = NONLATIN.matcher(normalized).replaceAll("");
        return slug.toLowerCase(Locale.ENGLISH);
    }
}
