package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.VenueDTO;
import org.example.datn_football.entity.SanBong;
import org.example.datn_football.entity.Venue;
import org.example.datn_football.repository.DanhGiaRepository;
import org.example.datn_football.repository.VenueRepository;
import org.example.datn_football.service.VenueService;
import org.example.datn_football.util.DistanceUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.text.Normalizer;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.Objects;
import java.util.regex.Pattern;
import org.example.datn_football.entity.ThamSo;
import org.example.datn_football.repository.ThamSoRepository;
import java.time.LocalTime;
import java.util.stream.Collectors;

@Service
public class VenueServiceImpl implements VenueService {

    private final VenueRepository venueRepository;
    private final DanhGiaRepository danhGiaRepository;
    private final org.example.datn_football.repository.SanBongRepository sanBongRepository;
    private final ThamSoRepository thamSoRepository;

    private static final Pattern NONLATIN = Pattern.compile("[^\\w-]");
    private static final Pattern WHITESPACE = Pattern.compile("[\\s]");

    @Autowired
    public VenueServiceImpl(VenueRepository venueRepository, 
                            DanhGiaRepository danhGiaRepository,
                            org.example.datn_football.repository.SanBongRepository sanBongRepository,
                            ThamSoRepository thamSoRepository) {
        this.venueRepository = venueRepository;
        this.danhGiaRepository = danhGiaRepository;
        this.sanBongRepository = sanBongRepository;
        this.thamSoRepository = thamSoRepository;
    }

    @Override
    public List<VenueDTO> getAllActive() {
        return venueRepository.findAllActive().stream()
                .map(v -> toDTO(v, null, null))
                .collect(Collectors.toList());
    }

    @Override
    public List<VenueDTO> getAllVisible() {
        return venueRepository.findAllVisible().stream()
                .map(v -> toDTO(v, null, null))
                .collect(Collectors.toList());
    }

    @Override
    public List<VenueDTO> getNearbyVenues(Double userLat, Double userLng, Integer sportId, Double radiusKm, String sortBy) {
        List<Venue> venues;
        if (sportId != null && sportId > 0) {
            venues = venueRepository.findVenuesBySportId(sportId);
        } else {
            venues = venueRepository.findAllVisible();
        }

        List<VenueDTO> dtoList = venues.stream()
                .map(v -> toDTO(v, userLat, userLng, sportId))
                .filter(dto -> {
                    if (sportId != null && sportId > 0 && (dto.getAvailableCourtsCount() == null || dto.getAvailableCourtsCount() <= 0)) {
                        return false;
                    }
                    if (radiusKm != null && radiusKm > 0 && dto.getDistanceKm() != null) {
                        return dto.getDistanceKm() <= radiusKm;
                    }
                    return true;
                })
                .collect(Collectors.toList());

        // Sort by criteria
        if ("rating".equalsIgnoreCase(sortBy)) {
            dtoList.sort(Comparator.comparing(v -> v.getAvgRating() != null ? v.getAvgRating() : 0.0, Comparator.reverseOrder()));
        } else if ("price".equalsIgnoreCase(sortBy)) {
            dtoList.sort(Comparator.comparing(v -> v.getMinPrice() != null ? v.getMinPrice() : Double.MAX_VALUE));
        } else {
            // Default: Nearest first (distance ASC)
            dtoList.sort(Comparator.comparing(v -> v.getDistanceKm() != null ? v.getDistanceKm() : Double.MAX_VALUE));
        }

        return dtoList;
    }

