package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.SanBongDTO;
import org.example.datn_football.entity.LoaiSan;
import org.example.datn_football.entity.SanBong;
import org.example.datn_football.entity.Sport;
import org.example.datn_football.entity.Venue;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.LoaiSanRepository;
import org.example.datn_football.repository.SanBongRepository;
import org.example.datn_football.repository.SanCaRepository;
import org.example.datn_football.repository.SportRepository;
import org.example.datn_football.repository.VenueRepository;
import org.example.datn_football.service.SanBongService;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.stereotype.Service;

import java.text.NumberFormat;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.stream.Collectors;

@Service
public class SanBongServiceImp implements SanBongService {

    private final LoaiSanRepository loaiSanRepository;
    private final SanBongRepository sanBongRepository;
    private final VenueRepository venueRepository;
    private final SportRepository sportRepository;
    private final SanCaRepository sanCaRepository;
    private final org.example.datn_football.repository.HoaDonChiTietRepository hoaDonChiTietRepository;
    private final ModelMapper modelMapper;

    @Autowired
    public SanBongServiceImp(LoaiSanRepository loaiSanRepository,
                             SanBongRepository sanBongRepository,
                             VenueRepository venueRepository,
                             SportRepository sportRepository,
                             SanCaRepository sanCaRepository,
                             org.example.datn_football.repository.HoaDonChiTietRepository hoaDonChiTietRepository,
                             ModelMapper modelMapper) {
        this.loaiSanRepository = loaiSanRepository;
        this.sanBongRepository = sanBongRepository;
        this.venueRepository = venueRepository;
        this.sportRepository = sportRepository;
        this.sanCaRepository = sanCaRepository;
        this.hoaDonChiTietRepository = hoaDonChiTietRepository;
        this.modelMapper = modelMapper;
    }

    private void enrichPrice(List<SanBongDTO> dtos) {
        if (dtos == null || dtos.isEmpty()) return;
        List<Object[]> priceStats = sanCaRepository.findMinMaxGiaGroupBySanBong();
        Map<Integer, Object[]> priceMap = new HashMap<>();
        for (Object[] row : priceStats) {
            if (row != null && row[0] != null) {
                priceMap.put(((Number) row[0]).intValue(), row);
            }
        }
        NumberFormat nf = NumberFormat.getInstance(new Locale("vi", "VN"));
        for (SanBongDTO dto : dtos) {
            Object[] row = priceMap.get(dto.getId());
            if (row != null && row[1] != null && row[2] != null) {
                Double min = ((Number) row[1]).doubleValue();
                Double max = ((Number) row[2]).doubleValue();
                dto.setGiaMin(min);
                dto.setGiaMax(max);
                if (min.equals(max)) {
                    dto.setGiaFormatted(nf.format(min) + " đ");
                } else {
                    dto.setGiaFormatted(nf.format(min) + " - " + nf.format(max) + " đ");
                }
            } else {
                dto.setGiaFormatted("Chưa có giá");
            }
        }
    }

    private SanBongDTO mapToDTO(SanBong sanBong) {
        if (sanBong == null) return null;
        SanBongDTO dto = modelMapper.map(sanBong, SanBongDTO.class);
        if (sanBong.getLoaiSan() != null) {
            dto.setIdLoaiSan(sanBong.getLoaiSan().getId());
            dto.setTenLoaiSan(sanBong.getLoaiSan().getTenLoaiSan());
        }
        if (sanBong.getVenue() != null) {
            dto.setIdVenue(sanBong.getVenue().getId());
            dto.setTenVenue(sanBong.getVenue().getName());
        }
        if (sanBong.getSport() != null) {
            dto.setIdSport(sanBong.getSport().getId());
            dto.setTenSport(sanBong.getSport().getName());
        }
        return dto;
    }

    @Override
    public List<SanBongDTO> getAll() {
        List<SanBongDTO> dtos = sanBongRepository.findAll().stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
        enrichPrice(dtos);
        return dtos;
    }

    @Override
    public SanBongDTO getOne(Integer id) {
        SanBong sanBong = sanBongRepository.findById(id)
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại sân ID: " + id));
        SanBongDTO dto = mapToDTO(sanBong);
        enrichPrice(Collections.singletonList(dto));
        return dto;
    }

