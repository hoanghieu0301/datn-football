package org.example.datn_football.rest.client;

import org.example.datn_football.config.security.CookieUtils;
import org.example.datn_football.config.security.jwt.JwtUtils;
import org.example.datn_football.dto.ApiResponseDto;
import org.example.datn_football.exception.UserAlreadyExistsException;
import org.example.datn_football.service.UserService;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("customer")
public class ClientAcount {

    @Autowired
    JwtUtils jwtUtils;

    @Autowired
    private UserService userService;

    @GetMapping("get-customer")
    public ResponseEntity<ApiResponseDto<?>> getCustomerInRequest(HttpServletRequest request) {
        return userService.getUserInRequest(request);
    }

    @GetMapping("check-login")
    public ResponseEntity<?> checkLogin(HttpServletRequest request) {
        String token = CookieUtils.getCookie(request, "authToken");
        if (token != null && jwtUtils.validateJwtToken(token) && jwtUtils.checkBlackList(token) ) {
            return ResponseEntity.ok(true);
        }
        return ResponseEntity.ok(new UserAlreadyExistsException("User don't login"));
    }
}
