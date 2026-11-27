package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.DichVuSanBongDTO;
import org.example.datn_football.entity.DichVuSanBong;
import org.example.datn_football.entity.DoThue;
import org.example.datn_football.entity.HoaDonChiTiet;
import org.example.datn_football.entity.NuocUong;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.DichVuSanBongRepository;
import org.example.datn_football.repository.DoThueRepository;
import org.example.datn_football.repository.HoaDonChiTietRepository;
import org.example.datn_football.repository.NuocUongRepository;
import org.example.datn_football.service.DichVuSanBongService;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class DichVuSanBongServiceImp implements DichVuSanBongService {

    private DichVuSanBongRepository dichVuSanBongRepository;

    private DoThueRepository doThueRepository;

    private NuocUongRepository nuocUongRepository;

    private HoaDonChiTietRepository hoaDonChiTietRepository;

    private ModelMapper modelMapper;

    @Autowired
    public DichVuSanBongServiceImp(DichVuSanBongRepository dichVuSanBongRepository, DoThueRepository doThueRepository, NuocUongRepository nuocUongRepository
            , HoaDonChiTietRepository hoaDonChiTietRepository, ModelMapper modelMapper) {
        this.dichVuSanBongRepository = dichVuSanBongRepository;
        this.doThueRepository = doThueRepository;
        this.nuocUongRepository = nuocUongRepository;
        this.hoaDonChiTietRepository = hoaDonChiTietRepository;
        this.modelMapper = modelMapper;
    }

    @Override
    public List<DichVuSanBongDTO> getAll() {
        return dichVuSanBongRepository.findAll().stream()
                .map((dichVuSanBong) -> modelMapper.map(dichVuSanBong, DichVuSanBongDTO.class)).collect(Collectors.toList());
    }

    @Override
    public DichVuSanBongDTO getOne(Integer id) {
        return modelMapper.map(dichVuSanBongRepository.findById(id).orElseThrow(() -> new ResourceNotfound("Không tồn tại id DVSB: " + id)), DichVuSanBongDTO.class);
    }

    @Override
    @org.springframework.transaction.annotation.Transactional
    public DichVuSanBongDTO save(DichVuSanBongDTO dichVuSanBongDTO) {
        // Chuyển đổi DTO thành thực thể
        DichVuSanBong dichVuSanBong = modelMapper.map(dichVuSanBongDTO, DichVuSanBong.class);
        int reqQty = dichVuSanBongDTO.getSoLuong() != null ? dichVuSanBongDTO.getSoLuong() : 1;

        // Xử lý DoThue & trừ tồn kho
        if (dichVuSanBongDTO.getIdDoThue() != null) {
            DoThue doThue = doThueRepository.findById(dichVuSanBongDTO.getIdDoThue())
                    .orElseThrow(() -> new ResourceNotfound("Không tồn tại id do thue: " + dichVuSanBongDTO.getIdDoThue()));
            if (doThue.getSoLuongs() < reqQty) {
                throw new IllegalArgumentException("Đồ thuê '" + doThue.getTenDoThue() + "' trong kho không đủ (chỉ còn " + doThue.getSoLuongs() + ")!");
            }
            doThue.setSoLuongs(doThue.getSoLuongs() - reqQty);
            doThue.setTrangThai(doThue.getSoLuongs() > 0 ? "Còn" : "Hết");
            doThueRepository.save(doThue);
            dichVuSanBong.setDoThue(doThue);
        } else {
            dichVuSanBong.setDoThue(null);
        }

        // Xử lý NuocUong & trừ tồn kho
        if (dichVuSanBongDTO.getIdNuocUong() != null) {
            NuocUong nuocUong = nuocUongRepository.findById(dichVuSanBongDTO.getIdNuocUong())
                    .orElseThrow(() -> new ResourceNotfound("Không tồn tại id nuoc uong: " + dichVuSanBongDTO.getIdNuocUong()));
            if (nuocUong.getSoLuongs() < reqQty) {
                throw new IllegalArgumentException("Nước uống '" + nuocUong.getTenNuocUong() + "' trong kho không đủ (chỉ còn " + nuocUong.getSoLuongs() + ")!");
            }
            nuocUong.setSoLuongs(nuocUong.getSoLuongs() - reqQty);
            nuocUong.setTrangThai(nuocUong.getSoLuongs() > 0 ? "Còn" : "Hết");
            nuocUongRepository.save(nuocUong);
            dichVuSanBong.setNuocUong(nuocUong);
        } else {
            dichVuSanBong.setNuocUong(null);
        }

        // Xử lý HoaDonChiTiet
        HoaDonChiTiet hoaDonChiTiet = hoaDonChiTietRepository.findById(dichVuSanBongDTO.getIdHoaDonChiTiet())
                .orElseThrow(() -> new ResourceNotfound("Không tồn tại id hdct: " + dichVuSanBongDTO.getIdHoaDonChiTiet()));
        dichVuSanBong.setHoaDonChiTiet(hoaDonChiTiet);
        dichVuSanBong.setSoLuong(reqQty);
        dichVuSanBong.setTongTien(dichVuSanBongDTO.getTongTien());
        dichVuSanBong.setTrangThai("Đã đặt");
        dichVuSanBong.setDeletedAt(false);
        // Lưu thực thể
        DichVuSanBong dichVuSanBongSave = dichVuSanBongRepository.save(dichVuSanBong);
        return modelMapper.map(dichVuSanBongSave, DichVuSanBongDTO.class);
    }

    @Override
    @org.springframework.transaction.annotation.Transactional
    public DichVuSanBongDTO update(Integer id, DichVuSanBongDTO dichVuSanBongDTO) {
        DichVuSanBong dichVuSanBong = dichVuSanBongRepository.findById(id).orElseThrow(() -> new ResourceNotfound("Không tồn tại id DVSB: " + id));
        HoaDonChiTiet hoaDonChiTiet = hoaDonChiTietRepository.findById(dichVuSanBongDTO.getIdHoaDonChiTiet()).orElseThrow(() -> new ResourceNotfound("Không tồn tại id hdct: " + dichVuSanBongDTO.getIdHoaDonChiTiet()));

        int oldQty = dichVuSanBong.getSoLuong() != null ? dichVuSanBong.getSoLuong() : 0;
        int newQty = dichVuSanBongDTO.getSoLuong() != null ? dichVuSanBongDTO.getSoLuong() : 0;

        // Xử lý DoThue & điều chỉnh tồn kho
        if (dichVuSanBongDTO.getIdDoThue() != null) {
            DoThue doThue = doThueRepository.findById(dichVuSanBongDTO.getIdDoThue())
                    .orElseThrow(() -> new ResourceNotfound("Không tồn tại id do thue: " + dichVuSanBongDTO.getIdDoThue()));
            if (dichVuSanBongDTO.isDeletedAt() && !dichVuSanBong.isDeletedAt()) {
                // Xóa mềm -> hoàn lại toàn bộ số lượng cũ
                doThue.setSoLuongs(doThue.getSoLuongs() + oldQty);
                doThue.setTrangThai("Còn");
                doThueRepository.save(doThue);
            } else if (!dichVuSanBongDTO.isDeletedAt()) {
                int diff = newQty - oldQty;
                if (diff > 0 && doThue.getSoLuongs() < diff) {
                    throw new IllegalArgumentException("Đồ thuê '" + doThue.getTenDoThue() + "' trong kho không đủ thêm " + diff + " sản phẩm!");
                }
                doThue.setSoLuongs(doThue.getSoLuongs() - diff);
                doThue.setTrangThai(doThue.getSoLuongs() > 0 ? "Còn" : "Hết");
                doThueRepository.save(doThue);
            }
            dichVuSanBong.setDoThue(doThue);
        } else {
            dichVuSanBong.setDoThue(null);
        }

        // Xử lý NuocUong & điều chỉnh tồn kho
        if (dichVuSanBongDTO.getIdNuocUong() != null) {
            NuocUong nuocUong = nuocUongRepository.findById(dichVuSanBongDTO.getIdNuocUong())
                    .orElseThrow(() -> new ResourceNotfound("Không tồn tại id nuoc uong: " + dichVuSanBongDTO.getIdNuocUong()));
            if (dichVuSanBongDTO.isDeletedAt() && !dichVuSanBong.isDeletedAt()) {
                // Xóa mềm -> hoàn lại toàn bộ số lượng cũ
                nuocUong.setSoLuongs(nuocUong.getSoLuongs() + oldQty);
                nuocUong.setTrangThai("Còn");
                nuocUongRepository.save(nuocUong);
            } else if (!dichVuSanBongDTO.isDeletedAt()) {
                int diff = newQty - oldQty;
                if (diff > 0 && nuocUong.getSoLuongs() < diff) {
                    throw new IllegalArgumentException("Nước uống '" + nuocUong.getTenNuocUong() + "' trong kho không đủ thêm " + diff + " sản phẩm!");
                }
                nuocUong.setSoLuongs(nuocUong.getSoLuongs() - diff);
                nuocUong.setTrangThai(nuocUong.getSoLuongs() > 0 ? "Còn" : "Hết");
                nuocUongRepository.save(nuocUong);
            }
            dichVuSanBong.setNuocUong(nuocUong);
        } else {
            dichVuSanBong.setNuocUong(null);
        }

        dichVuSanBong.setHoaDonChiTiet(hoaDonChiTiet);
        dichVuSanBong.setSoLuong(dichVuSanBongDTO.getSoLuong());
        dichVuSanBong.setTongTien(dichVuSanBongDTO.getTongTien());
        dichVuSanBong.setTrangThai(dichVuSanBongDTO.getTrangThai());
        dichVuSanBong.setDeletedAt(dichVuSanBongDTO.isDeletedAt());
        DichVuSanBong dichVuSanBongUpdate = dichVuSanBongRepository.save(dichVuSanBong);
        return modelMapper.map(dichVuSanBongUpdate, DichVuSanBongDTO.class);
    }

    @Override
    public List<DichVuSanBongDTO> findByIdHDCT(Integer idHDCT) {
        List<DichVuSanBongDTO> list = dichVuSanBongRepository.findDichVuSanBongsByIdHoaDonChiTiet(idHDCT).stream()
                .map((dichVuSanBong) -> modelMapper.map(dichVuSanBong, DichVuSanBongDTO.class)).collect(Collectors.toList());
        return list;
    }

    @Override
    @org.springframework.transaction.annotation.Transactional
    public void delete(Integer id) {
        DichVuSanBong dvsb = dichVuSanBongRepository.findById(id).orElse(null);
        if (dvsb != null && !dvsb.isDeletedAt()) {
            int qty = dvsb.getSoLuong() != null ? dvsb.getSoLuong() : 0;
            if (dvsb.getDoThue() != null && qty > 0) {
                DoThue dt = dvsb.getDoThue();
                dt.setSoLuongs(dt.getSoLuongs() + qty);
                dt.setTrangThai("Còn");
                doThueRepository.save(dt);
            }
            if (dvsb.getNuocUong() != null && qty > 0) {
                NuocUong nu = dvsb.getNuocUong();
                nu.setSoLuongs(nu.getSoLuongs() + qty);
                nu.setTrangThai("Còn");
                nuocUongRepository.save(nu);
            }
            dvsb.setDeletedAt(true);
            dvsb.setSoLuong(0);
            dvsb.setTongTien(0.0);
            dichVuSanBongRepository.save(dvsb);
        }
    }

    @Override
    public List<DichVuSanBongDTO> searchDichVuSanBong(Integer idHoaDonChiTiet) {
        return dichVuSanBongRepository.searchDichVuSanBong(idHoaDonChiTiet).stream()
                .map((dichVuSanBong) -> modelMapper.map(dichVuSanBong, DichVuSanBongDTO.class)).collect(Collectors.toList());
    }

    @Override
    public List<DichVuSanBongDTO> getAllJoinFetch() {
        return dichVuSanBongRepository.getAllJoinFetch().stream()
                .map((dichVuSanBong) -> modelMapper.map(dichVuSanBong, DichVuSanBongDTO.class)).collect(Collectors.toList());
    }

    @Override
    public DichVuSanBongDTO findDVSBbyIdHDCTandIdDoThue(Integer idHDCT, Integer idDoThue) {
        return modelMapper.map(dichVuSanBongRepository.
                findDVSBbyIdHDCTandIdDoThue(idHDCT,idDoThue), DichVuSanBongDTO.class);

    }

    @Override
    public DichVuSanBongDTO findDVSBbyIdHDCTandIdNuocUong(Integer idHDCT, Integer idNuocUong) {
        return modelMapper.map(dichVuSanBongRepository.
                findDVSBbyIdHDCTandIdNuocUong(idHDCT,idNuocUong), DichVuSanBongDTO.class);
    }
}
