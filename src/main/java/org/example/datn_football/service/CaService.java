package org.example.datn_football.service;

import org.example.datn_football.dto.CaDTO;

import java.util.List;

public interface CaService {

    List<CaDTO> getAll();

    CaDTO getOne(Integer id);

    CaDTO save(CaDTO caDTO);

    CaDTO update(Integer id, CaDTO caDTO);

    void delete(Integer id);

    void deletedAt(Integer id);

    void updateTrangThai(Integer id, String status);

    List<CaDTO> getAllJoinFetch();

    List<CaDTO> listAllSortPage(Integer pageNum, String sortDirection, int[] totalPageElement);

    List<CaDTO> searchKeyWords(Integer pageNum, String keyWords, String sortDirection, int[] totalPageElement, Integer id);

    List<CaDTO> autoGenerateFromParameters();

    List<CaDTO> getAutoCalculatedPreview();
}
