package org.example.datn_football.config.VNPay;

import org.example.datn_football.dto.HoaDonChiTietDTO;
import org.example.datn_football.dto.HoaDonDTO;
import org.example.datn_football.service.HoaDonChiTietService;
import org.example.datn_football.service.HoaDonService;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.annotation.Lazy;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Controller
//@RestController
@RequestMapping("/api/vnpay")
public class VNPAYController {

    @Autowired
    private VNPAYService vnPayService;

    @Autowired
    @Lazy
    private HoaDonService hoaDonService;

    @Autowired
    private HoaDonChiTietService hoaDonChiTietService;



    // Chuyển hướng người dùng đến cổng thanh toán VNPAY
    @PostMapping("/submitOrder")
    public ResponseEntity<?> submitOrder(@RequestParam("amount") int orderTotal,
                                         @RequestParam("orderInfo") String orderInfo,
                                         HttpServletRequest request) {
        try {
            String baseUrl = request.getScheme() + "://" + request.getServerName() + ":" + request.getServerPort();
            String vnpayUrl = vnPayService.createOrder(request, orderTotal, orderInfo, baseUrl);
            return ResponseEntity.ok(Map.of("redirectUrl", vnpayUrl));
        } catch (Exception e) {
            return ResponseEntity.status(500).body(Map.of("error", "Error creating payment", "details", e.getMessage()));
        }
    }

    @GetMapping("/vnpay-payment-return")
    public String paymentCompleted(HttpServletRequest request, Model model) {
        int paymentStatus = vnPayService.orderReturn(request);

        // Lấy thông tin vnp_OrderInfo
        String orderInfoRaw = request.getParameter("vnp_OrderInfo"); // Dạng "Thanh toan tien coc dat lich san bong <id>"
        Integer idHoaDon = null;

        try {
            // Tách id từ chuỗi orderInfoRaw
            if (orderInfoRaw != null) {
                String[] parts = orderInfoRaw.trim().split("[\\s+]+");
                idHoaDon = Integer.parseInt(parts[parts.length - 1]); // Lấy phần cuối cùng
            }
        } catch (Exception e) {
            System.err.println("Error parsing idHoaDon from vnp_OrderInfo: " + e.getMessage());
        }
        System.out.println("VNPay return - paymentStatus: " + paymentStatus + ", idHoaDon: " + idHoaDon + ", orderInfo: " + orderInfoRaw);

        // Nếu không lấy được id hóa đơn, trả về lỗi
        if (idHoaDon == null) {
            System.err.println("Invalid vnp_OrderInfo format: " + orderInfoRaw);
            return "/orderFail";
        }

        // Xử lý các thông tin khác
        String paymentTime = request.getParameter("vnp_PayDate");
        String transactionId = request.getParameter("vnp_TransactionNo");
        String totalPrice = request.getParameter("vnp_Amount");

        Long totalAmount = 0L;
        try {
            if (totalPrice != null) {
                totalAmount = Long.parseLong(totalPrice) / 100; // Chia để đưa về đơn vị "đồng"
            }
        } catch (NumberFormatException e) {
            System.err.println("Error parsing totalPrice: " + e.getMessage());
        }

        String formattedDate = "";
        try {
            if (paymentTime != null) {
                SimpleDateFormat inputFormat = new SimpleDateFormat("yyyyMMddHHmmss");
                SimpleDateFormat outputFormat = new SimpleDateFormat("dd/MM/yyyy HH:mm:ss");
                Date date = inputFormat.parse(paymentTime);
                formattedDate = outputFormat.format(date);
            }
        } catch (ParseException e) {
            System.err.println("Error parsing paymentTime: " + e.getMessage());
        }

        // Đối soát số tiền thanh toán với số tiền đặt cọc của hóa đơn để chống gian lận (Amount Tampering)
        HoaDonDTO hoaDonDTO = null;
        try {
            hoaDonDTO = hoaDonService.getOne(idHoaDon);
        } catch (Exception e) {
            System.err.println("Invoice not found: " + idHoaDon);
            return "/orderFail";
        }

        if (paymentStatus == 1) { // Thanh toán thành công từ VNPay
            if (hoaDonDTO != null && hoaDonDTO.getTienCoc() != null) {
                long expectedDeposit = hoaDonDTO.getTienCoc().longValue();
                if (Math.abs(totalAmount - expectedDeposit) > 1000) {
                    System.err.println(">>> [VNPAYController] Cảnh báo gian lận số tiền! Số tiền cọc cần nộp: " 
                            + expectedDeposit + " VNĐ, số tiền VNPay báo về: " + totalAmount + " VNĐ");
                    paymentStatus = 0; // Hủy xác nhận do lệch tiền
                }
            }
        }

        // Cập nhật trạng thái hóa đơn và hóa đơn chi tiết
        if (paymentStatus == 1) { // Thanh toán thành công hợp lệ
            hoaDonService.updateTrangThaiHoaDon(idHoaDon, "Chờ thanh toán");
            List<HoaDonChiTietDTO> hoaDonChiTietList = hoaDonChiTietService.searchFromHoaDon(idHoaDon);

            try {
                System.out.println(">>> [VNPAYController] Payment success for invoice id: " + idHoaDon
                        + ", Customer email: " + (hoaDonDTO != null ? hoaDonDTO.getEmailKhachHang() : "null")
                        + ", Total details: " + (hoaDonChiTietList != null ? hoaDonChiTietList.size() : 0));
                if (hoaDonDTO != null && hoaDonDTO.getEmailKhachHang() != null && !hoaDonDTO.getEmailKhachHang().trim().isEmpty()) {
                    hoaDonService.sendInvoiceEmail(hoaDonDTO, hoaDonChiTietList);
                } else {
                    System.err.println(">>> [VNPAYController] Không gửi email vì email khách hàng trống hoặc null!");
                }
            } catch (Exception e) {
                System.err.println(">>> [VNPAYController] Lỗi khi kích hoạt gửi email: " + e.getMessage());
                e.printStackTrace();
            }

            for (HoaDonChiTietDTO chiTiet : hoaDonChiTietList) {
                hoaDonChiTietService.updateTrangThaiHoaDonChiTiet(chiTiet.getId(), "Chờ nhận sân");
            }
        } else { // Thanh toán thất bại hoặc gian lận số tiền
            hoaDonService.updateTrangThaiHoaDon(idHoaDon, "Đã hủy");
            List<HoaDonChiTietDTO> hoaDonChiTietList = hoaDonChiTietService.searchFromHoaDon(idHoaDon);
            for (HoaDonChiTietDTO chiTiet : hoaDonChiTietList) {
                hoaDonChiTietService.updateTrangThaiHoaDonChiTiet(chiTiet.getId(), "Đã hủy");
                hoaDonChiTietService.huyDatSan(chiTiet.getId());
            }
        }

        // Thêm dữ liệu vào model
        model.addAttribute("orderId", idHoaDon);
        model.addAttribute("totalPrice", totalAmount);
        model.addAttribute("paymentTime", formattedDate);
        model.addAttribute("transactionId", transactionId);

        return paymentStatus == 1 ? "/orderSuccess" : "/orderFail";
    }

