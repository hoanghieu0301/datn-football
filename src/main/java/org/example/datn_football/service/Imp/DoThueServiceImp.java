package org.example.datn_football.service.Imp;

import com.cloudinary.Cloudinary;
import com.cloudinary.utils.ObjectUtils;
import org.example.datn_football.dto.DoThueDTO;
import org.example.datn_football.entity.DoThue;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.DoThueRepository;
import org.example.datn_football.service.DoThueService;
import jakarta.persistence.EntityNotFoundException;
import org.modelmapper.ModelMapper;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

@Service
public class DoThueServiceImp implements DoThueService {
    private final Cloudinary cloudinary;
    private DoThueRepository doThueRepository;
    private org.example.datn_football.repository.VenueRepository venueRepository;
    private ModelMapper modelMapper;

    @org.springframework.beans.factory.annotation.Autowired
    public DoThueServiceImp(DoThueRepository doThueRepository,
                           org.example.datn_football.repository.VenueRepository venueRepository,
                           ModelMapper modelMapper,
                           Cloudinary cloudinary) {
        this.doThueRepository = doThueRepository;
        this.venueRepository = venueRepository;
        this.modelMapper = modelMapper;
        this.cloudinary = cloudinary;
    }

    private DoThueDTO convertToDTO(DoThue dothue) {
        DoThueDTO dto = modelMapper.map(dothue, DoThueDTO.class);
        dto.setImageData(dothue.getImageData());
        if (dothue.getVenue() != null) {
            dto.setIdVenue(dothue.getVenue().getId());
            dto.setTenVenue(dothue.getVenue().getName());
        }
        return dto;
    }

