package org.example.datn_football.rest.auth;

import org.example.datn_football.config.security.jwt.JwtUtils;
import org.example.datn_football.dto.ApiResponseDto;

import org.example.datn_football.dto.request.ChangePassRequest;
import org.example.datn_football.dto.request.OtpRequest;
import org.example.datn_football.dto.request.SignInRequestDto;
import org.example.datn_football.dto.request.SignUpRequestDto;
import org.example.datn_football.exception.RoleNotFoundException;
import org.example.datn_football.exception.UserAlreadyExistsException;
import org.example.datn_football.service.AuthService;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.validation.Valid;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/auth")
public class AuthController {
    @Autowired
    private AuthService authService;


    @PostMapping("/sign-up")
    public ResponseEntity<ApiResponseDto<?>> registerUser(@RequestBody @Valid SignUpRequestDto signUpRequestDto)
            throws UserAlreadyExistsException, RoleNotFoundException {
        return authService.signUp(signUpRequestDto);
    }

    @PostMapping("/sign-in")
    public ResponseEntity<ApiResponseDto<?>> signInUser(@RequestBody @Valid SignInRequestDto signInRequestDto){
        return authService.signIn(signInRequestDto);
    }
    @PutMapping("/change-pass")
    public ResponseEntity<?>changepass(HttpServletRequest http, @RequestBody ChangePassRequest request) {
        return authService.changePass(http, request);
    }
    @GetMapping("get-role")
    public ResponseEntity<?> getRole(HttpServletRequest request){
        return authService.getRole(request);
    }

    @GetMapping("otp")
    public ResponseEntity<?> otp(@RequestParam String email) throws UserAlreadyExistsException {
        return authService.getOtp(email);
    }
    @PutMapping("check-otp")
    public ResponseEntity<?> checkOtp(@RequestBody OtpRequest request) throws UserAlreadyExistsException {
        return authService.checkOtp(request);
    }

}
