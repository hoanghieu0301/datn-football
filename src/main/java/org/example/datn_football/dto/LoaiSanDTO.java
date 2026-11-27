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
public class LoaiSanDTO {

    private Integer id;

    private String tenLoaiSan;

    private String trangThai;

    private Integer idSport;

    private String tenSport;
}