    @Override
    public List<VenueDTO> searchVenues(Double userLat, Double userLng, Integer sportId, String keyword, String area, String courtType, Double minPrice, Double maxPrice, String sortBy) {
        List<Venue> venues;
        if (sportId != null && sportId > 0) {
            venues = venueRepository.findVenuesBySportId(sportId);
        } else {
            venues = venueRepository.findAllVisible();
        }

        final String ct = (courtType != null && !courtType.trim().isEmpty()) ? courtType.trim().toLowerCase() : null;

        List<VenueDTO> dtoList = venues.stream()
                .map(v -> toDTO(v, userLat, userLng, sportId))
                .filter(dto -> {
                    if (sportId != null && sportId > 0 && (dto.getAvailableCourtsCount() == null || dto.getAvailableCourtsCount() <= 0)) {
                        return false;
                    }
                    if (keyword != null && !keyword.trim().isEmpty() && !matchKeyword(dto, keyword)) {
                        return false;
                    }
                    if (area != null && !area.trim().isEmpty() && !matchArea(dto, area)) {
                        return false;
                    }
                    if (ct != null && dto.getCourtTypes() != null) {
                        boolean matchCourt = dto.getCourtTypes().stream().anyMatch(t -> t != null && t.toLowerCase().contains(ct));
                        if (!matchCourt) return false;
                    }
                    if (minPrice != null && dto.getMinPrice() != null && dto.getMinPrice() < minPrice) {
                        return false;
                    }
                    if (maxPrice != null && dto.getMinPrice() != null && dto.getMinPrice() > maxPrice) {
                        return false;
                    }
                    return true;
                })
                .collect(Collectors.toList());

        if ("rating".equalsIgnoreCase(sortBy)) {
            dtoList.sort(Comparator.comparing(v -> v.getAvgRating() != null ? v.getAvgRating() : 0.0, Comparator.reverseOrder()));
        } else if ("price_asc".equalsIgnoreCase(sortBy) || "price".equalsIgnoreCase(sortBy)) {
            dtoList.sort(Comparator.comparing(v -> v.getMinPrice() != null ? v.getMinPrice() : Double.MAX_VALUE));
        } else if ("price_desc".equalsIgnoreCase(sortBy)) {
            dtoList.sort(Comparator.comparing(v -> v.getMinPrice() != null ? v.getMinPrice() : 0.0, Comparator.reverseOrder()));
        } else if ("name_asc".equalsIgnoreCase(sortBy)) {
            dtoList.sort(Comparator.comparing(v -> v.getName() != null ? v.getName().toLowerCase() : ""));
        } else {
            dtoList.sort(Comparator.comparing(v -> v.getDistanceKm() != null ? v.getDistanceKm() : Double.MAX_VALUE));
        }

        return dtoList;
    }

    private String normalizeText(String input) {
        if (input == null) return "";
        String normalized = Normalizer.normalize(input, Normalizer.Form.NFD);
        Pattern pattern = Pattern.compile("\\p{InCombiningDiacriticalMarks}+");
        return pattern.matcher(normalized).replaceAll("")
                .replace("đ", "d").replace("Đ", "D")
                .toLowerCase().trim();
    }

    private String cleanAdminPrefix(String str) {
        if (str == null || str.trim().isEmpty()) return "";
        String s = normalizeText(str);
        s = s.replaceAll("\\btp\\.?\\s*hcm\\b", "ho chi minh")
                .replaceAll("\\btphcm\\b", "ho chi minh")
                .replaceAll("\\bsai gon\\b", "ho chi minh")
                .replaceAll("\\bhn\\b", "ha noi");
        s = s.replaceAll("\\b(thanh pho|tinh|tp\\.?|quan|huyen|thi xa|tx\\.?|phuong|xa|thi tran|tt\\.?)\\b", " ");
        return s.replaceAll("\\s+", " ").trim();
    }

    private boolean matchArea(VenueDTO dto, String area) {
        if (area == null || area.trim().isEmpty()) return true;
        String[] parts = area.split("[,;\\-]");
        String vProvince = cleanAdminPrefix(dto.getProvince());
        String vDistrict = cleanAdminPrefix(dto.getDistrict());
        String vWard = cleanAdminPrefix(dto.getWard());
        String vAddress = cleanAdminPrefix(dto.getAddress());
        String vCombined = (vWard + " " + vDistrict + " " + vProvince + " " + vAddress).trim();

        for (String p : parts) {
            String cleanPart = cleanAdminPrefix(p);
            if (cleanPart.isEmpty()) continue;
            boolean matched = vCombined.contains(cleanPart)
                    || (!vProvince.isEmpty() && (cleanPart.contains(vProvince) || vProvince.contains(cleanPart)))
                    || (!vDistrict.isEmpty() && (cleanPart.contains(vDistrict) || vDistrict.contains(cleanPart)))
                    || (!vWard.isEmpty() && (cleanPart.contains(vWard) || vWard.contains(cleanPart)));
            if (!matched) return false;
        }
        return true;
    }

    private boolean matchKeyword(VenueDTO dto, String keyword) {
        if (keyword == null || keyword.trim().isEmpty()) return true;
        String kw = normalizeText(keyword);
        String name = normalizeText(dto.getName());
        String address = normalizeText(dto.getAddress());
        return (name != null && name.contains(kw)) || (address != null && address.contains(kw));
    }

