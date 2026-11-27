package org.example.datn_football.service;

import org.example.datn_football.dto.PhieuGiamGiaDTO;
import org.example.datn_football.entity.HoaDon;
import org.example.datn_football.entity.HoaDonChiTiet;
import org.example.datn_football.entity.PhieuGiamGia;
import org.example.datn_football.repository.HoaDonChiTietRepository;
import org.example.datn_football.repository.HoaDonRepository;
import org.example.datn_football.repository.PhieuGiamGiaRepository;
import org.springframework.boot.context.event.ApplicationReadyEvent;
import org.springframework.context.event.EventListener;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.util.Date;
import java.util.List;

@Service
public class UpdateService {

    @Autowired
    private PhieuGiamGiaRepository phieuGiamGiaRepository;

    @Autowired
    private HoaDonRepository hoaDonRepository;

    @Autowired
    private HoaDonChiTietRepository hoaDonChiTietRepository;

    @Scheduled(cron = "0 0 0 * * *") // Chạy vào 00:00:00 mỗi ngày
    @Scheduled(fixedRate = 300000) // Quét mỗi 5 phút để cập nhật trạng thái phiếu giảm giá
    public void updateAtMidnight() {
        updateAllVoucherStatuses();
    }

    @EventListener(ApplicationReadyEvent.class)
    public void onApplicationReady() {
        updateAllVoucherStatuses();
    }

    public void updateAllVoucherStatuses() {
        List<PhieuGiamGia> vouchers = phieuGiamGiaRepository.findAll();
        LocalDate today = LocalDate.now();

        for (PhieuGiamGia voucher : vouchers) {
            if (voucher.getNgayBatDau() == null || voucher.getNgayKetThuc() == null) continue;
            LocalDate startDate = voucher.getNgayBatDau().toLocalDate();
            LocalDate endDate = voucher.getNgayKetThuc().toLocalDate();

            if (endDate.isBefore(today) || (voucher.getSoLuong() != null && voucher.getSoLuong() <= 0)) {
                voucher.setTrangThai("Đã kết thúc");
            } else if (startDate.isAfter(today)) {
                voucher.setTrangThai("Sắp diễn ra");
            } else {
                if (!"Đã kết thúc".equals(voucher.getTrangThai())) {
                    voucher.setTrangThai("Đang diễn ra");
                }
            }
        }

        phieuGiamGiaRepository.saveAll(vouchers);
    }

    /**
     * Tự động quét và hủy các hóa đơn "Chờ đặt cọc" quá hạn 15 phút (khách không thanh toán VNPay)
     * Chạy định kỳ mỗi 60 giây để giải phóng sân thi đấu cho khách khác.
     */
    @Scheduled(fixedRate = 60000)
    @Transactional
    public void autoCancelExpiredPendingInvoices() {
        try {
            List<HoaDon> pendingList = hoaDonRepository.findPendingDepositInvoices();
            if (pendingList == null || pendingList.isEmpty()) {
                return;
            }

            long now = System.currentTimeMillis();
            long maxWaitMillis = 15 * 60 * 1000; // 15 phút

            for (HoaDon hd : pendingList) {
                Date createdDate = hd.getNgayTao();
                if (createdDate != null && (now - createdDate.getTime()) > maxWaitMillis) {
                    System.out.println(">>> [UpdateService] Tự động hủy hóa đơn chờ đặt cọc quá hạn: " + hd.getMaHoaDon() + " (ID: " + hd.getId() + ")");
                    hd.setTrangThai("Đã hủy");
                    hoaDonRepository.save(hd);

                    List<HoaDonChiTiet> details = hoaDonChiTietRepository.searchFromHoaDon(hd.getId());
                    if (details != null && !details.isEmpty()) {
                        for (HoaDonChiTiet dt : details) {
                            dt.setTrangThai("Đã hủy");
                            dt.setDeletedAt(true);
                        }
                        hoaDonChiTietRepository.saveAll(details);
                    }
                }
            }
        } catch (Exception e) {
            System.err.println(">>> [UpdateService] Lỗi khi tự động hủy hóa đơn quá hạn: " + e.getMessage());
        }
    }
}
