package org.example.datn_football.controller.client;

import org.example.datn_football.config.security.CheckRole;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class KhachHangDatSanController {

    @Autowired
    private CheckRole checkRole;

    @GetMapping("/khach-hang/dat-san")
    public String hienThi(HttpServletRequest request) {
        return "/client/khach-hang-dat-lich";
    }

}
