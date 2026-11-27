package org.example.datn_football.config;

import org.example.datn_football.entity.Ca;
import org.example.datn_football.entity.LoaiSan;
import org.example.datn_football.entity.NgayTrongTuan;
import org.example.datn_football.entity.NhanVien;
import org.example.datn_football.entity.SanBong;
import org.example.datn_football.entity.SanCa;
import org.example.datn_football.entity.Sport;
import org.example.datn_football.entity.ThamSo;
import org.example.datn_football.entity.Venue;
import org.example.datn_football.entity.auth.ERole;
import org.example.datn_football.entity.auth.Role;
import org.example.datn_football.entity.auth.User;
import org.example.datn_football.repository.CaRepository;
import org.example.datn_football.repository.LoaiSanRepository;
import org.example.datn_football.repository.NgayTrongTuanRepository;
import org.example.datn_football.repository.NhanVienReposity;
import org.example.datn_football.repository.RoleRepository;
import org.example.datn_football.repository.SanBongRepository;
import org.example.datn_football.repository.SanCaRepository;
import org.example.datn_football.repository.SportRepository;
import org.example.datn_football.repository.ThamSoRepository;
import org.example.datn_football.repository.UserRepository;
import org.example.datn_football.repository.VenueRepository;
import jakarta.annotation.PostConstruct;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;

import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Optional;
import java.util.Set;

@Component
@Slf4j
public class DataInitializer {
    private final UserRepository userRepository;
    private final RoleRepository roleRepository;
    private final PasswordEncoder passwordEncoder;
    private final NhanVienReposity nhanVienReposity;
    private final SportRepository sportRepository;
    private final VenueRepository venueRepository;
    private final LoaiSanRepository loaiSanRepository;
    private final SanBongRepository sanBongRepository;
    private final CaRepository caRepository;
    private final NgayTrongTuanRepository ngayTrongTuanRepository;
    private final SanCaRepository sanCaRepository;
    private final ThamSoRepository thamSoRepository;

    @Value("${db.generator.is-generated:false}")
    private boolean isGenerated;

    @Autowired
    public DataInitializer(UserRepository userRepository,
                           RoleRepository roleRepository,
                           PasswordEncoder passwordEncoder,
                           NhanVienReposity nhanVienReposity,
                           SportRepository sportRepository,
                           VenueRepository venueRepository,
                           LoaiSanRepository loaiSanRepository,
                           SanBongRepository sanBongRepository,
                           CaRepository caRepository,
                           NgayTrongTuanRepository ngayTrongTuanRepository,
                           SanCaRepository sanCaRepository,
                           ThamSoRepository thamSoRepository) {
        this.userRepository = userRepository;
        this.roleRepository = roleRepository;
        this.passwordEncoder = passwordEncoder;
        this.nhanVienReposity = nhanVienReposity;
        this.sportRepository = sportRepository;
        this.venueRepository = venueRepository;
        this.loaiSanRepository = loaiSanRepository;
        this.sanBongRepository = sanBongRepository;
        this.caRepository = caRepository;
        this.ngayTrongTuanRepository = ngayTrongTuanRepository;
        this.sanCaRepository = sanCaRepository;
        this.thamSoRepository = thamSoRepository;
    }

    @PostConstruct
    public void init() {
        initRolesAndAdmin();
        initDepositParam();
        if (!isGenerated) {
            log.info("Database generation is disabled (GENERATE_DB=false). Skipping mock data seeding.");
            return;
        }
        initSports();
        initVenues();
        initCourtTypesAndCourts();
        initShiftsAndWeekDays();
        initSanCaSlots();
    }

