package org.example.datn_football.service;

import org.example.datn_football.dto.SportDTO;
import org.example.datn_football.entity.Sport;

import java.util.List;

public interface SportService {

    List<SportDTO> getAllActive();

    List<SportDTO> getAllVisible();

    SportDTO getById(Integer id);

    SportDTO getBySlug(String slug);

    SportDTO create(SportDTO sportDTO);

    SportDTO update(Integer id, SportDTO sportDTO);

    void delete(Integer id);

    SportDTO toDTO(Sport sport);

    Sport toEntity(SportDTO dto);
}
