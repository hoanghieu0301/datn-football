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
public class SportDTO {
    private Integer id;
    private String name;
    private String slug;
    private String icon;
    private String image;
    private String description;
    private String status;
    private Integer totalCourts;
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;
}