    @Override
    public VenueDTO getById(Integer id, Double userLat, Double userLng) {
        return venueRepository.findById(id)
                .map(v -> toDTO(v, userLat, userLng))
                .orElse(null);
    }

    @Override
    public VenueDTO getBySlug(String slug) {
        return venueRepository.findBySlugAndDeletedAtFalse(slug)
                .map(v -> toDTO(v, null, null))
                .orElse(null);
    }

    private void validateVenue(VenueDTO dto, Integer excludeId) {
        if (dto == null) {
            throw new IllegalArgumentException("Dữ liệu cơ sở không được để trống!");
        }
        if (dto.getName() == null || dto.getName().trim().isEmpty()) {
            throw new IllegalArgumentException("Tên cơ sở không được để trống!");
        }
        String cleanName = dto.getName().trim();
        if (cleanName.length() < 3 || cleanName.length() > 100) {
            throw new IllegalArgumentException("Tên cơ sở phải từ 3 đến 100 ký tự!");
        }
        if (dto.getAddress() == null || dto.getAddress().trim().isEmpty()) {
            throw new IllegalArgumentException("Địa chỉ cơ sở không được để trống!");
        }
        if (dto.getPhone() != null && !dto.getPhone().trim().isEmpty()) {
            String cleanPhone = dto.getPhone().trim();
            if (!cleanPhone.matches("^(03|05|07|08|09)[0-9]{8}$")) {
                throw new IllegalArgumentException("Số điện thoại cơ sở không hợp lệ (gồm 10 chữ số bắt đầu bằng 03, 05, 07, 08, 09)!");
            }
        }

        // Kiểm tra trùng tên cơ sở
        List<Venue> dupList = venueRepository.findByNameIgnoreCaseAndDeletedAtFalse(cleanName);
        if (dupList != null && !dupList.isEmpty()) {
            boolean isDuplicate = (excludeId == null)
                    ? true
                    : dupList.stream().anyMatch(v -> !v.getId().equals(excludeId));
            if (isDuplicate) {
                throw new IllegalArgumentException("Cơ sở thể thao \"" + cleanName + "\" đã tồn tại trong hệ thống!");
            }
        }
    }

    @Override
    public VenueDTO create(VenueDTO venueDTO) {
        validateVenue(venueDTO, null);
        Venue venue = toEntity(venueDTO);
        venue.setName(venueDTO.getName().trim());
        if (venue.getSlug() == null || venue.getSlug().trim().isEmpty()) {
            venue.setSlug(toSlug(venue.getName()));
        }
        venue.setDeletedAt(false);
        if (venue.getStatus() == null) {
            venue.setStatus("ACTIVE");
        }
        Venue saved = venueRepository.save(venue);
        return toDTO(saved, null, null);
    }

    @Override
    public VenueDTO update(Integer id, VenueDTO venueDTO) {
        validateVenue(venueDTO, id);
        Venue existing = venueRepository.findById(id).orElse(null);
        if (existing == null) {
            return null;
        }
        existing.setName(venueDTO.getName().trim());
        if (venueDTO.getSlug() != null && !venueDTO.getSlug().trim().isEmpty()) {
            existing.setSlug(venueDTO.getSlug());
        }
        existing.setDescription(venueDTO.getDescription());
        existing.setAddress(venueDTO.getAddress());
        existing.setProvince(venueDTO.getProvince());
        existing.setDistrict(venueDTO.getDistrict());
        existing.setWard(venueDTO.getWard());
        existing.setLatitude(venueDTO.getLatitude());
        existing.setLongitude(venueDTO.getLongitude());
        existing.setMapUrl(venueDTO.getMapUrl());
        existing.setPhone(venueDTO.getPhone() != null ? venueDTO.getPhone().trim() : null);
        existing.setEmail(venueDTO.getEmail());
        existing.setOpeningTime(venueDTO.getOpeningTime());
        existing.setClosingTime(venueDTO.getClosingTime());
        existing.setAvatarUrl(venueDTO.getAvatarUrl());
        existing.setAmenities(venueDTO.getAmenities());
        existing.setStatus(venueDTO.getStatus());
        Venue updated = venueRepository.save(existing);
        return toDTO(updated, null, null);
    }

