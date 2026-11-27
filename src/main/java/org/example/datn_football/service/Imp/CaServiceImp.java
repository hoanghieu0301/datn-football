package org.example.datn_football.service.Imp;

import org.example.datn_football.dto.CaDTO;
import org.example.datn_football.entity.Ca;
import org.example.datn_football.entity.NgayTrongTuan;
import org.example.datn_football.entity.SanBong;
import org.example.datn_football.entity.SanCa;
import org.example.datn_football.entity.ThamSo;
import org.example.datn_football.exception.ResourceNotfound;
import org.example.datn_football.repository.CaRepository;
import org.example.datn_football.repository.NgayTrongTuanRepository;
import org.example.datn_football.repository.SanBongRepository;
import org.example.datn_football.repository.SanCaRepository;
import org.example.datn_football.repository.ThamSoRepository;
import org.example.datn_football.service.CaService;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

@Service
public class CaServiceImp implements CaService {

    private CaRepository caRepository;
    private ModelMapper modelMapper;

    @Autowired(required = false)
    private SanBongRepository sanBongRepository;

    @Autowired(required = false)
    private NgayTrongTuanRepository ngayTrongTuanRepository;

    @Autowired(required = false)
    private SanCaRepository sanCaRepository;

    @Autowired(required = false)
    private ThamSoRepository thamSoRepository;

    @Autowired
    public CaServiceImp(CaRepository caRepository, ModelMapper modelMapper) {
        this.caRepository = caRepository;
        this.modelMapper = modelMapper;
    }

    @Override
    public List<CaDTO> getAll() {
        return caRepository.findAll().stream()
                .map((ca) -> modelMapper.map(ca, CaDTO.class)).collect(Collectors.toList());
    }

    @Override
    public CaDTO getOne(Integer id) {
        return modelMapper.map(caRepository.findById(id).orElseThrow(()
                -> new ResourceNotfound("Không tồn tại ca id: " + id)), CaDTO.class);
    }

    private void validateCaTime(CaDTO caDTO, Integer currentId) {
        if (caDTO == null) {
            throw new IllegalArgumentException("Dữ liệu ca không được để trống!");
        }
        if (caDTO.getTenCa() == null || caDTO.getTenCa().trim().isEmpty()) {
            throw new IllegalArgumentException("Tên ca không được để trống!");
        }
        if (caDTO.getThoiGianBatDau() == null || caDTO.getThoiGianKetThuc() == null) {
            throw new IllegalArgumentException("Giờ bắt đầu và giờ kết thúc không được để trống!");
        }

        int startMins = caDTO.getThoiGianBatDau().getHour() * 60 + caDTO.getThoiGianBatDau().getMinute();
        int endMins = caDTO.getThoiGianKetThuc().getHour() * 60 + caDTO.getThoiGianKetThuc().getMinute();

        if (endMins <= startMins) {
            throw new IllegalArgumentException(String.format("Giờ kết thúc (%02d:%02d) phải sau giờ bắt đầu (%02d:%02d)!",
                    caDTO.getThoiGianKetThuc().getHour(), caDTO.getThoiGianKetThuc().getMinute(),
                    caDTO.getThoiGianBatDau().getHour(), caDTO.getThoiGianBatDau().getMinute()));
        }

        int duration = endMins - startMins;
        if (duration < 30) {
            throw new IllegalArgumentException(String.format("Thời lượng ca thi đấu tối thiểu là 30 phút (hiện tại: %d phút)!", duration));
        }

        // Kiểm tra trùng giờ với các ca đang hoạt động khác trong hệ thống
        List<Ca> allCas = caRepository.findAll();
        for (Ca c : allCas) {
            if (Boolean.TRUE.equals(c.isDeletedAt())) continue;
            if (currentId != null && c.getId().equals(currentId)) continue;
            if (c.getThoiGianBatDau() == null || c.getThoiGianKetThuc() == null) continue;

            int otherStart = c.getThoiGianBatDau().getHour() * 60 + c.getThoiGianBatDau().getMinute();
            int otherEnd = c.getThoiGianKetThuc().getHour() * 60 + c.getThoiGianKetThuc().getMinute();

            // Kiểm tra giao nhau: startA < endB && startB < endA
            if (startMins < otherEnd && otherStart < endMins) {
                String cName = (c.getTenCa() != null && !c.getTenCa().trim().isEmpty()) ? c.getTenCa() : "Ca #" + c.getId();
                String otherTimeStr = String.format("%02d:%02d - %02d:%02d",
                        c.getThoiGianBatDau().getHour(), c.getThoiGianBatDau().getMinute(),
                        c.getThoiGianKetThuc().getHour(), c.getThoiGianKetThuc().getMinute());
                String myTimeStr = String.format("%02d:%02d - %02d:%02d",
                        caDTO.getThoiGianBatDau().getHour(), caDTO.getThoiGianBatDau().getMinute(),
                        caDTO.getThoiGianKetThuc().getHour(), caDTO.getThoiGianKetThuc().getMinute());
                throw new IllegalArgumentException(String.format("Khung giờ (%s) bị trùng lặp với %s (%s). Vui lòng chọn khung giờ khác!",
                        myTimeStr, cName, otherTimeStr));
            }
        }
    }

