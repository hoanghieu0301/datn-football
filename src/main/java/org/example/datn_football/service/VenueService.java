package org.example.datn_football.service;

import org.example.datn_football.dto.VenueDTO;
import org.example.datn_football.entity.Venue;

import java.util.List;

public interface VenueService {

    List<VenueDTO> getAllActive();

    List<VenueDTO> getAllVisible();

    List<VenueDTO> getNearbyVenues(Double userLat, Double userLng, Integer sportId, Double radiusKm, String sortBy);

    List<VenueDTO> searchVenues(Double userLat, Double userLng, Integer sportId, String keyword, String area, String courtType, Double minPrice, Double maxPrice, String sortBy);

    VenueDTO getById(Integer id, Double userLat, Double userLng);

    VenueDTO getBySlug(String slug);

    VenueDTO create(VenueDTO venueDTO);

    VenueDTO update(Integer id, VenueDTO venueDTO);

    void delete(Integer id);

    VenueDTO toDTO(Venue venue, Double userLat, Double userLng);

    VenueDTO toDTO(Venue venue, Double userLat, Double userLng, Integer sportId);

    Venue toEntity(VenueDTO dto);
}