    @Override
    public void delete(Integer id) {
        Venue venue = venueRepository.findById(id).orElse(null);
        if (venue == null) {
            return;
        }

        List<SanBong> sbs = sanBongRepository.findByVenueId(id);
        if (sbs != null && !sbs.isEmpty()) {
            throw new IllegalStateException("Không thể xóa cơ sở \"" + venue.getName() + 
                    "\" vì hiện đang có " + sbs.size() + " sân bóng thuộc cơ sở này! Vui lòng chuyển hoặc xóa các sân bóng trước.");
        }

        venueRepository.softDelete(id);
    }

    @Override
    public VenueDTO toDTO(Venue venue, Double userLat, Double userLng) {
        return toDTO(venue, userLat, userLng, null);
    }

    @Override
    public VenueDTO toDTO(Venue venue, Double userLat, Double userLng, Integer sportId) {
        if (venue == null) return null;

        Double distance = null;
        if (userLat != null && userLng != null && venue.getLatitude() != null && venue.getLongitude() != null) {
            distance = DistanceUtil.calculateDistanceKm(userLat, userLng, venue.getLatitude(), venue.getLongitude());
        }

        Double avgRating = danhGiaRepository.getAverageRatingForVenue(venue.getId());
        if (avgRating == null) {
            avgRating = 4.8; // Default initial rating
        } else {
            avgRating = Math.round(avgRating * 10.0) / 10.0;
        }

        Integer totalReviews = danhGiaRepository.countReviewsForVenue(venue.getId());
        if (totalReviews == null) totalReviews = 0;

        List<String> sportsAvailable = new ArrayList<>();
        List<String> courtTypes = new ArrayList<>();
        Double minPrice = null;
        int courtsCount = 0;
        if (venue.getSanBongs() != null) {
            // Count active courts for this sport (or all active if sportId is null)
            courtsCount = (int) venue.getSanBongs().stream()
                    .filter(sb -> !Boolean.TRUE.equals(sb.isDeletedAt()))
                    .filter(sb -> sb.getTrangThai() != null && (sb.getTrangThai().toLowerCase().contains("hoạt động") || sb.getTrangThai().toLowerCase().contains("active")))
                    .filter(sb -> {
                        if (sportId == null) return true;
                        Integer sId = sb.getSport() != null ? sb.getSport().getId() : (sb.getLoaiSan() != null && sb.getLoaiSan().getSport() != null ? sb.getLoaiSan().getSport().getId() : null);
                        return sportId.equals(sId);
                    })
                    .count();

            sportsAvailable = venue.getSanBongs().stream()
                    .filter(sb -> !Boolean.TRUE.equals(sb.isDeletedAt()))
                    .filter(sb -> sb.getTrangThai() != null && (sb.getTrangThai().toLowerCase().contains("hoạt động") || sb.getTrangThai().toLowerCase().contains("active")))
                    .map(sb -> sb.getSport() != null ? sb.getSport().getName() : (sb.getLoaiSan() != null && sb.getLoaiSan().getSport() != null ? sb.getLoaiSan().getSport().getName() : null))
                    .filter(Objects::nonNull)
                    .distinct()
                    .collect(Collectors.toList());

            courtTypes = venue.getSanBongs().stream()
                    .filter(sb -> !Boolean.TRUE.equals(sb.isDeletedAt()))
                    .filter(sb -> sb.getTrangThai() != null && (sb.getTrangThai().toLowerCase().contains("hoạt động") || sb.getTrangThai().toLowerCase().contains("active")))
                    .filter(sb -> sb.getLoaiSan() != null)
                    .filter(sb -> {
                        if (sportId == null) return true;
                        Integer sId = sb.getSport() != null ? sb.getSport().getId() : (sb.getLoaiSan() != null && sb.getLoaiSan().getSport() != null ? sb.getLoaiSan().getSport().getId() : null);
                        return sportId.equals(sId);
                    })
                    .map(sb -> sb.getLoaiSan().getTenLoaiSan())
                    .filter(Objects::nonNull)
                    .distinct()
                    .collect(Collectors.toList());

            // Compute minPrice strictly for active courts of the selected sport (or all sports if sportId is null)
            for (SanBong sb : venue.getSanBongs()) {
                if (Boolean.TRUE.equals(sb.isDeletedAt())) continue;
                if (sb.getTrangThai() == null || (!sb.getTrangThai().toLowerCase().contains("hoạt động") && !sb.getTrangThai().toLowerCase().contains("active"))) continue;
                if (sportId != null && sb.getSport() != null && !sportId.equals(sb.getSport().getId())) continue;
                if (sb.getList() != null) {
                    for (org.example.datn_football.entity.SanCa sc : sb.getList()) {
                        if (sc.getGia() != null && sc.getGia() > 0) {
                            if (minPrice == null || sc.getGia() < minPrice) {
                                minPrice = sc.getGia();
                            }
                        }
                    }
                }
            }
        }

        if (minPrice == null) {
            minPrice = 200000.0;
        }

        LocalTime opening = venue.getOpeningTime();
        LocalTime closing = venue.getClosingTime();

        try {
            if (thamSoRepository != null) {
                ThamSo tsOpen = thamSoRepository.findByTenThamSo("TS_Gio_Mo_Cua");
                if (tsOpen == null) tsOpen = thamSoRepository.findByMaThamSo("TS_Gio_Mo_Cua");
                if (tsOpen != null && tsOpen.isTrangThai() && tsOpen.getGiaTri() != null) {
                    LocalTime parsed = parseTime(tsOpen.getGiaTri());
                    if (parsed != null) {
                        opening = parsed;
                    }
                }

                ThamSo tsClose = thamSoRepository.findByTenThamSo("TS_Gio_Dong_Cua");
                if (tsClose == null) tsClose = thamSoRepository.findByMaThamSo("TS_Gio_Dong_Cua");
                if (tsClose != null && tsClose.isTrangThai() && tsClose.getGiaTri() != null) {
                    LocalTime parsed = parseTime(tsClose.getGiaTri());
                    if (parsed != null) {
                        closing = parsed;
                    }
                }
            }
        } catch (Exception ignored) {}

        return VenueDTO.builder()
                .id(venue.getId())
                .name(venue.getName())
                .slug(venue.getSlug())
                .description(venue.getDescription())
                .address(venue.getAddress())
                .province(venue.getProvince())
                .district(venue.getDistrict())
                .ward(venue.getWard())
                .latitude(venue.getLatitude())
                .longitude(venue.getLongitude())
                .mapUrl(venue.getMapUrl())
                .phone(venue.getPhone())
                .email(venue.getEmail())
                .openingTime(opening != null ? opening : LocalTime.of(6, 0))
                .closingTime(closing != null ? closing : LocalTime.of(22, 0))
                .avatarUrl(venue.getAvatarUrl())
                .amenities(venue.getAmenities())
                .status(venue.getStatus())
                .ownerId(venue.getOwnerId())
                .distanceKm(distance)
                .avgRating(avgRating)
                .totalReviews(totalReviews)
                .minPrice(minPrice)
                .sportsAvailable(sportsAvailable)
                .courtTypes(courtTypes)
                .availableCourtsCount(courtsCount)
                .build();
    }