    @Override
    public CaDTO save(CaDTO caDTO) {
        validateCaTime(caDTO, null);

        Ca ca = modelMapper.map(caDTO, Ca.class);
        if (ca.getTrangThai() == null || ca.getTrangThai().trim().isEmpty()) {
            ca.setTrangThai("Hoạt động");
        }
        ca.setDeletedAt(false);
        Ca caSave = caRepository.save(ca);

        // Tự động tạo SanCa cho các sân bóng và các ngày trong tuần
        if (sanBongRepository != null && ngayTrongTuanRepository != null && sanCaRepository != null) {
            try {
                List<SanBong> allCourts = sanBongRepository.getAllJoinFetch();
                List<NgayTrongTuan> allDays = ngayTrongTuanRepository.findAll();
                List<SanCa> sanCasToSave = new ArrayList<>();
                for (SanBong court : allCourts) {
                    for (NgayTrongTuan day : allDays) {
                        double price = 200000.0;
                        if (caSave.getThoiGianBatDau() != null && caSave.getThoiGianBatDau().getHour() >= 17) {
                            price = 300000.0;
                        }
                        if (day.getThuTrongTuan() != null && (day.getThuTrongTuan().equals("Thứ 7") || day.getThuTrongTuan().equals("Chủ Nhật"))) {
                            price += 50000.0;
                        }

                        SanCa sc = SanCa.builder()
                                .sanBong(court)
                                .ca(caSave)
                                .ngayTrongTuan(day)
                                .gia(price)
                                .trangThai("Còn trống")
                                .deletedAt(false)
                                .build();
                        sanCasToSave.add(sc);
                    }
                }
                if (!sanCasToSave.isEmpty()) {
                    sanCaRepository.saveAll(sanCasToSave);
                }
            } catch (Exception ignored) {}
        }

        return modelMapper.map(caSave, CaDTO.class);
    }

    @Override
    public CaDTO update(Integer id, CaDTO caDTO) {
        Ca ca = caRepository.findById(id).orElseThrow(()
                -> new ResourceNotfound("Không tồn tại ca id: " + id));

        validateCaTime(caDTO, id);

        if (caDTO.getTenCa() != null) ca.setTenCa(caDTO.getTenCa());
        if (caDTO.getTrangThai() != null) ca.setTrangThai(caDTO.getTrangThai());
        if (caDTO.getThoiGianBatDau() != null) ca.setThoiGianBatDau(caDTO.getThoiGianBatDau());
        if (caDTO.getThoiGianKetThuc() != null) ca.setThoiGianKetThuc(caDTO.getThoiGianKetThuc());
        Ca caUpdate = caRepository.save(ca);
        return modelMapper.map(caUpdate, CaDTO.class);
    }

    @Override
    public void delete(Integer id) {
        deletedAt(id);
    }

    @Override
    public void deletedAt(Integer id) {
        caRepository.findById(id).orElseThrow(() -> new ResourceNotfound("Không tồn tại ca id: " + id));
        caRepository.deletedAt(id);
        if (sanCaRepository != null) {
            try {
                sanCaRepository.deleteByCaId(id);
            } catch (Exception ignored) {}
        }
    }

    @Override
    public void updateTrangThai(Integer id, String status) {
        caRepository.updateTrangThai(id, status);
        if (sanCaRepository != null) {
            try {
                String scStatus = (status != null && (status.toLowerCase().contains("hoạt động") || status.equalsIgnoreCase("active")) && !status.toLowerCase().contains("ngừng"))
                        ? "Còn trống" : "Ngừng hoạt động";
                sanCaRepository.updateStatusByCaId(id, scStatus);
            } catch (Exception ignored) {}
        }
    }

    @Override
    public List<CaDTO> getAllJoinFetch() {
        return caRepository.getAllJoinFetch().stream()
                .map((ca) -> modelMapper.map(ca, CaDTO.class)).collect(Collectors.toList());
    }