    private void initRolesAndAdmin() {
        for (ERole role : ERole.values()) {
            if (roleRepository.findByName(role) == null) {
                roleRepository.save(new Role(role));
            }
        }
        Optional<User> userOptional = userRepository.findById(1L);
        if (userOptional.isEmpty()) {
            User user = new User();
            user.setUsername("admin");
            user.setPassword(passwordEncoder.encode("admin123"));
            user.setEmail("admin@gmail.com");
            Role role = roleRepository.findByName(ERole.ROLE_ADMIN);
            if (role != null) {
                Set<Role> roles = new HashSet<>();
                roles.add(role);
                user.setRoles(roles);
            }
            user.setEnabled(true);
            userRepository.save(user);

            NhanVien nhanVien = new NhanVien();
            nhanVien.setEmail("admin@gmail.com");
            nhanVien.setTrangThai("active");
            nhanVien.setTenNhanVien("admin");
            nhanVien.setMatKhau(passwordEncoder.encode("admin123"));
            nhanVien.setMaNhanVien("admin");
            nhanVien.setDiaChi("admin");
            nhanVienReposity.save(nhanVien);
        }
    }

    private void initSports() {
        if (sportRepository.count() == 0) {
            List<Sport> sports = List.of(
                    Sport.builder().name("Bóng đá").slug("bong-da").icon("⚽").description("Sân cỏ nhân tạo tiêu chuẩn 5, 7, 11 người").status("ACTIVE").deletedAt(false).build(),
                    Sport.builder().name("Cầu lông").slug("cau-long").icon("🏸").description("Sân thảm PVC thi đấu tiêu chuẩn BWF").status("ACTIVE").deletedAt(false).build(),
                    Sport.builder().name("Pickleball").slug("pickleball").icon("🥒").description("Sân Pickleball mặt sân cao cấp trong nhà & ngoài trời").status("ACTIVE").deletedAt(false).build(),
                    Sport.builder().name("Tennis").slug("tennis").icon("🎾").description("Sân tennis mặt cứng và sân đất nện tiêu chuẩn").status("ACTIVE").deletedAt(false).build(),
                    Sport.builder().name("Bóng rổ").slug("bong-ro").icon("🏀").description("Sân bóng rổ sàn gỗ và sàn sơn acrylic chống trơn").status("ACTIVE").deletedAt(false).build(),
                    Sport.builder().name("Bóng chuyền").slug("bong-chuyen").icon("🏐").description("Sân bóng chuyền trong nhà & bãi cát").status("ACTIVE").deletedAt(false).build(),
                    Sport.builder().name("Bóng bàn").slug("bong-ban").icon("🏓").description("Bàn bóng bàn thi đấu đạt chuẩn quốc tế").status("ACTIVE").deletedAt(false).build()
            );
            sportRepository.saveAll(sports);
            log.info("Initialized {} sports successfully.", sports.size());
        }
    }

