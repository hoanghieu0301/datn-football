package org.example.datn_football.controller;

import org.example.datn_football.config.security.CheckRole;
import org.example.datn_football.service.VenueService;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;

@Controller
@RequestMapping("thong-ke")
public class ThongKeController {

    private final VenueService venueService;
    private final CheckRole checkRole;

    @Autowired
    public ThongKeController(VenueService venueService, CheckRole checkRole) {
        this.venueService = venueService;
        this.checkRole = checkRole;
    }

    @GetMapping("")
    public String hienThi(HttpServletRequest request, Model model){
        if (!checkRole.checkAdmin(request) && !checkRole.checkManager(request)) {
            return "redirect:/dashboard";
        }
        try {
            model.addAttribute("listVenues", venueService.getAllVisible());
        } catch (Exception e) {
            model.addAttribute("listVenues", java.util.Collections.emptyList());
        }
        return "/list/thong-ke";
    }
}
