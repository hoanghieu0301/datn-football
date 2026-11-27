package org.example.datn_football.dto.request;

import lombok.Getter;
import lombok.Setter;

@Setter
@Getter
public class OtpRequest {
    private String otp;
    private String email;
}
