package org.example.datn_football.rest;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.HashMap;
import java.util.Map;

@CrossOrigin("*")
@RestController
@RequestMapping("api/config")
public class ConfigRest {

    @Value("${google.maps.api-key:}")
    private String googleMapsApiKey;

    @GetMapping("/maps")
    public ResponseEntity<Map<String, String>> getMapsConfig() {
        Map<String, String> response = new HashMap<>();
        response.put("apiKey", googleMapsApiKey != null ? googleMapsApiKey.trim() : "");
        return ResponseEntity.ok(response);
    }
}
