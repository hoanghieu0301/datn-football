package org.example.datn_football.service;

import org.example.datn_football.dto.ApiResponseDto;
import org.example.datn_football.entity.auth.User;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;

@Service
public interface UserService {
    boolean existByUsername(String username);
    boolean existByEmail(String email);
    void save(User user);

    ResponseEntity<ApiResponseDto<?>> getUserInRequest(HttpServletRequest request);

}