    @Override
    public Venue toEntity(VenueDTO dto) {
        if (dto == null) return null;
        return Venue.builder()
                .id(dto.getId())
                .name(dto.getName())
                .slug(dto.getSlug())
                .description(dto.getDescription())
                .address(dto.getAddress())
                .province(dto.getProvince())
                .district(dto.getDistrict())
                .ward(dto.getWard())
                .latitude(dto.getLatitude())
                .longitude(dto.getLongitude())
                .mapUrl(dto.getMapUrl())
                .phone(dto.getPhone())
                .email(dto.getEmail())
                .openingTime(dto.getOpeningTime())
                .closingTime(dto.getClosingTime())
                .avatarUrl(dto.getAvatarUrl())
                .amenities(dto.getAmenities())
                .status(dto.getStatus())
                .ownerId(dto.getOwnerId())
                .build();
    }

    private LocalTime parseTime(String val) {
        if (val == null) return null;
        val = val.trim();
        if (val.isEmpty()) return null;
        try {
            if (val.contains(":")) {
                String[] parts = val.split(":");
                int h = Integer.parseInt(parts[0].trim());
                int m = parts.length > 1 ? Integer.parseInt(parts[1].trim()) : 0;
                return LocalTime.of(h, m);
            } else {
                int h = Integer.parseInt(val.replaceAll("[^0-9]", ""));
                return LocalTime.of(h, 0);
            }
        } catch (Exception e) {
            return null;
        }
    }

    private String toSlug(String input) {
        if (input == null) return "";
        String nowhitespace = WHITESPACE.matcher(input).replaceAll("-");
        String normalized = Normalizer.normalize(nowhitespace, Normalizer.Form.NFD);
        String slug = NONLATIN.matcher(normalized).replaceAll("");
        return slug.toLowerCase(Locale.ENGLISH);
    }
}
