package org.example.datn_football.service.Imp;

import org.example.datn_football.config.security.CheckRole;
import org.example.datn_football.config.security.CookieUtils;
import org.example.datn_football.config.security.jwt.JwtUtils;
import org.example.datn_football.dto.ApiResponseDto;
import org.example.datn_football.dto.KhachHangDTO;
import org.example.datn_football.dto.NhanVienDTO;
import org.example.datn_football.entity.KhachHang;
import org.example.datn_football.entity.NhanVien;
import org.example.datn_football.entity.auth.ResponseStatus;
import org.example.datn_football.entity.auth.User;
import org.example.datn_football.repository.KhachHangRepository;
import org.example.datn_football.repository.UserRepository;
import org.example.datn_football.service.UserService;
import jakarta.servlet.http.HttpServletRequest;
import org.modelmapper.ModelMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.stereotype.Component;

@Component
public class UserServiceImpl implements UserService {
    private final UserRepository userRepository;

    private final JwtUtils jwtUtils;

    private final KhachHangRepository khachHangRepository;

    private final ModelMapper modelMapper;


    public UserServiceImpl(UserRepository userRepository, JwtUtils jwtUtils, KhachHangRepository khachHangRepository, ModelMapper modelMapper) {
        this.userRepository = userRepository;
        this.jwtUtils = jwtUtils;
        this.khachHangRepository = khachHangRepository;
        this.modelMapper = modelMapper;
    }

    @Override
    public boolean existByUsername(String username) {
        return userRepository.existsByUsername(username);
    }

    @Override
    public boolean existByEmail(String email) {
        return userRepository.existsByEmail(email);
    }

    @Override
    public void save(User user) {
        userRepository.save(user);
    }

    @Override
    public ResponseEntity<ApiResponseDto<?>> getUserInRequest(HttpServletRequest request) {
        String token = CookieUtils.getCookie(request, "authToken");
        if (token != null && jwtUtils.validateJwtToken(token) && jwtUtils.checkBlackList(token)) {
            String username = jwtUtils.getUserNameFromJwtToken(token);
            User user = userRepository.findByEmail(username)
                    .orElseThrow(() -> new UsernameNotFoundException("User Not Found with username: " + username));
            KhachHang khachHang = khachHangRepository.findKhachHangByEmail(user.getEmail());
            if (khachHang != null) {
                khachHang.setMatKhau(user.getPassword());
                return ResponseEntity.ok(ApiResponseDto.builder()
                        .status(String.valueOf(ResponseStatus.SUCCESS))
                        .response(modelMapper.map(khachHang, KhachHangDTO.class)).build());
            } else {
                return ResponseEntity.ok(ApiResponseDto.builder()
                        .status(String.valueOf(ResponseStatus.FAIL))
                        .message("Tài khoản chưa có hồ sơ khách hàng!")
                        .response(null).build());
            }
        }
        return ResponseEntity.ok(ApiResponseDto.builder()
                .status(String.valueOf(ResponseStatus.FAIL))
                .message("Customer doesn't login!")
                .response(null).build());
    }

}