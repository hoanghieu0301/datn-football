package org.example.datn_football.dto.request;

import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Set;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class SignUpRequestDto {
    @NotBlank(message = "Tên tài khoản không được để trống!")
    @Size(min = 3, message = "Tên tài khoản phải có tối thiểu 3 ký tự!")
    @Size(max = 50, message = "Tên tài khoản tối đa 50 ký tự!")
    private String username;

    @Email(message = "Email không đúng định dạng!")
    @NotBlank(message = "Email không được để trống!")
    private String email;

    @NotBlank(message = "Mật khẩu không được để trống!")
    @Size(min = 6, message = "Mật khẩu phải có tối thiểu 6 ký tự!")
    @Size(max = 50, message = "Mật khẩu tối đa 50 ký tự!")
    private String password;

    @NotBlank(message = "Họ và tên không được để trống!")
    @Size(min = 2, message = "Họ và tên phải có tối thiểu 2 ký tự!")
    @Size(max = 100, message = "Họ và tên tối đa 100 ký tự!")
    private String name;

    private String phoneNumber;

    private Set<String> roles;
}
