package org.example.datn_football.controller;

import org.example.datn_football.service.VenueService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class DashboardController {

    private final VenueService venueService;

    @Autowired
    public DashboardController(VenueService venueService) {
        this.venueService = venueService;
    }

    @GetMapping({"/dashboard", "/admin/dashboard", "/home-admin"})
    public String dashboard(Model model) {
        try {
            model.addAttribute("listVenues", venueService.getAllVisible());
        } catch (Exception e) {
            model.addAttribute("listVenues", java.util.Collections.emptyList());
        }
        return "list/dashboard";
    }
}