    private void initVenues() {
        if (venueRepository.count() == 0) {
            List<Venue> venues = List.of(
                    Venue.builder()
                            .name("LockPitch Sports Complex - Cầu Giấy")
                            .slug("lockpitch-cau-giay")
                            .description("Khu phức hợp thể thao hiện đại bậc nhất khu vực Cầu Giấy với đầy đủ tiện ích và bãi đỗ xe rộng rãi.")
                            .address("Số 1 Dịch Vọng Hậu, Phường Dịch Vọng Hậu, Quận Cầu Giấy, Hà Nội")
                            .province("Hà Nội")
                            .district("Cầu Giấy")
                            .ward("Dịch Vọng Hậu")
                            .latitude(21.028511)
                            .longitude(105.789230)
                            .phone("0988123456")
                            .email("caugiay@lockpitch.vn")
                            .openingTime(LocalTime.of(6, 0))
                            .closingTime(LocalTime.of(22, 0))
                            .avatarUrl("https://images.unsplash.com/photo-1529900748604-07564a03e7a6?w=600&q=80")
                            .amenities("Đèn LED chiếu sáng, Bãi đỗ xe ô tô, Phòng thay đồ, Nước uống miễn phí, Wifi tốc độ cao")
                            .status("ACTIVE")
                            .deletedAt(false)
                            .build(),

                    Venue.builder()
                            .name("LockPitch Arena - Mỹ Đình")
                            .slug("lockpitch-my-dinh")
                            .description("Tổ hợp sân Pickleball, Tennis và Sân bóng đá cao cấp chuẩn thi đấu tại Nam Từ Liêm.")
                            .address("Đường Lê Đức Thọ, Phường Mỹ Đình 1, Quận Nam Từ Liêm, Hà Nội")
                            .province("Hà Nội")
                            .district("Nam Từ Liêm")
                            .ward("Mỹ Đình 1")
                            .latitude(21.018241)
                            .longitude(105.766128)
                            .phone("0988654321")
                            .email("mydinh@lockpitch.vn")
                            .openingTime(LocalTime.of(6, 0))
                            .closingTime(LocalTime.of(22, 0))
                            .avatarUrl("https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=600&q=80")
                            .amenities("Đèn LED thi đấu, Căng tin thể thao, Trọng tài, Cho thuê dụng cụ, Tủ đồ thông minh")
                            .status("ACTIVE")
                            .deletedAt(false)
                            .build(),

                    Venue.builder()
                            .name("LockPitch Club - Thanh Xuân")
                            .slug("lockpitch-thanh-xuan")
                            .description("CLB thể thao đa năng với sân Cầu lông, Bóng bàn và Bóng rổ trong nhà chất lượng cao.")
                            .address("Số 182 Lương Thế Vinh, Phường Trung Văn, Quận Thanh Xuân, Hà Nội")
                            .province("Hà Nội")
                            .district("Thanh Xuân")
                            .ward("Trung Văn")
                            .latitude(20.998412)
                            .longitude(105.805214)
                            .phone("0912345678")
                            .email("thanhxuan@lockpitch.vn")
                            .openingTime(LocalTime.of(6, 0))
                            .closingTime(LocalTime.of(22, 0))
                            .avatarUrl("https://images.unsplash.com/photo-1626224583764-f87db24ac4ea?w=600&q=80")
                            .amenities("Sàn gỗ cao cấp, Điều hòa thông gió, Phòng tắm nóng lạnh, Huấn luyện viên")
                            .status("ACTIVE")
                            .deletedAt(false)
                            .build(),

                    Venue.builder()
                            .name("LockPitch Center - Đống Đa")
                            .slug("lockpitch-dong-da")
                            .description("Cơ sở thể thao trung tâm Đống Đa với cụm sân bóng đá cỏ nhân tạo và sân Pickleball có mái che.")
                            .address("Số 59 Hoàng Cầu, Phường Ô Chợ Dừa, Quận Đống Đa, Hà Nội")
                            .province("Hà Nội")
                            .district("Đống Đa")
                            .ward("Ô Chợ Dừa")
                            .latitude(21.018072)
                            .longitude(105.829949)
                            .phone("0934567890")
                            .email("dongda@lockpitch.vn")
                            .openingTime(LocalTime.of(6, 0))
                            .closingTime(LocalTime.of(22, 0))
                            .avatarUrl("https://images.unsplash.com/photo-1574629810360-7efbbe195018?w=600&q=80")
                            .amenities("Mái che mưa nắng, Bãi xe máy ô tô, Căng tin nước ngọt, Dịch vụ in áo")
                            .status("ACTIVE")
                            .deletedAt(false)
                            .build(),

                    Venue.builder()
                            .name("LockPitch Saigon - Quận 1")
                            .slug("lockpitch-saigon-q1")
                            .description("Sân thể thao hiện đại tại trung tâm TP. Hồ Chí Minh dành cho người đam mê thể thao.")
                            .address("Số 2 Nguyễn Thị Minh Khai, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh")
                            .province("TP. Hồ Chí Minh")
                            .district("Quận 1")
                            .ward("Bến Nghé")
                            .latitude(10.776889)
                            .longitude(106.700806)
                            .phone("0909123456")
                            .email("saigon@lockpitch.vn")
                            .openingTime(LocalTime.of(6, 0))
                            .closingTime(LocalTime.of(22, 0))
                            .avatarUrl("https://images.unsplash.com/photo-1543326727-cf6c39e8f84c?w=600&q=80")
                            .amenities("Phòng VIP, Thảm thi đấu chuẩn BWF, Trọng tài, Khóa học kỹ năng")
                            .status("ACTIVE")
                            .deletedAt(false)
                            .build()
            );
            venueRepository.saveAll(venues);
            log.info("Initialized {} venues successfully.", venues.size());
        }
    }

