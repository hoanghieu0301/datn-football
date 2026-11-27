package org.example.datn_football.controller;

import org.example.datn_football.config.security.CheckRole;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class SportController {

    @Autowired
    private CheckRole checkRole;

    @GetMapping("/quan-ly-mon-the-thao")
    public String index(HttpServletRequest request) {
        if (!checkRole.checkAdmin(request) && !checkRole.checkManager(request)) {
            return "redirect:/dashboard";
        }
        return "list/quan-ly-mon-the-thao";
    }
}
