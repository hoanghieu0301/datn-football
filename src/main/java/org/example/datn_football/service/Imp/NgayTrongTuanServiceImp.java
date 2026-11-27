package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.KhachHangDTO;
import org.example.datn_football.dto.NgayTrongTuanDTO;
import org.example.datn_football.dto.SanBongDTO;
import org.example.datn_football.entity.KhachHang;
import org.example.datn_football.entity.NgayTrongTuan;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.NgayTrongTuanRepository;
import org.example.datn_football.service.NgayTrongTuanService;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class NgayTrongTuanServiceImp implements NgayTrongTuanService {

    private NgayTrongTuanRepository ngayTrongTuanRepository;

    private ModelMapper modelMapper;

    @Autowired
    public NgayTrongTuanServiceImp(NgayTrongTuanRepository ngayTrongTuanRepository, ModelMapper modelMapper) {
        this.ngayTrongTuanRepository = ngayTrongTuanRepository;
        this.modelMapper = modelMapper;
    }

    @Override
    public List<NgayTrongTuanDTO> getAll() {
        return ngayTrongTuanRepository.findAllActive().stream().map((ngayTrongTuan) ->modelMapper
                .map(ngayTrongTuan,NgayTrongTuanDTO.class)).collect(Collectors.toList());
    }

    @Override
    public NgayTrongTuanDTO getOne(Integer id) {
        return modelMapper.map(ngayTrongTuanRepository.findById(id).orElseThrow(()
                -> new ResourceNotfound("Không tồn tại ngày trong tuần ID: "+id)), NgayTrongTuanDTO.class);
    }

    @Override
    public NgayTrongTuanDTO save(NgayTrongTuanDTO ngayTrongTuanDTO) {
        NgayTrongTuan ngayTrongTuan=modelMapper.map(ngayTrongTuanDTO,NgayTrongTuan.class);
        ngayTrongTuan.setTrangThai("Đang sử dụng");
        ngayTrongTuan.setDeletedAt(false);
        NgayTrongTuan ngayTrongTuanSave=ngayTrongTuanRepository.save(ngayTrongTuan);
        return modelMapper.map(ngayTrongTuanSave,NgayTrongTuanDTO.class);
    }

    @Override
    public NgayTrongTuanDTO update(Integer id, NgayTrongTuanDTO ngayTrongTuanDTO) {
        NgayTrongTuan ngayTrongTuan=ngayTrongTuanRepository.findById(id).orElseThrow(()
                ->new ResourceNotfound("Không tồn tại ngày trong tuần: "+id));
        return null;
    }

    @Override
    public void delete(Integer id) {

    }

    @Override
    public NgayTrongTuanDTO findByNgayTrongTuan(String ngayTrongTuan) {
        return modelMapper.map(ngayTrongTuanRepository.findNgayTrongTuanByThuTrongTuan(ngayTrongTuan), NgayTrongTuanDTO.class);
    }
}
