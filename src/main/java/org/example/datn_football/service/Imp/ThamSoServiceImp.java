package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.ThamSoDTO;
import org.example.datn_football.entity.SanBong;
import org.example.datn_football.entity.ThamSo;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.ThamSoRepository;
import org.example.datn_football.service.ThamSoService;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class ThamSoServiceImp implements ThamSoService {

    private ModelMapper modelMapper;

    private ThamSoRepository thamSoRepository;

    @Autowired(required = false)
    @org.springframework.context.annotation.Lazy
    private org.example.datn_football.service.CaService caService;

    @Autowired
    public ThamSoServiceImp(ModelMapper modelMapper, ThamSoRepository thamSoRepository) {
        this.modelMapper = modelMapper;
        this.thamSoRepository = thamSoRepository;
    }

    @Override
    public List<ThamSoDTO> getAll() {
        return thamSoRepository.findAll().stream().map((thamSo) ->modelMapper.map(thamSo,ThamSoDTO.class)).collect(Collectors.toList());
    }

    @Override
    public List<ThamSoDTO> getAll2() {
        return thamSoRepository.getAll2().stream().map((thamSo) ->modelMapper.map(thamSo,ThamSoDTO.class)).collect(Collectors.toList());
    }

    @Override
    public ThamSoDTO getOne(Integer id) {
        return modelMapper.map(thamSoRepository.findById(id).orElseThrow(()-> new ResourceNotfound("Không tồn tại ID tham số: "+id)),ThamSoDTO.class);
    }

    @Override
    public ThamSoDTO save(ThamSoDTO thamSoDTO) {
        ThamSo thamSo=modelMapper.map(thamSoDTO,ThamSo.class);
        thamSo.setTrangThai(true);
        thamSo.setDeletedAt(false);
        thamSo.setActive(true);
        ThamSo thamSoSave=thamSoRepository.save(thamSo);
        return modelMapper.map(thamSoSave,ThamSoDTO.class);
    }

    @Override
    public ThamSoDTO update(ThamSoDTO thamSoDTO, Integer id) {
        ThamSo thamSo=thamSoRepository.findById(id).orElseThrow(() -> new ResourceNotfound("Không tồn tại id update tham số: "+id));

        if (thamSoDTO.getMa() != null && !thamSoDTO.getMa().trim().isEmpty()) {
            thamSo.setMa(thamSoDTO.getMa().trim());
        }
        if (thamSoDTO.getTen() != null && !thamSoDTO.getTen().trim().isEmpty()) {
            thamSo.setTen(thamSoDTO.getTen().trim());
        }
        if (thamSoDTO.getGiaTri() != null) {
            thamSo.setGiaTri(thamSoDTO.getGiaTri().trim());
        }
        if (thamSoDTO.getTypeGiaTri() != null && !thamSoDTO.getTypeGiaTri().trim().isEmpty()) {
            thamSo.setTypeGiaTri(thamSoDTO.getTypeGiaTri().trim());
        } else if (thamSo.getTypeGiaTri() == null || thamSo.getTypeGiaTri().trim().isEmpty()) {
            thamSo.setTypeGiaTri("phút");
        }
        if (thamSoDTO.getMoTa() != null) {
            thamSo.setMoTa(thamSoDTO.getMoTa());
        }
        thamSo.setTrangThai(thamSoDTO.isTrangThai());

        ThamSo thamSoUpdate=thamSoRepository.save(thamSo);

        if (caService != null && thamSo.getMa() != null) {
            String ma = thamSo.getMa().trim();
            if ("TS_Gio_Mo_Cua".equalsIgnoreCase(ma) || "TS_Gio_Dong_Cua".equalsIgnoreCase(ma) || "TS_Thoi_Luong_Ca".equalsIgnoreCase(ma)) {
                try {
                    caService.autoGenerateFromParameters();
                } catch (Exception ignored) {}
            }
        }

        return modelMapper.map(thamSoUpdate,ThamSoDTO.class);
    }

    @Override
    public void delete(Integer id) {
        ThamSo thamSo=thamSoRepository.findById(id).orElseThrow(() -> new ResourceNotfound("Không tồn tại id update tham số: "+id));
        thamSoRepository.deletedAt(id);
    }

    @Override
    public ThamSoDTO findByMaThamSo(String maThamSo) {
        if (maThamSo == null || maThamSo.trim().isEmpty()) {
            return null;
        }
        ThamSo thamSo = thamSoRepository.findByTenThamSo(maThamSo);
        if (thamSo == null) {
            thamSo = thamSoRepository.findByMaThamSo(maThamSo);
        }

        // Hỗ trợ alias linh hoạt cho các mã tham số đồng nghĩa
        if (thamSo == null) {
            if ("TS_Gio_Huy".equalsIgnoreCase(maThamSo) || "TS_Thoi_Gian_Huy_Dat_San".equalsIgnoreCase(maThamSo)) {
                thamSo = thamSoRepository.findByMaThamSo("TS_Thoi_Gian_Huy_Dat_San");
                if (thamSo == null) thamSo = thamSoRepository.findByTenThamSo("TS_Thoi_Gian_Huy_Dat_San");
                if (thamSo == null) thamSo = thamSoRepository.findByMaThamSo("TS_Gio_Huy");
            } else if ("TS_Gio_Mo_Cua".equalsIgnoreCase(maThamSo)) {
                thamSo = thamSoRepository.findByMaThamSo("TS_Gio_Mo_Cua");
                if (thamSo == null) thamSo = thamSoRepository.findByTenThamSo("TS_Gio_Mo_Cua");
            } else if ("TS_Gio_Dong_Cua".equalsIgnoreCase(maThamSo)) {
                thamSo = thamSoRepository.findByMaThamSo("TS_Gio_Dong_Cua");
                if (thamSo == null) thamSo = thamSoRepository.findByTenThamSo("TS_Gio_Dong_Cua");
            }
        }

        if (thamSo == null) {
            return null;
        }
        return modelMapper.map(thamSo, ThamSoDTO.class);
    }

    @Override
    public Page<ThamSoDTO> searchThamSo(String keyword, Pageable pageable) {
        Page<ThamSo> thamSoPage = thamSoRepository.searchThamSo(keyword, pageable);
        return thamSoPage.map(thamSo -> modelMapper.map(thamSo, ThamSoDTO.class));
    }

    @Override
    public Page<ThamSoDTO> searchThamSoss(String ma, String ten, String typeGiaTri, Boolean trangThai, Pageable pageable) {
        Page<ThamSo> thamSoPage = thamSoRepository.searchThamSoss(ma, ten, typeGiaTri, trangThai,pageable);

        List<ThamSoDTO> thamSoDTOS = thamSoPage.getContent().stream()
                .map((thamSo) ->modelMapper.map(thamSo,ThamSoDTO.class))
                .collect(Collectors.toList());

        return new PageImpl<>(thamSoDTOS, pageable, thamSoPage.getTotalElements());
    }



    @Override
    public List<ThamSoDTO> listAllSortPage(Integer pageNum, String sortDirection, int[] totalPageElement) {
        Sort sortS = Sort.by("ten");
        if (sortDirection.equalsIgnoreCase("asc")) {
            sortS = sortS.ascending();
        } else if (sortDirection.equalsIgnoreCase("desc")) {
            sortS = sortS.descending();
        }

        Pageable pageable = PageRequest.of(pageNum - 1, 5, sortS);
        Page<ThamSo> thamSoPage = thamSoRepository.findByPageThamSo(pageable);

        totalPageElement[0] = thamSoPage.getTotalPages();
        totalPageElement[1] = (int) thamSoPage.getTotalElements();

        return thamSoPage.getContent().stream()
                .map(thamSo -> modelMapper.map(thamSo, ThamSoDTO.class))
                .collect(Collectors.toList());
    }

    @Override
    public ThamSoDTO saveFake(ThamSoDTO thamSoDTO) {
        String giaTriFake = thamSoRepository.findByMaThamSo("TS003").getGiaTri();
        ThamSo thamSo=modelMapper.map(thamSoDTO,ThamSo.class);
        thamSo.setTrangThai(true);
        thamSo.setDeletedAt(false);
        thamSo.setTypeGiaTri(giaTriFake);
        ThamSo thamSoSave=thamSoRepository.save(thamSo);
        return modelMapper.map(thamSoSave,ThamSoDTO.class);
    }

    @Override
    public void updateTrangThai(Integer id, boolean status) {
         thamSoRepository.updateTrangThai(id, status);
    }


}