    @Override
    public List<CaDTO> listAllSortPage(Integer pageNum, String sortDirection, int[] totalPageElement) {
        Sort sortS = Sort.by("thoiGianBatDau");
        if (sortDirection.equalsIgnoreCase("asc")) {
            sortS = sortS.ascending();
        } else if (sortDirection.equalsIgnoreCase("desc")) {
            sortS = sortS.descending();
        }

        Pageable pageable = PageRequest.of(pageNum - 1, 10, sortS);
        Page<Ca> caPage = caRepository.findByCaPage(pageable);

        totalPageElement[0] = caPage.getTotalPages();
        totalPageElement[1] = (int) caPage.getTotalElements();

        return caPage.getContent().stream()
                .map(ca -> modelMapper.map(ca, CaDTO.class))
                .collect(Collectors.toList());
    }

    @Override
    public List<CaDTO> searchKeyWords(Integer pageNum, String keyWords, String sortDirection, int[] totalPageElement, Integer id) {
        Sort sortS = Sort.by("thoiGianBatDau");
        if (sortDirection.equalsIgnoreCase("asc")) {
            sortS = sortS.ascending();
        } else if (sortDirection.equalsIgnoreCase("desc")) {
            sortS = sortS.descending();
        }

        Pageable pageable = PageRequest.of(pageNum - 1, 10, sortS);
        Page<Ca> caPage = caRepository.search(id, keyWords.trim(), pageable);

        totalPageElement[0] = caPage.getTotalPages();
        totalPageElement[1] = (int) caPage.getTotalElements();

        return caPage.getContent().stream()
                .map(ca -> modelMapper.map(ca, CaDTO.class))
                .collect(Collectors.toList());
    }

    private int parseMinutes(String val, int defaultMin) {
        if (val == null || val.trim().isEmpty()) return defaultMin;
        String s = val.trim();
        try {
            if (s.contains(":")) {
                String[] parts = s.split(":");
                int h = Integer.parseInt(parts[0].trim());
                int m = parts.length > 1 ? Integer.parseInt(parts[1].trim()) : 0;
                return h * 60 + m;
            }
            double d = Double.parseDouble(s);
            if (d <= 24.0) {
                return (int) Math.round(d * 60);
            }
            return (int) Math.round(d);
        } catch (Exception e) {
            return defaultMin;
        }
    }

    private int parseDurationMinutes(String val, String type, int defaultDuration) {
        if (val == null || val.trim().isEmpty()) return defaultDuration;
        String s = val.trim();
        try {
            if (s.contains(":")) {
                String[] parts = s.split(":");
                int h = Integer.parseInt(parts[0].trim());
                int m = parts.length > 1 ? Integer.parseInt(parts[1].trim()) : 0;
                return Math.max(30, h * 60 + m);
            }
            double d = Double.parseDouble(s);
            if (type != null && (type.toLowerCase().contains("giờ") || type.equalsIgnoreCase("h") || type.equalsIgnoreCase("hour"))) {
                return (int) Math.round(d * 60);
            }
            if (d <= 10.0 && (type == null || !type.toLowerCase().contains("phút"))) {
                return (int) Math.round(d * 60);
            }
            int mins = (int) Math.round(d);
            return Math.max(30, Math.min(360, mins));
        } catch (Exception e) {
            return defaultDuration;
        }
    }

    private static class CalculatedSlot {
        int startMin;
        int endMin;
        String name;

        CalculatedSlot(int startMin, int endMin, String name) {
            this.startMin = startMin;
            this.endMin = endMin;
            this.name = name;
        }
    }

    private List<CalculatedSlot> calculateSlotsFromParameters() {
        int openMin = 420; // 07:00
        int closeMin = 1320; // 22:00
        int durationMin = 60; // 60 mins

        if (thamSoRepository != null) {
            try {
                ThamSo openTs = thamSoRepository.findByMaThamSo("TS_Gio_Mo_Cua");
                if (openTs != null) {
                    openMin = parseMinutes(openTs.getGiaTri(), openMin);
                }
                ThamSo closeTs = thamSoRepository.findByMaThamSo("TS_Gio_Dong_Cua");
                if (closeTs != null) {
                    closeMin = parseMinutes(closeTs.getGiaTri(), closeMin);
                }
                ThamSo durTs = thamSoRepository.findByMaThamSo("TS_Thoi_Luong_Ca");
                if (durTs != null) {
                    durationMin = parseDurationMinutes(durTs.getGiaTri(), durTs.getTypeGiaTri(), durationMin);
                }
            } catch (Exception ignored) {}
        }

        if (closeMin <= openMin) {
            closeMin = openMin + 15 * 60;
        }
        if (durationMin < 30) durationMin = 60;

        List<CalculatedSlot> slots = new ArrayList<>();
        int curStart = openMin;
        int caIndex = 1;
        while (curStart + durationMin <= closeMin) {
            int curEnd = curStart + durationMin;
            slots.add(new CalculatedSlot(curStart, curEnd, "Ca " + caIndex));
            caIndex++;
            curStart = curEnd;
        }
        return slots;
    }

