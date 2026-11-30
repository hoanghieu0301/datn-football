$(document).ready(function () {

    // Toggle between Logged-in and Guest views cleanly
    function showLoggedIn(userName) {
        $('#customerAuthGuest').removeClass('d-flex').addClass('d-none').attr('style', 'display: none !important;');
        $('#customerAuthUser').removeClass('d-none').addClass('d-flex').attr('style', 'display: flex !important;');
        if (userName) {
            $('#userNameLabel').text(userName);
        }
        if ($('#navDatSan').length === 0) {
            let userNavLinks = `
                <li id="navDatSan" class="nav-item">
                    <a class="nav-link me-3 fw-medium" href="/khach-hang/dat-san">Đặt sân</a>
                </li>
                <li id="navLichSu" class="nav-item">
                    <a class="nav-link me-3 fw-medium" href="/history-book">Lịch sử đặt</a>
                </li>
            `;
            $("#noiquy").after(userNavLinks);
        }
    }

    function showGuest() {
        $('#customerAuthUser').removeClass('d-flex').addClass('d-none').attr('style', 'display: none !important;');
        $('#customerAuthGuest').removeClass('d-none').addClass('d-flex').attr('style', 'display: flex !important;');
        $('#navDatSan').remove();
        $('#navLichSu').remove();
    }

    // Toggle Tài khoản dropdown reliably (avoids double-Bootstrap conflict with plugins.js)
    $(document).on('click', '#userMenuLink', function (e) {
        e.preventDefault();
        e.stopPropagation();
        const menu = $('#userDropdownMenu');
        const isOpen = menu.hasClass('show');
        menu.toggleClass('show', !isOpen);
        $(this).attr('aria-expanded', String(!isOpen));
    });

    $(document).on('click', function (e) {
        if (!$(e.target).closest('#userDropdownWrapper').length) {
            $('#userDropdownMenu').removeClass('show');
            $('#userMenuLink').attr('aria-expanded', 'false');
        }
    });

    // Click handler for Login button
    $(document).on('click', '#btnHeaderLogin', function (e) {
        e.preventDefault();
        if (typeof window.switchToAuthMode === 'function') {
            window.switchToAuthMode('login');
        }
        $('#modallogin').modal('show');
    });

    // Click handler for Register button
    $(document).on('click', '#btnHeaderRegister', function (e) {
        e.preventDefault();
        if (typeof window.switchToAuthMode === 'function') {
            window.switchToAuthMode('register');
        }
        $('#modallogin').modal('show');
    });

    // Check auth cookie
    let tokenJWT = (typeof Cookies !== 'undefined') ? Cookies.get('authToken') : null;

    if (tokenJWT) {
        showLoggedIn();
        checkLogin();
    } else {
        showGuest();
    }

    function checkLogin() {
        $.ajax({
            url: '/customer/check-login',
            type: 'GET',
            dataType: 'json',
            success: (response) => {
                if (response === true) {
                    loadCustomerInfo();
                } else {
                    showGuest();
                }
            },
            error: () => {
                showGuest();
            }
        });
    }

    async function loadCustomerInfo() {
        try {
            const res = await fetch('/customer/get-customer');
            if (res.ok) {
                const data = await res.json();
                if (data && data.response && data.response.id) {
                    let ten = (!data.response["hoVaTen"] || data.response["hoVaTen"].trim() === "")
                        ? (data.response["email"] ? data.response["email"].split("@")[0] : "Khách hàng")
                        : data.response["hoVaTen"].split(" ").pop();
                    showLoggedIn(ten);
                    return;
                }
            }
            showGuest();
        } catch (e) {
            console.error('Error fetching customer info:', e);
            showGuest();
        }
    }

});