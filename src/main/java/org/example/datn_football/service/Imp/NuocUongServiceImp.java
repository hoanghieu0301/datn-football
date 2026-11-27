package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.DoThueDTO;
import org.example.datn_football.dto.NuocUongDTO;
import org.example.datn_football.entity.DoThue;
import org.example.datn_football.entity.NuocUong;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.NuocUongRepository;
import org.example.datn_football.service.NuocUongService;
import jakarta.persistence.EntityNotFoundException;
import org.modelmapper.ModelMapper;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class NuocUongServiceImp implements NuocUongService {

    private NuocUongRepository nuocUongRepository;
    private org.example.datn_football.repository.VenueRepository venueRepository;
    private ModelMapper modelMapper;

    @org.springframework.beans.factory.annotation.Autowired
    public NuocUongServiceImp(NuocUongRepository nuocUongRepository,
                             org.example.datn_football.repository.VenueRepository venueRepository,
                             ModelMapper modelMapper) {
        this.nuocUongRepository = nuocUongRepository;
        this.venueRepository = venueRepository;
        this.modelMapper = modelMapper;
    }

    private NuocUongDTO convertToDTO(NuocUong nuocUong) {
        NuocUongDTO dto = modelMapper.map(nuocUong, NuocUongDTO.class);
        if (nuocUong.getVenue() != null) {
            dto.setIdVenue(nuocUong.getVenue().getId());
            dto.setTenVenue(nuocUong.getVenue().getName());
        }
        return dto;
    }

    @Override
    public List<NuocUongDTO> getAll() {
        List<NuocUong> nuocUongList = nuocUongRepository.getAll();
        return nuocUongList.stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<NuocUongDTO> getByVenueId(Integer venueId) {
        return nuocUongRepository.findByVenueId(venueId).stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public NuocUongDTO getOne(Integer id) {
        return convertToDTO(nuocUongRepository.findById(id).orElseThrow(() ->
                new ResourceNotfound("Không tồn tại nước uống ID: " + id)));
    }

    private void validateNuocUong(NuocUongDTO dto, Integer excludeId) {
        if (dto == null) {
            throw new IllegalArgumentException("Dữ liệu nước uống không được để trống!");
        }
        if (dto.getTenNuocUong() == null || dto.getTenNuocUong().trim().isEmpty()) {
            throw new IllegalArgumentException("Tên nước uống không được để trống!");
        }
        String cleanName = dto.getTenNuocUong().trim();
        if (cleanName.length() < 2 || cleanName.length() > 100) {
            throw new IllegalArgumentException("Tên nước uống phải từ 2 đến 100 ký tự!");
        }
        if (dto.getIdVenue() == null) {
            throw new IllegalArgumentException("Vui lòng chọn cơ sở áp dụng cho nước uống!");
        }
        if (dto.getDonGias() <= 0) {
            throw new IllegalArgumentException("Đơn giá nước uống phải là số lớn hơn 0!");
        }
        if (dto.getDonGias() > 50000000f) {
            throw new IllegalArgumentException("Đơn giá nước uống không được vượt quá 50.000.000 đ!");
        }
        if (dto.getSoLuongs() < 0) {
            throw new IllegalArgumentException("Số lượng kho không được nhỏ hơn 0!");
        }
        if (dto.getSoLuongs() > 100000) {
            throw new IllegalArgumentException("Số lượng kho không được vượt quá 100.000!");
        }

        // Kiểm tra trùng tên nước uống trong cùng cơ sở
        List<NuocUong> dupList = nuocUongRepository.findByTenAndVenue(cleanName, dto.getIdVenue());
        if (dupList != null && !dupList.isEmpty()) {
            boolean isDuplicate = (excludeId == null) 
                    ? true 
                    : dupList.stream().anyMatch(d -> !java.util.Objects.equals(d.getId(), excludeId));
            if (isDuplicate) {
                String venueName = venueRepository.findById(dto.getIdVenue()).map(v -> v.getName()).orElse("cơ sở này");
                throw new IllegalArgumentException("Nước uống \"" + cleanName + "\" đã tồn tại tại cơ sở " + venueName + "!");
            }
        }
    }

    @Override
    public NuocUongDTO save(NuocUongDTO nuocUongDTO) {
        validateNuocUong(nuocUongDTO, null);
        NuocUong nuocUong = modelMapper.map(nuocUongDTO, NuocUong.class);
        nuocUong.setTenNuocUong(nuocUongDTO.getTenNuocUong().trim());
        nuocUong.setTrangThai(nuocUongDTO.getSoLuongs() > 0 ? "Còn" : "Hết");
        nuocUong.setDeletedAt(false);
        if (nuocUongDTO.getIdVenue() != null) {
            venueRepository.findById(nuocUongDTO.getIdVenue()).ifPresent(nuocUong::setVenue);
        }
        NuocUong savedEntity = nuocUongRepository.save(nuocUong);
        return convertToDTO(savedEntity);
    }

    @Override
    public NuocUongDTO update(Integer id, NuocUongDTO nuocUongDTO) {
        validateNuocUong(nuocUongDTO, id);
        // Tìm bản ghi dựa trên ID
        NuocUong nuocUong = nuocUongRepository.findById(id)
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại nước uống ID: " + id));

        nuocUong.setTenNuocUong(nuocUongDTO.getTenNuocUong().trim());
        nuocUong.setDonGias(nuocUongDTO.getDonGias());
        nuocUong.setSoLuongs(nuocUongDTO.getSoLuongs());
        nuocUong.setTrangThai(nuocUongDTO.getSoLuongs() > 0 ? "Còn" : "Hết");

        if (nuocUongDTO.getIdVenue() != null) {
            venueRepository.findById(nuocUongDTO.getIdVenue()).ifPresent(nuocUong::setVenue);
        }

        // Cập nhật URL ảnh nếu có
        if (nuocUongDTO.getImageData() != null) {
            nuocUong.setImageData(nuocUongDTO.getImageData());
        }

        NuocUong updatedEntity = nuocUongRepository.save(nuocUong);
        return convertToDTO(updatedEntity);
    }


    @Override
    @Transactional
    public void delete(Integer id) {
        NuocUong nuocUong = nuocUongRepository.findById(id)
                .orElseThrow(() -> new EntityNotFoundException("DoThue not found with id " + id));
        nuocUong.setDeletedAt(true); // Giả sử có phương thức setDeletedAt trong entity
        nuocUongRepository.save(nuocUong); // Cập nhật entity trong cơ sở dữ liệu
    }

    @Override
    @Transactional(readOnly = true)
    public Page<NuocUongDTO> phanTrang(Pageable pageable) {
        Page<NuocUong> trangNuocUong = nuocUongRepository.getAllJoinFetch(pageable);
        List<NuocUongDTO> danhSachDTO = trangNuocUong.getContent().stream()
                .map(nuocUong -> modelMapper.map(nuocUong, NuocUongDTO.class))
                .collect(Collectors.toList());
        return new PageImpl<>(danhSachDTO, pageable, trangNuocUong.getTotalElements());
    }

    @Override
    public Page<NuocUongDTO> searchNuocUong(String keyword, String trangThai, Float donGiaMin, Float donGiaMax, Pageable pageable) {
        Page<NuocUong> nuocUongPage = nuocUongRepository.searchNuocUong(keyword, trangThai, donGiaMin, donGiaMax, pageable);
        List<NuocUongDTO> nuocUongDTOList = nuocUongPage.getContent().stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
        return new PageImpl<>(nuocUongDTOList, pageable, nuocUongPage.getTotalElements());
    }

    @Override
    public Page<NuocUongDTO> searchNuocUongWithVenue(String keyword, String trangThai, Integer venueId, Float donGiaMin, Float donGiaMax, Pageable pageable) {
        Page<NuocUong> nuocUongPage = nuocUongRepository.searchNuocUongWithVenue(keyword, trangThai, venueId, donGiaMin, donGiaMax, pageable);
        List<NuocUongDTO> nuocUongDTOList = nuocUongPage.getContent().stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
        return new PageImpl<>(nuocUongDTOList, pageable, nuocUongPage.getTotalElements());
    }

    @Override
    public List<NuocUongDTO> getAllJoinFetch2() {
        List<NuocUong> nuocUongList = nuocUongRepository.getAllJoinFetch2();
        return nuocUongList.stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public Boolean checkIdDichVuNuocUong(Integer id, Integer idHoaDonChiTiet) {
        return nuocUongRepository.checkIdDichVuNuocUong(id, idHoaDonChiTiet).isPresent();
    }

    @Override
    public int getIdNuocUong(Integer idNuocUong, Integer idHoaDonChiTiet) {
        return nuocUongRepository.getIdNuocUong(idNuocUong,idHoaDonChiTiet);
    }

    @Override
    public List<NuocUongDTO> searchTenNuocUong(String tenNuocUong) {
        return nuocUongRepository.searchTenNuocUong(tenNuocUong).stream()
                .map(dothue -> modelMapper.map(dothue, NuocUongDTO.class))
                .collect(Collectors.toList());
    }

    @Override
    public NuocUongDTO updateSoLuong(Integer id, NuocUongDTO nuocUongDTO) {
        NuocUong nuocUong= nuocUongRepository.findById(id).orElseThrow();

        nuocUong.setSoLuongs(nuocUongDTO.getSoLuongs());
        NuocUong nuocUongUpdate=nuocUongRepository.save(nuocUong);
        return modelMapper.map(nuocUongUpdate, NuocUongDTO.class);
    }
}
