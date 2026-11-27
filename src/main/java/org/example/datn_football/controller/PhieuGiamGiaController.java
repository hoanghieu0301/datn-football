package org.example.datn_football.controller;

import org.example.datn_football.config.security.CheckRole;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class PhieuGiamGiaController {

    @Autowired
    private CheckRole checkRole;

    @GetMapping("phieu-giam-gia")
    public String hienThi(HttpServletRequest request) {
        if (!checkRole.checkAdmin(request) && !checkRole.checkManager(request) && !checkRole.checkEmployee(request)) {
            return "redirect:/dashboard";
        }
        return "list/quan-ly-pgg";
    }

}
