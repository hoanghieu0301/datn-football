package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.LoaiSanDTO;
import org.example.datn_football.entity.LoaiSan;
import org.example.datn_football.entity.Sport;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.LoaiSanRepository;
import org.example.datn_football.repository.SportRepository;
import org.example.datn_football.service.LoaiSanService;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class LoaiSanServiceImp implements LoaiSanService {

    private final LoaiSanRepository loaiSanRepository;
    private final SportRepository sportRepository;
    private final org.example.datn_football.repository.SanBongRepository sanBongRepository;
    private final ModelMapper modelMapper;

    @Autowired
    public LoaiSanServiceImp(LoaiSanRepository loaiSanRepository, 
                             SportRepository sportRepository, 
                             org.example.datn_football.repository.SanBongRepository sanBongRepository,
                             ModelMapper modelMapper) {
        this.loaiSanRepository = loaiSanRepository;
        this.sportRepository = sportRepository;
        this.sanBongRepository = sanBongRepository;
        this.modelMapper = modelMapper;
    }

    private LoaiSanDTO mapToDTO(LoaiSan loaiSan) {
        if (loaiSan == null) return null;
        LoaiSanDTO dto = modelMapper.map(loaiSan, LoaiSanDTO.class);
        if (loaiSan.getSport() != null) {
            dto.setIdSport(loaiSan.getSport().getId());
            dto.setTenSport(loaiSan.getSport().getName());
        }
        return dto;
    }

    @Override
    public List<LoaiSanDTO> getAll() {
        return loaiSanRepository.findAll().stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public LoaiSanDTO getOne(Integer id) {
        LoaiSan loaiSan = loaiSanRepository.findById(id)
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại id: " + id));
        return mapToDTO(loaiSan);
    }

    @Override
    public LoaiSanDTO save(LoaiSanDTO loaiSanDTO) {
        LoaiSan loaiSan = modelMapper.map(loaiSanDTO, LoaiSan.class);
        loaiSan.setTrangThai("Hoạt động");
        loaiSan.setDeletedAt(false);
        if (loaiSanDTO.getIdSport() != null) {
            Sport sport = sportRepository.findById(loaiSanDTO.getIdSport()).orElse(null);
            loaiSan.setSport(sport);
        }
        LoaiSan loaiSanSave = loaiSanRepository.save(loaiSan);
        return mapToDTO(loaiSanSave);
    }

    @Override
    public LoaiSanDTO update(Integer id, LoaiSanDTO loaiSanDTO) {
        LoaiSan loaiSan = loaiSanRepository.findById(id)
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại id: " + id));
        loaiSan.setTenLoaiSan(loaiSanDTO.getTenLoaiSan());
        loaiSan.setTrangThai(loaiSanDTO.getTrangThai());
        if (loaiSanDTO.getIdSport() != null) {
            Sport sport = sportRepository.findById(loaiSanDTO.getIdSport()).orElse(null);
            loaiSan.setSport(sport);
        }
        LoaiSan loaiSanUpdate = loaiSanRepository.save(loaiSan);
        return mapToDTO(loaiSanUpdate);
    }

    @Override
    public void delete(Integer id) {
        deletedAt(id);
    }

    @Override
    public List<LoaiSanDTO> getAllJoinFetch() {
        return loaiSanRepository.getAllJoinFetch().stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public List<LoaiSanDTO> getBySportId(Integer sportId) {
        return loaiSanRepository.findBySportId(sportId).stream()
                .map(this::mapToDTO)
                .collect(Collectors.toList());
    }

    @Override
    public void deletedAt(Integer id) {
        LoaiSan loaiSan = loaiSanRepository.findById(id)
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại id: " + id));

        List<org.example.datn_football.entity.SanBong> courts = sanBongRepository.getListSanBongWithIdLoaiSan(id);
        if (courts != null && !courts.isEmpty()) {
            throw new IllegalStateException("Không thể xóa loại sân \"" + loaiSan.getTenLoaiSan() + 
                    "\" vì hiện đang có " + courts.size() + " sân bóng thuộc loại này! Vui lòng xóa hoặc chuyển loại sân của các sân bóng trước.");
        }

        loaiSanRepository.deletedAt(id);
    }

    @Override
    public Boolean existsByTenLoaiSan(String tenLoaiSan) {
        return loaiSanRepository.existsByTenLoaiSan(tenLoaiSan);
    }
}