    private void validateSanBong(SanBongDTO dto, Integer excludeId) {
        if (dto == null) {
            throw new IllegalArgumentException("Dữ liệu sân bóng không được để trống!");
        }
        if (dto.getTenSanBong() == null || dto.getTenSanBong().trim().isEmpty()) {
            throw new IllegalArgumentException("Tên sân bóng không được để trống!");
        }
        String cleanName = dto.getTenSanBong().trim();
        if (cleanName.length() < 2 || cleanName.length() > 50) {
            throw new IllegalArgumentException("Tên sân bóng phải từ 2 đến 50 ký tự!");
        }
        if (dto.getIdLoaiSan() == null) {
            throw new IllegalArgumentException("Vui lòng chọn loại sân cho sân bóng!");
        }
        if (dto.getIdVenue() != null) {
            List<SanBong> existList = sanBongRepository.findByVenueId(dto.getIdVenue());
            if (existList != null && !existList.isEmpty()) {
                boolean isDuplicate = (excludeId == null)
                        ? existList.stream().anyMatch(sb -> sb.getTenSanBong() != null && sb.getTenSanBong().trim().equalsIgnoreCase(cleanName))
                        : existList.stream().anyMatch(sb -> !sb.getId().equals(excludeId) && sb.getTenSanBong() != null && sb.getTenSanBong().trim().equalsIgnoreCase(cleanName));
                if (isDuplicate) {
                    throw new IllegalArgumentException("Sân bóng \"" + cleanName + "\" đã tồn tại tại cơ sở này!");
                }
            }
        }
    }

    @Override
    public SanBongDTO save(SanBongDTO sanBongDTO) {
        validateSanBong(sanBongDTO, null);
        LoaiSan loaiSan = loaiSanRepository.findById(sanBongDTO.getIdLoaiSan())
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại loại sân ID: " + sanBongDTO.getIdLoaiSan()));
        SanBong sanBong = modelMapper.map(sanBongDTO, SanBong.class);
        sanBong.setTenSanBong(sanBongDTO.getTenSanBong().trim());
        sanBong.setLoaiSan(loaiSan);
        sanBong.setTrangThai("Hoạt động");
        sanBong.setDeletedAt(false);

        if (sanBongDTO.getIdVenue() != null) {
            venueRepository.findById(sanBongDTO.getIdVenue()).ifPresent(sanBong::setVenue);
        }
        if (sanBongDTO.getIdSport() != null) {
            sportRepository.findById(sanBongDTO.getIdSport()).ifPresent(sanBong::setSport);
        } else if (loaiSan.getSport() != null) {
            sanBong.setSport(loaiSan.getSport());
        }

        SanBong sanBongSave = sanBongRepository.save(sanBong);
        SanBongDTO dto = mapToDTO(sanBongSave);
        enrichPrice(Collections.singletonList(dto));
        return dto;
    }

    @Override
    public SanBongDTO update(Integer id, SanBongDTO sanBongDTO) {
        validateSanBong(sanBongDTO, id);
        LoaiSan loaiSan = loaiSanRepository.findById(sanBongDTO.getIdLoaiSan())
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại loại sân ID: " + sanBongDTO.getIdLoaiSan()));
        SanBong sanBong = sanBongRepository.findById(id)
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại sân ID: " + id));

        sanBong.setTenSanBong(sanBongDTO.getTenSanBong().trim());
        sanBong.setTrangThai(sanBongDTO.getTrangThai());
        sanBong.setLoaiSan(loaiSan);

        if (sanBongDTO.getIdVenue() != null) {
            venueRepository.findById(sanBongDTO.getIdVenue()).ifPresent(sanBong::setVenue);
        }
        if (sanBongDTO.getIdSport() != null) {
            sportRepository.findById(sanBongDTO.getIdSport()).ifPresent(sanBong::setSport);
        }

        SanBong sanBongUpdate = sanBongRepository.save(sanBong);
        SanBongDTO dto = mapToDTO(sanBongUpdate);
        enrichPrice(Collections.singletonList(dto));
        return dto;
    }

    @Override
    public void delete(Integer id) {
        deletedAt(id);
    }

    @Override
    public List<SanBongDTO> getAllJoinFetch() {
        List<SanBongDTO> dtos = sanBongRepository.getAllJoinFetch().stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
        enrichPrice(dtos);
        return dtos;
    }