    @Override
    @Transactional
    public List<CaDTO> autoGenerateFromParameters() {
        List<CalculatedSlot> slots = calculateSlotsFromParameters();
        if (slots.isEmpty()) {
            return getAllJoinFetch();
        }

        List<Ca> existingCas = caRepository.findAll();
        existingCas.sort((a, b) -> {
            if (a.getThoiGianBatDau() == null || b.getThoiGianBatDau() == null) {
                return Integer.compare(a.getId() != null ? a.getId() : 0, b.getId() != null ? b.getId() : 0);
            }
            return a.getThoiGianBatDau().compareTo(b.getThoiGianBatDau());
        });

        List<Ca> savedCas = new ArrayList<>();
        for (int i = 0; i < slots.size(); i++) {
            CalculatedSlot slot = slots.get(i);
            int sh = slot.startMin / 60;
            int sm = slot.startMin % 60;
            int eh = slot.endMin / 60;
            int em = slot.endMin % 60;

            LocalDateTime startLdt = LocalDateTime.of(2026, 8, 30, sh, sm, 0);
            LocalDateTime endLdt = LocalDateTime.of(2026, 8, 30, eh, em, 0);

            Ca ca;
            if (i < existingCas.size()) {
                ca = existingCas.get(i);
                ca.setTenCa(slot.name);
                ca.setThoiGianBatDau(startLdt);
                ca.setThoiGianKetThuc(endLdt);
                ca.setTrangThai("Hoạt động");
                ca.setDeletedAt(false);
            } else {
                ca = Ca.builder()
                        .tenCa(slot.name)
                        .thoiGianBatDau(startLdt)
                        .thoiGianKetThuc(endLdt)
                        .trangThai("Hoạt động")
                        .deletedAt(false)
                        .build();
            }
            Ca saved = caRepository.save(ca);
            savedCas.add(saved);
        }

        if (existingCas.size() > slots.size()) {
            for (int i = slots.size(); i < existingCas.size(); i++) {
                Ca excess = existingCas.get(i);
                excess.setDeletedAt(true);
                excess.setTrangThai("Ngừng hoạt động");
                caRepository.save(excess);
                if (sanCaRepository != null) {
                    try {
                        sanCaRepository.deleteByCaId(excess.getId());
                    } catch (Exception ignored) {}
                }
            }
        }

        if (sanCaRepository != null) {
            try {
                List<SanBong> allCourts = (sanBongRepository != null) ? sanBongRepository.getAllJoinFetch() : null;
                List<NgayTrongTuan> allDays = (ngayTrongTuanRepository != null) ? ngayTrongTuanRepository.findAll() : null;
                List<SanCa> sanCasToSave = new ArrayList<>();

                for (Ca validCa : savedCas) {
                    long count = sanCaRepository.countByCaId(validCa.getId());
                    if (count > 0) {
                        sanCaRepository.activateByCaId(validCa.getId());
                    } else if (allCourts != null && allDays != null) {
                        for (SanBong court : allCourts) {
                            for (NgayTrongTuan day : allDays) {
                                double price = 200000.0;
                                if (validCa.getThoiGianBatDau() != null && validCa.getThoiGianBatDau().getHour() >= 17) {
                                    price = 300000.0;
                                }
                                if (day.getThuTrongTuan() != null && (day.getThuTrongTuan().equals("Thứ 7") || day.getThuTrongTuan().equals("Chủ Nhật"))) {
                                    price += 50000.0;
                                }

                                SanCa sc = SanCa.builder()
                                        .sanBong(court)
                                        .ca(validCa)
                                        .ngayTrongTuan(day)
                                        .gia(price)
                                        .trangThai("Còn trống")
                                        .deletedAt(false)
                                        .build();
                                sanCasToSave.add(sc);
                            }
                        }
                    }
                }
                if (!sanCasToSave.isEmpty()) {
                    sanCaRepository.saveAll(sanCasToSave);
                }
            } catch (Exception ignored) {}
        }

        return getAllJoinFetch();
    }

    @Override
    public List<CaDTO> getAutoCalculatedPreview() {
        List<CalculatedSlot> slots = calculateSlotsFromParameters();
        List<CaDTO> result = new ArrayList<>();
        int idSeq = 1;
        for (CalculatedSlot slot : slots) {
            int sh = slot.startMin / 60;
            int sm = slot.startMin % 60;
            int eh = slot.endMin / 60;
            int em = slot.endMin % 60;

            CaDTO dto = new CaDTO();
            dto.setId(idSeq++);
            dto.setTenCa(slot.name);
            dto.setThoiGianBatDau(LocalDateTime.of(2026, 8, 30, sh, sm, 0));
            dto.setThoiGianKetThuc(LocalDateTime.of(2026, 8, 30, eh, em, 0));
            dto.setTrangThai("Hoạt động");
            result.add(dto);
        }
        return result;
    }
}
