package org.example.datn_football.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import lombok.ToString;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@ToString
@Builder
public class SanBongDTO {

    private Integer id;

    private String tenSanBong;

    private Integer idLoaiSan;

    private String tenLoaiSan;

    private Integer idVenue;

    private String tenVenue;

    private Integer idSport;

    private String tenSport;

    private String trangThai;

    private Double giaMin;

    private Double giaMax;

    private String giaFormatted;
}