    private void initCourtTypesAndCourts() {
        List<Sport> sports = sportRepository.findAll();
        List<Venue> venues = venueRepository.findAll();
        if (sports.isEmpty() || venues.isEmpty()) return;

        // Ensure each Sport has Court Types (LoaiSan)
        for (Sport sport : sports) {
            List<LoaiSan> existingLoaiSan = loaiSanRepository.findBySportId(sport.getId());
            if (existingLoaiSan.isEmpty()) {
                List<LoaiSan> newLoaiSans = new ArrayList<>();
                switch (sport.getSlug()) {
                    case "bong-da" -> {
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân bóng đá 7 người").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân bóng đá 5 người").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                    }
                    case "cau-long" -> {
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân cầu lông thảm PVC").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân cầu lông VIP").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                    }
                    case "pickleball" -> {
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân Pickleball Ngoài trời").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân Pickleball Trong nhà Pro").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                    }
                    case "tennis" -> {
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân Tennis Mặt cứng").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                    }
                    case "bong-ro" -> {
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân Bóng rổ Sàn gỗ").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                    }
                    case "bong-chuyen" -> {
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân Bóng chuyền Tiêu chuẩn").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                    }
                    case "bong-ban" -> {
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Bàn Bóng bàn Thi đấu").sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                    }
                    default -> {
                        newLoaiSans.add(LoaiSan.builder().tenLoaiSan("Sân " + sport.getName()).sport(sport).trangThai("Hoạt động").deletedAt(false).build());
                    }
                }
                loaiSanRepository.saveAll(newLoaiSans);
            }
        }

        // Ensure Courts (SanBong) exist for each Sport at each Venue
        for (Sport sport : sports) {
            List<LoaiSan> loaiSans = loaiSanRepository.findBySportId(sport.getId());
            if (loaiSans.isEmpty()) continue;
            LoaiSan defaultLoaiSan = loaiSans.get(0);

            for (Venue venue : venues) {
                List<SanBong> existingSan = sanBongRepository.findByVenueIdAndSportId(venue.getId(), sport.getId());
                if (existingSan.isEmpty()) {
                    List<SanBong> courtsToCreate = new ArrayList<>();
                    for (int i = 1; i <= 2; i++) {
                        String courtName = sport.getName() + " " + i + " (" + venue.getDistrict() + ")";
                        SanBong court = SanBong.builder()
                                .tenSanBong(courtName)
                                .trangThai("Hoạt động")
                                .loaiSan(defaultLoaiSan)
                                .sport(sport)
                                .venue(venue)
                                .deletedAt(false)
                                .build();
                        courtsToCreate.add(court);
                    }
                    sanBongRepository.saveAll(courtsToCreate);
                }
            }
        }
    }

    private void initShiftsAndWeekDays() {
        // Init Ca (8 Shifts)
        if (caRepository.count() == 0) {
            List<Ca> shifts = List.of(
                    createCa("Ca 1 (06:00 - 07:30)", 6, 0, 7, 30),
                    createCa("Ca 2 (07:30 - 09:00)", 7, 30, 9, 0),
                    createCa("Ca 3 (09:00 - 10:30)", 9, 0, 10, 30),
                    createCa("Ca 4 (14:00 - 15:30)", 14, 0, 15, 30),
                    createCa("Ca 5 (15:30 - 17:00)", 15, 30, 17, 0),
                    createCa("Ca 6 (17:00 - 18:30)", 17, 0, 18, 30),
                    createCa("Ca 7 (18:30 - 20:00)", 18, 30, 20, 0),
                    createCa("Ca 8 (20:00 - 21:30)", 20, 0, 21, 30)
            );
            caRepository.saveAll(shifts);
        }

        // Init NgayTrongTuan
        List<String> days = List.of("Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "Chủ Nhật");
        for (String day : days) {
            NgayTrongTuan existing = ngayTrongTuanRepository.findNgayTrongTuanByThuTrongTuan(day);
            if (existing == null) {
                NgayTrongTuan ntt = new NgayTrongTuan();
                ntt.setThuTrongTuan(day);
                ntt.setDeletedAt(false);
                ngayTrongTuanRepository.save(ntt);
            }
        }
    }

    private Ca createCa(String name, int startH, int startM, int endH, int endM) {
        LocalDateTime now = LocalDateTime.now();
        LocalDateTime start = now.with(LocalTime.of(startH, startM));
        LocalDateTime end = now.with(LocalTime.of(endH, endM));
        return Ca.builder()
                .tenCa(name)
                .thoiGianBatDau(start)
                .thoiGianKetThuc(end)
                .trangThai("Hoạt động")
                .deletedAt(false)
                .build();
    }

    private void initSanCaSlots() {
        if (sanCaRepository.count() > 0) {
            log.info("SanCa slots already exist ({} records). Skipping slot generation.", sanCaRepository.count());
            return;
        }
        List<SanBong> allCourts = sanBongRepository.getAllJoinFetch();
        List<Ca> allCa = caRepository.getAllJoinFetch();
        List<NgayTrongTuan> allDays = ngayTrongTuanRepository.findAllActive();

        if (allCourts.isEmpty() || allCa.isEmpty() || allDays.isEmpty()) return;

        List<SanCa> sanCasToSave = new ArrayList<>();

        for (SanBong court : allCourts) {
            for (NgayTrongTuan day : allDays) {
                for (Ca ca : allCa) {
                    SanCa existing = sanCaRepository.getOneSanCaByAll(court.getId(), day.getId(), ca.getId());
                    if (existing == null) {
                        double price = 200000.0;
                        if (ca.getThoiGianBatDau() != null && ca.getThoiGianBatDau().getHour() >= 17) {
                            price = 300000.0; // Peak evening slot
                        }
                        if (day.getThuTrongTuan() != null && (day.getThuTrongTuan().equals("Thứ 7") || day.getThuTrongTuan().equals("Chủ Nhật"))) {
                            price += 50000.0; // Weekend price
                        }

                        SanCa sc = SanCa.builder()
                                .sanBong(court)
                                .ca(ca)
                                .ngayTrongTuan(day)
                                .gia(price)
                                .trangThai("Còn trống")
                                .deletedAt(false)
                                .build();
                        sanCasToSave.add(sc);
                    }
                }
            }
        }

        if (!sanCasToSave.isEmpty()) {
            sanCaRepository.saveAll(sanCasToSave);
            log.info("Generated {} SanCa slots for all sports, venues and days.", sanCasToSave.size());
        }
    }

    private void initDepositParam() {
        try {
            ThamSo existing = thamSoRepository.findByMaThamSo("TSTIEN_COC");
            if (existing == null) {
                ThamSo ts = ThamSo.builder()
                        .ma("TSTIEN_COC")
                        .ten("Tỷ lệ đặt cọc khi đặt sân")
                        .giaTri("30")
                        .typeGiaTri("%")
                        .moTa("Phần trăm tiền cọc bắt buộc qua VNPay")
                        .isActive(true)
                        .trangThai(true)
                        .deletedAt(false)
                        .build();
                thamSoRepository.save(ts);
            }

            ThamSo checkInParam = thamSoRepository.findByMaThamSo("TS_Gio_Check_In");
            if (checkInParam == null) {
                checkInParam = thamSoRepository.findByTenThamSo("TS_Gio_Check_In");
            }
            if (checkInParam == null) {
                ThamSo tsCheckIn = ThamSo.builder()
                        .ma("TS_Gio_Check_In")
                        .ten("TS_Gio_Check_In")
                        .giaTri("15")
                        .typeGiaTri("phút")
                        .moTa("Thời gian cho phép check-in trước giờ bắt đầu ca")
                        .isActive(true)
                        .trangThai(true)
                        .deletedAt(false)
                        .build();
                thamSoRepository.save(tsCheckIn);
            }
        } catch (Exception e) {
            log.warn("initDepositParam warning: {}", e.getMessage());
        }
    }
}
