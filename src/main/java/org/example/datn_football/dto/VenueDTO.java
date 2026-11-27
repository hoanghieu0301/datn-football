package org.example.datn_football.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import lombok.ToString;

import java.time.LocalTime;
import java.util.List;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@ToString
@Builder
public class VenueDTO {
    private Integer id;
    private String name;
    private String slug;
    private String description;
    private String address;
    private String province;
    private String district;
    private String ward;
    private Double latitude;
    private Double longitude;
    private String mapUrl;
    private String phone;
    private String email;
    private LocalTime openingTime;
    private LocalTime closingTime;
    private String avatarUrl;
    private String amenities;
    private String status;
    private Integer ownerId;
    private Double distanceKm;
    private Double avgRating;
    private Integer totalReviews;
    private Double minPrice;
    private List<String> sportsAvailable;
    private List<String> courtTypes;
    private Integer availableCourtsCount;
}
