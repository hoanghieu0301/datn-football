package org.example.datn_football.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import lombok.ToString;

import java.time.LocalDateTime;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@ToString
@Builder
public class DanhGiaDTO {
    private Integer id;
    private Integer idKhachHang;
    private String tenKhachHang;
    private Integer idVenue;
    private String tenVenue;
    private Integer idSanBong;
    private String tenSanBong;
    private Integer rating;
    private String comment;
    private String imageUrl;
    private LocalDateTime createdAt;
}
