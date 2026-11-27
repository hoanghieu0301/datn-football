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
@Builder
@ToString
public class NuocUongDTO {

    private int id;

    private float donGias;

    private int soLuongs;

    private String tenNuocUong;

    private String trangThai;

    private Boolean deletedAt;

    private LocalDateTime createdAt;

    private String imageData;

    private Integer idVenue;

    private String tenVenue;
}