    /**
     * IPN Webhook cho VNPay (Xử lý bất đồng bộ khi user đóng trình duyệt trước khi chuyển hướng về trang return)
     */
    @GetMapping("/vnpay-ipn")
    @ResponseBody
    public Map<String, String> vnpayIpn(HttpServletRequest request) {
        int paymentStatus = vnPayService.orderReturn(request);
        String orderInfoRaw = request.getParameter("vnp_OrderInfo");
        Integer idHoaDon = null;

        try {
            if (orderInfoRaw != null) {
                String[] parts = orderInfoRaw.trim().split("[\\s+]+");
                idHoaDon = Integer.parseInt(parts[parts.length - 1]);
            }
        } catch (Exception ignored) {}

        if (idHoaDon == null) {
            return Map.of("RspCode", "01", "Message", "Order not found");
        }

        try {
            HoaDonDTO hoaDonDTO = hoaDonService.getOne(idHoaDon);
            if (hoaDonDTO == null) {
                return Map.of("RspCode", "01", "Message", "Order not found");
            }

            String totalPrice = request.getParameter("vnp_Amount");
            long totalAmount = totalPrice != null ? Long.parseLong(totalPrice) / 100 : 0L;

            if (paymentStatus == 1) {
                if (hoaDonDTO.getTienCoc() != null && Math.abs(totalAmount - hoaDonDTO.getTienCoc().longValue()) > 1000) {
                    return Map.of("RspCode", "04", "Message", "Invalid Amount");
                }
                hoaDonService.updateTrangThaiHoaDon(idHoaDon, "Chờ thanh toán");
                List<HoaDonChiTietDTO> details = hoaDonChiTietService.searchFromHoaDon(idHoaDon);
                for (HoaDonChiTietDTO dt : details) {
                    hoaDonChiTietService.updateTrangThaiHoaDonChiTiet(dt.getId(), "Chờ nhận sân");
                }
                return Map.of("RspCode", "00", "Message", "Confirm Success");
            } else {
                hoaDonService.updateTrangThaiHoaDon(idHoaDon, "Đã hủy");
                return Map.of("RspCode", "00", "Message", "Confirm Success");
            }
        } catch (Exception e) {
            return Map.of("RspCode", "99", "Message", "Unknown error");
        }
    }


}
