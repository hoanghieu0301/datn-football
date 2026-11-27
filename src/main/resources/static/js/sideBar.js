$(document).ready(function () {
    loadSidebar();

    function loadSidebar() {
        $.ajax({
            url: `/api/auth/get-role`,
            type: 'GET',
            dataType: 'json',
            success: function (response) {
                if (response && (response.includes('ROLE_ADMIN') || response.includes('ROLE_MANAGER'))) {
                    checkSideBar();
                    logout(response);
                    return;
                }
                if (response && response.includes('ROLE_EMPLOYEE')) {
                    checkSideBar2();
                    logout(response);
                    return;
                }
                checkSideBar();
                logout(response);
            },
            error: () => {
                window.location.href = "/admin/logout";
            }
        });
    }

    function logout(listRole) {
        $("#logoutGC").click(() => {
            window.location.href = "/admin/logout";
        });
    }

    function checkSideBar() {
        const currentPath = window.location.pathname;
        const isActive = (path) => currentPath === path ? 'active' : '';

        const newUl = `
            <div class="sidebar-nav-list w-100">
                <!-- Group 1: Vận hành và đặt sân -->
                <div class="sidebar-group-header">
                    <span>Vận hành và đặt sân</span>
                    <i class="fe fe-chevron-up"></i>
                </div>
                <ul class="navbar-nav flex-fill w-100 mb-1">
                    <li class="nav-item ${isActive('/dashboard')}">
                        <a class="nav-link" href="/dashboard" title="Tổng quan">
                            <i class="fe fe-home"></i>
                            <span class="item-text">Tổng quan</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/thong-ke')}">
                        <a class="nav-link" href="/thong-ke" title="Thống kê">
                            <i class="fe fe-bar-chart-2"></i>
                            <span class="item-text">Thống kê</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/dat-lich-tai-quay')}">
                        <a class="nav-link" href="/dat-lich-tai-quay" title="Đặt lịch tại quầy">
                            <i class="fe fe-calendar"></i>
                            <span class="item-text">Đặt lịch tại quầy</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/list-san-ca')}">
                        <a class="nav-link" href="/list-san-ca" title="Quản lý sân ca">
                            <i class="fe fe-clock"></i>
                            <span class="item-text">Quản lý sân ca</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/dich-vu')}">
                        <a class="nav-link" href="/dich-vu" title="Quản lý dịch vụ">
                            <i class="fe fe-shopping-cart"></i>
                            <span class="item-text">Quản lý dịch vụ</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/web-hoa-don')}">
                        <a class="nav-link" href="/web-hoa-don" title="Quản lý hóa đơn">
                            <i class="fe fe-file-text"></i>
                            <span class="item-text">Quản lý hóa đơn</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/phieu-giam-gia')}">
                        <a class="nav-link" href="/phieu-giam-gia" title="Quản lý phiếu giảm giá">
                            <i class="fe fe-tag"></i>
                            <span class="item-text">Quản lý phiếu giảm giá</span>
                        </a>
                    </li>
                </ul>

                <!-- Group 2: Nhân sự và khách hàng -->
                <div class="sidebar-group-header">
                    <span>Nhân sự và khách hàng</span>
                    <i class="fe fe-chevron-up"></i>
                </div>
                <ul class="navbar-nav flex-fill w-100 mb-1">
                    <li class="nav-item ${isActive('/quan-ly-khach-hang')}">
                        <a class="nav-link" href="/quan-ly-khach-hang" title="Quản lý khách hàng">
                            <i class="fe fe-users"></i>
                            <span class="item-text">Quản lý khách hàng</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/quan-ly-nhan-vien')}">
                        <a class="nav-link" href="/quan-ly-nhan-vien" title="Quản lý nhân viên">
                            <i class="fe fe-user"></i>
                            <span class="item-text">Quản lý nhân viên</span>
                        </a>
                    </li>
                </ul>

                <!-- Group 3: Hệ thống và cơ sở -->
                <div class="sidebar-group-header">
                    <span>Hệ thống và cơ sở</span>
                    <i class="fe fe-chevron-up"></i>
                </div>
                <ul class="navbar-nav flex-fill w-100 mb-2">
                    <li class="nav-item ${isActive('/listSanBong')}">
                        <a class="nav-link" href="/listSanBong" title="Quản lý sân và giá">
                            <i class="fe fe-layers"></i>
                            <span class="item-text">Quản lý sân và giá</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/quan-ly-co-so')}">
                        <a class="nav-link" href="/quan-ly-co-so" title="Quản lý cơ sở">
                            <i class="fe fe-map-pin"></i>
                            <span class="item-text">Quản lý cơ sở</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/quan-ly-mon-the-thao')}">
                        <a class="nav-link" href="/quan-ly-mon-the-thao" title="Quản lý môn thể thao">
                            <i class="fe fe-award"></i>
                            <span class="item-text">Quản lý môn thể thao</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/listThamSo')}">
                        <a class="nav-link" href="/listThamSo" title="Quản lý tham số">
                            <i class="fe fe-sliders"></i>
                            <span class="item-text">Quản lý tham số </span>
                        </a>
                    </li>
                    <li class="nav-item mt-1">
                        <a class="nav-link text-danger" href="#" id="logoutGC" title="Đăng xuất">
                            <i class="fe fe-log-out text-danger"></i>
                            <span class="item-text font-weight-bold">Đăng xuất</span>
                        </a>
                    </li>
                </ul>
            </div>
        `;
        if ($("#sidebarMenuContainer").length) {
            $("#sidebarMenuContainer").html(newUl);
        } else {
            $(".w-100.d-flex").after(newUl);
        }
    }

    function checkSideBar2() {
        const currentPath = window.location.pathname;
        const isActive = (path) => currentPath === path ? 'active' : '';

        const newUl = `
            <div class="sidebar-nav-list w-100">
                <div class="sidebar-group-header">
                    <span>Chức năng nhân viên</span>
                    <i class="fe fe-chevron-up"></i>
                </div>
                <ul class="navbar-nav flex-fill w-100 mb-1">
                    <li class="nav-item ${isActive('/dashboard')}">
                        <a class="nav-link" href="/dashboard" title="Tổng quan">
                            <i class="fe fe-home"></i>
                            <span class="item-text">Tổng quan</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/dat-lich-tai-quay')}">
                        <a class="nav-link" href="/dat-lich-tai-quay" title="Đặt lịch tại quầy">
                            <i class="fe fe-calendar"></i>
                            <span class="item-text">Đặt lịch tại quầy</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/dich-vu')}">
                        <a class="nav-link" href="/dich-vu" title="Quản lý dịch vụ">
                            <i class="fe fe-shopping-cart"></i>
                            <span class="item-text">Quản lý dịch vụ</span>
                        </a>
                    </li>
                    <li class="nav-item ${isActive('/list-san-ca')}">
                        <a class="nav-link" href="/list-san-ca" title="Quản lý sân ca">
                            <i class="fe fe-clock"></i>
                            <span class="item-text">Quản lý sân ca</span>
                        </a>
                    </li>
                </ul>

                <div class="sidebar-group-header">
                    <span>Tài khoản</span>
                    <i class="fe fe-chevron-up"></i>
                </div>
                <ul class="navbar-nav flex-fill w-100 mb-2">
                    <li class="nav-item">
                        <a class="nav-link text-danger" href="#" id="logoutGC" title="Đăng xuất">
                            <i class="fe fe-log-out text-danger"></i>
                            <span class="item-text font-weight-bold">Đăng xuất</span>
                        </a>
                    </li>
                </ul>
            </div>
        `;
        if ($("#sidebarMenuContainer").length) {
            $("#sidebarMenuContainer").html(newUl);
        } else {
            $(".w-100.d-flex").after(newUl);
        }
    }

    $(window).on("load", function () {
        $("#preloader").fadeOut("slow", function () {
            $("body").css("visibility", "visible");
        });
    });
});