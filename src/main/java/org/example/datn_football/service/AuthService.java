package org.example.datn_football.service;

import org.example.datn_football.dto.ApiResponseDto;

import org.example.datn_football.dto.request.ChangePassRequest;
import org.example.datn_football.dto.request.OtpRequest;
import org.example.datn_football.dto.request.SignInRequestDto;
import org.example.datn_football.dto.request.SignUpRequestDto;
import org.example.datn_football.exception.RoleNotFoundException;
import org.example.datn_football.exception.UserAlreadyExistsException;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;

@Service
public interface AuthService {
    ResponseEntity<ApiResponseDto<?>> signUp(SignUpRequestDto signUpRequestDto) throws UserAlreadyExistsException, RoleNotFoundException;
    ResponseEntity<ApiResponseDto<?>> signIn(SignInRequestDto signInRequestDto);
    ResponseEntity<?> logout(String userName);
    ResponseEntity<?> changePass(HttpServletRequest request, ChangePassRequest changePassRequest);
    ResponseEntity<?> getRole(HttpServletRequest request);

    ResponseEntity<?> getOtp(String email) throws UserAlreadyExistsException;

    ResponseEntity<?> checkOtp(OtpRequest request);
}
