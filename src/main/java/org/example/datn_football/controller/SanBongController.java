package org.example.datn_football.controller;

import org.example.datn_football.config.security.CheckRole;
import jakarta.servlet.http.HttpServletRequest;
import org.example.datn_football.dto.CaDTO;
import org.example.datn_football.dto.LoaiSanDTO;
import org.example.datn_football.dto.NgayTrongTuanDTO;
import org.example.datn_football.dto.SanBongDTO;
import org.example.datn_football.dto.SanCaDTO;
import org.example.datn_football.rest.CaRest;
import org.example.datn_football.rest.LoaiSanRest;
import org.example.datn_football.rest.NgayTrongTuanRest;
import org.example.datn_football.rest.SanBongRest;
import org.example.datn_football.dto.SportDTO;
import org.example.datn_football.dto.VenueDTO;
import org.example.datn_football.service.SanBongService;
import org.example.datn_football.service.SportService;
import org.example.datn_football.service.VenueService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.ResponseBody;
import org.springframework.web.client.RestTemplate;
import org.springframework.web.util.UriComponentsBuilder;

import java.util.Arrays;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

@Controller
public class SanBongController {

    private RestTemplate restTemplate;

    private SanBongRest sanBongRest;

    private LoaiSanRest loaiSanRest;

    private CaRest caRest;

    private NgayTrongTuanRest ngayTrongTuanRest;

    private SanBongService sanBongService;

    private VenueService venueService;

    private SportService sportService;

    @Autowired(required = false)
    private CheckRole checkRole;

    @Autowired
    public SanBongController(RestTemplate restTemplate, SanBongRest sanBongRest, LoaiSanRest loaiSanRest, CaRest caRest,
                             NgayTrongTuanRest ngayTrongTuanRest, SanBongService sanBongService,
                             VenueService venueService, SportService sportService) {
        this.restTemplate = restTemplate;
        this.sanBongRest = sanBongRest;
        this.loaiSanRest = loaiSanRest;
        this.caRest = caRest;
        this.ngayTrongTuanRest = ngayTrongTuanRest;
        this.sanBongService = sanBongService;
        this.venueService = venueService;
        this.sportService = sportService;
    }

    @GetMapping("/timTenSanBongTheoIdLoaiSan")
    public String getSanBongsByLoaiSanIds(@RequestParam("idLoaiSan") Integer idLoaiSan, Model model) {
        System.out.println("Mtam77");
        List<SanBongDTO> sanBongs = sanBongService.getSanBongsByLoaiSanId(idLoaiSan);

        model.addAttribute("listSB", sanBongs);
        System.out.println("Haha: "+sanBongs);
        return "quan-ly-san-bong"; // Thay thế "list-san-bong" bằng tên view của bạn
    }


    @PostMapping("/sanBong/add")
    public String add(@ModelAttribute("sanBong") SanBongDTO sanBongDTO) {
        RestTemplate restTemplate = new RestTemplate();

        UriComponentsBuilder builder = UriComponentsBuilder.fromUriString("http://localhost:8080/san-bong");

        restTemplate.postForObject(builder.toUriString(), sanBongDTO, Void.class);


        return "redirect:/listSanBong";
    }

    @GetMapping("/sanBong/edit/{id}")
    @ResponseBody
    public SanBongDTO edit(@PathVariable("id") Integer id) {
        System.out.println("Haahaaa");
        SanBongDTO sanBongDTO = restTemplate.getForObject(
                "http://localhost:8080/san-bong/{id}",
                SanBongDTO.class,
                id
        );
        return sanBongDTO;
    }



    @PostMapping("/sanBong/update")
    public String update(@ModelAttribute("sanBong") SanBongDTO sanBongDTO) {
        System.out.println("hahaupdate");
        RestTemplate restTemplate = new RestTemplate();
        restTemplate.put("http://localhost:8080/san-bong/{id}", sanBongDTO, sanBongDTO.getId());
        System.out.println("Haha:"+sanBongDTO.getId());
        return "redirect:/listSanBong";
    }

    @GetMapping("/listSanBong")
    public String HienThi(HttpServletRequest request, Model model) {
        if (checkRole != null && !checkRole.checkAdmin(request) && !checkRole.checkManager(request)) {
            return "redirect:/dashboard";
        }

        List<LoaiSanDTO> listRest1 = loaiSanRest.getAll().getBody();
        Set<String> listTTLS = new HashSet<>(listRest1.stream()
                .map(LoaiSanDTO::getTrangThai)
                .collect(Collectors.toList()));

        model.addAttribute("listTTLS",listTTLS);

        List<SanBongDTO> listRest2 = sanBongRest.getAll().getBody();
        Set<String> listTTSB = new HashSet<>(listRest2.stream()
                .map(SanBongDTO::getTrangThai)
                .collect(Collectors.toList()));

        model.addAttribute("listTTSB",listTTSB);

        List<CaDTO> listRest3 = caRest.getAll().getBody();
        Set<String> listTTC = new HashSet<>(listRest3.stream()
                .map(CaDTO::getTrangThai)
                .collect(Collectors.toList()));

        model.addAttribute("listTTC",listTTC);

        model.addAttribute("listLS", Arrays.asList(restTemplate.getForObject(
                "http://localhost:8080/loai-san/hien-thi",
                LoaiSanDTO[].class
        )));

        NgayTrongTuanDTO[] nttArray = restTemplate.getForObject(
                "http://localhost:8080/ngay-trong-tuan/hien-thi",
                NgayTrongTuanDTO[].class
        );
        List<NgayTrongTuanDTO> listNTTDistinct = new java.util.ArrayList<>();
        if (nttArray != null) {
            Set<String> seenDays = new HashSet<>();
            for (NgayTrongTuanDTO ntt : nttArray) {
                if (ntt.getThuTrongTuan() != null && seenDays.add(ntt.getThuTrongTuan().trim())) {
                    listNTTDistinct.add(ntt);
                }
            }
        }
        model.addAttribute("listNTT", listNTTDistinct);

        model.addAttribute("listC", Arrays.asList(restTemplate.getForObject(
                "http://localhost:8080/ca/hien-thi",
                CaDTO[].class
        )));

        model.addAttribute("listSB", Arrays.asList(restTemplate.getForObject(
                "http://localhost:8080/san-bong/hien-thi",
                SanBongDTO[].class
        )));

        model.addAttribute("listSC", Arrays.asList(restTemplate.getForObject(
                "http://localhost:8080/san-ca/hien-thi",
                SanCaDTO[].class
        )));

        model.addAttribute("listVenues", venueService.getAllActive());
        model.addAttribute("listSports", sportService.getAllActive());

        model.addAttribute("sanCa",new SanCaDTO());
        model.addAttribute("sanBong",new SanBongDTO());
        model.addAttribute("ca",new CaDTO());
        model.addAttribute("ngayTrongTuan",new NgayTrongTuanDTO());
        model.addAttribute("loaiSan",new LoaiSanDTO());
        return "/list/quan-ly-san-bong3";
    }

}