    @Override
    public List<DoThueDTO> getAll() {
        List<DoThue> doThues = doThueRepository.getAll();
        return doThues.stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<DoThueDTO> getByVenueId(Integer venueId) {
        return doThueRepository.findByVenueId(venueId).stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public DoThueDTO getOne(Integer id) {
        return convertToDTO(doThueRepository.findById(id).orElseThrow(() ->
                new ResourceNotfound("Không tồn tại đồ thuê ID: " + id)));
    }

    private void validateDoThue(DoThueDTO dto, Integer excludeId) {
        if (dto == null) {
            throw new IllegalArgumentException("Dữ liệu đồ thuê không được để trống!");
        }
        if (dto.getTenDoThue() == null || dto.getTenDoThue().trim().isEmpty()) {
            throw new IllegalArgumentException("Tên đồ thuê không được để trống!");
        }
        String cleanName = dto.getTenDoThue().trim();
        if (cleanName.length() < 2 || cleanName.length() > 100) {
            throw new IllegalArgumentException("Tên đồ thuê phải từ 2 đến 100 ký tự!");
        }
        if (dto.getIdVenue() == null) {
            throw new IllegalArgumentException("Vui lòng chọn cơ sở áp dụng cho đồ thuê!");
        }
        if (dto.getDonGias() <= 0) {
            throw new IllegalArgumentException("Đơn giá đồ thuê phải là số lớn hơn 0!");
        }
        if (dto.getDonGias() > 50000000f) {
            throw new IllegalArgumentException("Đơn giá đồ thuê không được vượt quá 50.000.000 đ!");
        }
        if (dto.getSoLuongs() < 0) {
            throw new IllegalArgumentException("Số lượng kho không được nhỏ hơn 0!");
        }
        if (dto.getSoLuongs() > 100000) {
            throw new IllegalArgumentException("Số lượng kho không được vượt quá 100.000!");
        }

        // Kiểm tra trùng tên đồ thuê trong cùng cơ sở
        List<DoThue> dupList = doThueRepository.findByTenAndVenue(cleanName, dto.getIdVenue());
        if (dupList != null && !dupList.isEmpty()) {
            boolean isDuplicate = (excludeId == null) 
                    ? true 
                    : dupList.stream().anyMatch(d -> !java.util.Objects.equals(d.getId(), excludeId));
            if (isDuplicate) {
                String venueName = venueRepository.findById(dto.getIdVenue()).map(v -> v.getName()).orElse("cơ sở này");
                throw new IllegalArgumentException("Đồ thuê \"" + cleanName + "\" đã tồn tại tại cơ sở " + venueName + "!");
            }
        }
    }

    @Override
    public DoThueDTO save(DoThueDTO doThueDTO) {
        validateDoThue(doThueDTO, null);
        DoThue doThue = modelMapper.map(doThueDTO, DoThue.class);
        doThue.setTenDoThue(doThueDTO.getTenDoThue().trim());
        doThue.setTrangThai(doThueDTO.getSoLuongs() > 0 ? "Còn" : "Hết");
        doThue.setDeletedAt(false);
        if (doThueDTO.getIdVenue() != null) {
            venueRepository.findById(doThueDTO.getIdVenue()).ifPresent(doThue::setVenue);
        }
        DoThue savedEntity = doThueRepository.save(doThue);
        return convertToDTO(savedEntity);
    }

    @Override
    public DoThueDTO update(Integer id, DoThueDTO doThueDTO) {
        validateDoThue(doThueDTO, id);
        // Tìm bản ghi dựa trên ID
        DoThue doThue = doThueRepository.findById(id)
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại đồ thuê ID: " + id));

        doThue.setTenDoThue(doThueDTO.getTenDoThue().trim());
        doThue.setDonGias(doThueDTO.getDonGias());
        doThue.setSoLuongs(doThueDTO.getSoLuongs());
        doThue.setTrangThai(doThueDTO.getSoLuongs() > 0 ? "Còn" : "Hết");

        if (doThueDTO.getIdVenue() != null) {
            venueRepository.findById(doThueDTO.getIdVenue()).ifPresent(doThue::setVenue);
        }

        // Cập nhật URL ảnh nếu có
        if (doThueDTO.getImageData() != null) {
            doThue.setImageData(doThueDTO.getImageData());
        }

        DoThue updatedEntity = doThueRepository.save(doThue);
        return convertToDTO(updatedEntity);
    }



    @Override
    @Transactional
    public void delete(Integer id) {
        DoThue doThue = doThueRepository.findById(id)
                .orElseThrow(() -> new EntityNotFoundException("DoThue not found with id " + id));
        doThue.setDeletedAt(true); // Giả sử có phương thức setDeletedAt trong entity
        doThueRepository.save(doThue); // Cập nhật entity trong cơ sở dữ liệu
    }




    @Override
    @Transactional(readOnly = true)
    public Page<DoThueDTO> phanTrang(Pageable pageable) {
        Page<DoThue> trangDoThue = doThueRepository.getAllJoinFetch(pageable);
        List<DoThueDTO> danhSachDTO = trangDoThue.getContent().stream()
                .map(doThue -> modelMapper.map(doThue, DoThueDTO.class))
                .collect(Collectors.toList());
        return new PageImpl<>(danhSachDTO, pageable, trangDoThue.getTotalElements());
    }

    @Override
    public Page<DoThueDTO> searchDoThue(String keyword, String trangThai, Float donGiaMin, Float donGiaMax, Pageable pageable) {
        Page<DoThue> doThuePage = doThueRepository.searchDoThue(keyword, trangThai, donGiaMin, donGiaMax, pageable);
        List<DoThueDTO> doThueDTOList = doThuePage.getContent().stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
        return new PageImpl<>(doThueDTOList, pageable, doThuePage.getTotalElements());
    }

    @Override
    public Page<DoThueDTO> searchDoThueWithVenue(String keyword, String trangThai, Integer venueId, Float donGiaMin, Float donGiaMax, Pageable pageable) {
        Page<DoThue> doThuePage = doThueRepository.searchDoThueWithVenue(keyword, trangThai, venueId, donGiaMin, donGiaMax, pageable);
        List<DoThueDTO> doThueDTOList = doThuePage.getContent().stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
        return new PageImpl<>(doThueDTOList, pageable, doThuePage.getTotalElements());
    }

    @Override
    public List<DoThueDTO> getAllJoinFetch2() {
        List<DoThue> doThues = doThueRepository.getAllJoinFetch2();
        return doThues.stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public Boolean checkIdDichVuDoThue(Integer id, Integer idHoaDonChiTiet) {
        return doThueRepository.checkIdDichVuDoThue(id, idHoaDonChiTiet).isPresent();
    }

    @Override
    public int getIdDoThue(Integer idDoThue, Integer idHoaDonChiTiet) {
        return doThueRepository.getIdDoThue(idDoThue,idHoaDonChiTiet);
    }

    @Override
    public List<DoThueDTO> searchTenDoThue(String tenDoThue) {
        return doThueRepository.searchTenDoThue(tenDoThue).stream()
                .map(dothue -> modelMapper.map(dothue, DoThueDTO.class))
                .collect(Collectors.toList());
    }

    @Override
    public DoThueDTO updateSoLuong(Integer id, DoThueDTO doThueDTO) {
        DoThue doThue= doThueRepository.findById(id).orElseThrow();

        doThue.setSoLuongs(doThueDTO.getSoLuongs());
        DoThue doThueUpdate=doThueRepository.save(doThue);
        return modelMapper.map(doThueUpdate,DoThueDTO.class);
    }


}