    @Override
    public List<SanBongDTO> getAllJoinFetchActive() {
        List<SanBongDTO> dtos = sanBongRepository.getAllJoinFetchActive().stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
        enrichPrice(dtos);
        return dtos;
    }

    @Override
    public void deletedAt(Integer id) {
        SanBong sanBong = sanBongRepository.findById(id)
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại sân ID: " + id));

        Long activeBookings = hoaDonChiTietRepository.countActiveBookingsBySanBongId(id);
        if (activeBookings != null && activeBookings > 0) {
            throw new IllegalStateException("Không thể xóa sân bóng \"" + sanBong.getTenSanBong() + 
                    "\" vì hiện đang có " + activeBookings + " lịch đặt sân chưa hoàn thành hoặc đang chờ nhận sân! Vui lòng kiểm tra và xử lý các đơn đặt sân trước.");
        }

        sanBongRepository.deletedAt(id);
    }

    @Override
    public Page<SanBongDTO> pages(Integer pageNo, Integer pageSize) {
        Pageable pageable = PageRequest.of(pageNo, pageSize);
        Page<SanBong> sanBongPage = sanBongRepository.getAllJoinFetchPageable(pageable);
        return sanBongPage.map(this::mapToDTO);
    }

    @Override
    public List<SanBongDTO> getSanBongsByLoaiSanId(Integer loaiSanId) {
        return sanBongRepository.findByLoaiSanId(loaiSanId).stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<SanBongDTO> getSanBongsByVenueId(Integer venueId) {
        return sanBongRepository.findByVenueId(venueId).stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<SanBongDTO> getSanBongsBySportId(Integer sportId) {
        return sanBongRepository.findBySportId(sportId).stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<SanBongDTO> getSanBongsByVenueIdAndSportId(Integer venueId, Integer sportId) {
        return sanBongRepository.findByVenueIdAndSportId(venueId, sportId).stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<SanBongDTO> listAllSortPage(Integer pageNum, String sortDirection, int[] totalPageElement) {
        Sort sortS = Sort.by("tenSanBong");
        if (sortDirection.equalsIgnoreCase("asc")) {
            sortS = sortS.ascending();
        } else if (sortDirection.equalsIgnoreCase("desc")) {
            sortS = sortS.descending();
        }

        Pageable pageable = PageRequest.of(pageNum - 1, 5, sortS);
        Page<SanBong> sanBongPage = sanBongRepository.findBySanBongPage(pageable);

        totalPageElement[0] = sanBongPage.getTotalPages();
        totalPageElement[1] = (int) sanBongPage.getTotalElements();

        return sanBongPage.getContent().stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<SanBongDTO> searchKeyWords(Integer pageNum, String keyWords, String sortDirection, int[] totalPageElement, Integer id) {
        Sort sortS = Sort.by("tenSanBong");
        if (sortDirection.equalsIgnoreCase("asc")) {
            sortS = sortS.ascending();
        } else if (sortDirection.equalsIgnoreCase("desc")) {
            sortS = sortS.descending();
        }

        Pageable pageable = PageRequest.of(pageNum - 1, 5, sortS);
        Page<SanBong> sanBongPage = sanBongRepository.search(id, keyWords.trim(), pageable);

        totalPageElement[0] = sanBongPage.getTotalPages();
        totalPageElement[1] = (int) sanBongPage.getTotalElements();

        return sanBongPage.getContent().stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public SanBongDTO getSanBongByName(String tenSanBong) {
        return mapToDTO(sanBongRepository.getSanBongByName(tenSanBong));
    }

    @Override
    public Boolean existsByTenSanBongs(Integer idLoaiSan, String tenSanBong) {
        return sanBongRepository.existsByTenSanBongs(idLoaiSan, tenSanBong);
    }

    @Override
    public List<SanBongDTO> getListSanBongWithIdLoaiSan(Integer idLoaiSan) {
        return sanBongRepository.getListSanBongWithIdLoaiSan(idLoaiSan).stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public boolean checkTrungSanBong(Integer idLoaiSan, String tenSanBong) {
        SanBong sanBong = sanBongRepository.checkTrungSanBongWithLoaiSanAndName(idLoaiSan, tenSanBong);
        return sanBong != null;
    }

    @Override
    public void updateTrangThai(Integer id, String status) {
        sanBongRepository.updateTrangThai(id, status);
    }
}
