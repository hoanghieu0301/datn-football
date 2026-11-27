package org.example.datn_football.controller.client;

import org.example.datn_football.config.security.CheckRole;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class KhachHangNoiQuyController {

    @Autowired
    private CheckRole checkRole;

    @GetMapping("khach-hang-noi-quy3")
    public String dieuHuongKhachHangNoiQuy3(){
        return "client/khach-hang-noi-quy3";
    }

    @GetMapping("listThamSo")
    public String dieuHuongThamSo(HttpServletRequest request){
        if (!checkRole.checkAdmin(request) && !checkRole.checkManager(request)) {
            return "redirect:/dashboard";
        }
        return "list/quan-ly-tham-so";
    }
}
