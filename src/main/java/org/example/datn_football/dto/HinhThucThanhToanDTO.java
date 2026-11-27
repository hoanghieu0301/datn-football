package org.example.datn_football.dto;

import org.example.datn_football.entity.HoaDonChiTiet;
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
public class HinhThucThanhToanDTO {

    private Integer id;

    private String hinhThucThanhToan;

    private String trangThai;

    private LocalDateTime createdAt;

    private LocalDateTime updatedAt;

    private boolean deletedAt;

}
