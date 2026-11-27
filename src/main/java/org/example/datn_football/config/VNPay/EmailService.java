package org.example.datn_football.config.VNPay;

import org.example.datn_football.dto.HoaDonChiTietDTO;
import org.example.datn_football.dto.HoaDonDTO;
import org.example.datn_football.dto.PhieuGiamGiaDTO;
import org.example.datn_football.entity.HoaDon;
import jakarta.mail.MessagingException;
import jakarta.mail.internet.MimeMessage;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.MimeMessageHelper;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.thymeleaf.context.Context;
import org.thymeleaf.spring6.SpringTemplateEngine;

import java.util.List;

@Service
public class EmailService {
    @Autowired
    private JavaMailSender javaMailSender;

    @Autowired
    private SpringTemplateEngine springTemplateEngine;

    @Async
    @Transactional
    public void sendInvoiceEmail(HoaDonDTO hoaDonDTO, List<HoaDonChiTietDTO> hoaDonChiTietList) {
        try {
            System.out.println(">>> [EmailService] Bắt đầu gửi email hóa đơn tới: " + hoaDonDTO.getEmailKhachHang());
            // Tạo Context cho Thymeleaf
            Context context = new Context();
            context.setVariable("hoaDon", hoaDonDTO);
            context.setVariable("chiTietHoaDon", hoaDonChiTietList);

            // Render nội dung email từ template
            String emailContent = springTemplateEngine.process("invoiceTemplate", context);

            // Tạo email
            MimeMessage message = javaMailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(message, true, "UTF-8");
            helper.setFrom("LockPitch <hoangxuanhieu0301@gmail.com>");
            helper.setTo(hoaDonDTO.getEmailKhachHang());
            String maDon = hoaDonDTO.getMaHoaDon() != null ? hoaDonDTO.getMaHoaDon() : ("HD" + hoaDonDTO.getId());
            helper.setSubject("LockPitch - Biên lai chuyển tiền & xác nhận đặt sân #" + maDon);
            helper.setText(emailContent, true);

            // Gửi email
            javaMailSender.send(message);
            System.out.println(">>> [EmailService] Gửi email hóa đơn THÀNH CÔNG tới: " + hoaDonDTO.getEmailKhachHang());
        } catch (Exception e) {
            System.err.println(">>> [EmailService] LỖI khi gửi email hóa đơn: " + e.getMessage());
            e.printStackTrace();
        }
    }

    @Async
    @Transactional
    public void sendPGGEmail(String email, String subject, String templateName, Context context) {
        try {
            MimeMessage mimeMessage = javaMailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(mimeMessage, true, "UTF-8");

            // Render nội dung email từ template
            String emailContent = springTemplateEngine.process(templateName, context);

            helper.setTo(email);
            helper.setSubject(subject);
            helper.setText(emailContent, true);

            // Gửi email
            javaMailSender.send(mimeMessage);
        } catch (MessagingException e) {
//            System.err.println("Lỗi khi gửi email: " + e.getMessage());
        }
    }
}
