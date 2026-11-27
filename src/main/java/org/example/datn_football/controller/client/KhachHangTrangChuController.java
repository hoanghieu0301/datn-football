package org.example.datn_football.controller.client;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class KhachHangTrangChuController {

    @GetMapping({"/", "/khach-hang/trang-chu"})
    public String hienThi(){
        return "client/khach-hang-index";
    }

    @GetMapping("/khach-hang/danh-sach-san")
    public String danhSachSan(){
        return "client/danh-sach-san";
    }
}
