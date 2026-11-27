package org.example.datn_football.dto;

import org.example.datn_football.entity.ChiTietHinhThucThanhToan;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

import java.math.BigDecimal;

@NoArgsConstructor
@Getter
@Setter
public class HTTTDto {
    private int idHD;
    private int idHttt;
    private BigDecimal soTien;

}
