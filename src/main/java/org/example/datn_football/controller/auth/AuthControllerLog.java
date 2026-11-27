package org.example.datn_football.controller.auth;

import org.example.datn_football.config.security.CookieUtils;
import org.example.datn_football.config.security.jwt.JwtUtils;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class AuthControllerLog {

    @Autowired
    private JwtUtils jwtUtils;

    @GetMapping("/login")
    public String login() {
        return "/auth/login";
    }

    @GetMapping("/register")
    public String register() {
        return "/auth/register";
    }

    @GetMapping("/forgot-password")
    public String forgotPassword() {
        return "/auth/forgot-password";
    }

    @GetMapping("/client/logout")
    public String clientLogout(HttpServletRequest request) {
        String token = CookieUtils.getCookie(request, "authToken");
        if (token != null && !token.trim().isEmpty()) {
            try {
                jwtUtils.deleteToken(jwtUtils.getUserNameFromJwtToken(token));
            } catch (Exception ignored) {}
        }
        return "redirect:/khach-hang/trang-chu";
    }
    @GetMapping("/admin/logout")
    public String adminLogout(HttpServletRequest request) {
        String token = CookieUtils.getCookie(request, "authToken");
        if (token != null && !token.trim().isEmpty()) {
            try {
                jwtUtils.deleteToken(jwtUtils.getUserNameFromJwtToken(token));
            } catch (Exception ignored) {}
        }
        return "redirect:/login";
    }
}
