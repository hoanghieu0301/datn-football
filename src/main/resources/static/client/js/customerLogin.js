$(document).ready(function () {
    $('#confirm-password').hide();
    $('#userNameCustomer').hide();
    $('#customerName').hide();
    $('#phoneNumber').hide();
    $('#otp').hide();
    showFogotPass();

    function showFogotPass() {
        $('#forgotPass').off('click').on('click', () => {
            $('#passCustomer').hide();
            $('#checkboxForm').hide();
            $('#forgotPass').hide();
            $('#otp').hide();
            $('#phoneNumber').hide();
            $('#userNameCustomer').hide();
            $('#customerName').hide();
            $('#confirm-password').hide();
            $('#btnLogin').text('Gửi mã');
            $('#titleModal').text('Quên mật khẩu');
            $('#userEmailCustomer').attr('placeholder', 'Nhập email để nhận mã').show();
            removeError();
            removeForm();
        });
    }

    function removeError() {
        $('.is-invalid').removeClass('is-invalid');
        $('.invalid-feedback').remove();
    }

    function showErrorOnInput(inputSelector, errorId, errorMsg) {
        $(inputSelector).addClass('is-invalid');
        $('#' + errorId).remove();
        $(inputSelector).after(`<div id="${errorId}" class="invalid-feedback d-block text-danger small mt-1 font-weight-bold">${errorMsg}</div>`);
    }

    function removeForm() {
        $('#passCustomer').val('');
        $('#userEmailCustomer').val('');
        $('#userNameCustomer').val('');
        $('#confirm-password').val('');
        $('#remember-me').prop('checked', false);
        $('#otp').val('');
        $('#customerName').val('');
        $('#phoneNumber').val('');
    }

    function openModalDKSD() {
        $('#modalDKSD').off('click').on('click', (event) => {
            event.preventDefault();
            $('#terms-modal').modal('show');
            $('#dongDKSD').off('click').on('click', (event) => {
                event.preventDefault();
                $('#terms-modal').modal('hide');
            });
        });
    }

    window.switchToAuthMode = function (mode) {
        removeError();
        if (mode === 'register') {
            removeForm();
            $('#otp').hide();
            $('#userEmailCustomer').attr('placeholder', 'Nhập email').show();
            $('#passCustomer').show();
            $('#phoneNumber').show();
            $('#userNameCustomer').show();
            $('#confirm-password').show();
            $('#customerName').show();
            $('#titleModal').text('Đăng ký tài khoản');
            $('#changeSign').text('Đăng nhập');
            $('#textQuestion').text('Đã có tài khoản?');
            $('#forgotPass').hide();
            $('#btnLogin').text('Đăng ký');

            $('#checkboxForm').show().empty().append(`
                <div class="form-check small">
                    <input class="form-check-input" name="rememberme" type="checkbox" id="remember-me" checked>
                    <label class="form-check-label text-muted" for="remember-me">
                        Tôi đồng ý với <a href="#" id="modalDKSD" class="text-success font-weight-bold" style="text-decoration: underline">Điều khoản dịch vụ</a>
                    </label>
                </div>
            `);
            openModalDKSD();
        } else {
            removeForm();
            $('#otp').hide();
            $('#checkboxForm').hide().empty();
            $('#userEmailCustomer').attr('placeholder', 'Email / Tên đăng nhập').show();
            $('#passCustomer').show();
            $('#phoneNumber').hide();
            $('#userNameCustomer').hide();
            $('#confirm-password').hide();
            $('#customerName').hide();
            $('#titleModal').text('Đăng nhập');
            $('#changeSign').text('Đăng ký');
            $('#textQuestion').text('Chưa có tài khoản?');
            $('#forgotPass').show();
            $('#btnLogin').text('Đăng nhập');
        }
    };

    $('#changeSign').on('click', (event) => {
        event.preventDefault();
        const currentText = $('#changeSign').text().trim();
        if (currentText.includes('Đăng ký')) {
            window.switchToAuthMode('register');
        } else {
            window.switchToAuthMode('login');
        }
    });

    $('#btnLogin').on('click', (e) => {
        e.preventDefault();
        const mode = $('#btnLogin').text().trim();
        if (mode === 'Đăng nhập') {
            login();
        } else if (mode === 'Đăng ký') {
            register();
        } else if (mode === 'Gửi mã') {
            forgotPass();
        } else {
            confirmOtp();
        }
    });

    function confirmOtp() {
        removeError();
        let formData = {
            otp: $('#otp').val().trim(),
            email: $('#userEmailCustomer').val().trim()
        };
        if (formData.email === '') {
            showErrorOnInput('#userEmailCustomer', 'userEmailCustomerError', 'Vui lòng nhập email!');
            return;
        }
        var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailPattern.test(formData.email)) {
            showErrorOnInput('#userEmailCustomer', 'userEmailCustomerError', 'Email chưa đúng định dạng!');
            return;
        }
        if (formData.otp === '') {
            showErrorOnInput('#otp', 'otpError', 'Vui lòng nhập mã OTP!');
            return;
        }
        $.ajax({
            url: '/api/auth/check-otp',
            type: 'PUT',
            contentType: 'application/json',
            data: JSON.stringify(formData),
            success: function (response) {
                if (response === true) {
                    mess("Mật khẩu mới đã được gửi đến email của bạn!", "/khach-hang/trang-chu");
                } else {
                    showErrorOnInput('#otp', 'otpError', 'Mã OTP không đúng hoặc đã hết hạn!');
                }
            },
            error: function (error) {
                const msg = (error.responseJSON && error.responseJSON.message) ? error.responseJSON.message : 'Có lỗi xảy ra khi xác thực OTP.';
                messError(msg);
            }
        });
    }

    function forgotPass() {
        removeError();
        let email = $('#userEmailCustomer').val().trim();
        if (email === '') {
            showErrorOnInput('#userEmailCustomer', 'userEmailCustomerError', 'Vui lòng nhập email!');
            return;
        }
        var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailPattern.test(email)) {
            showErrorOnInput('#userEmailCustomer', 'userEmailCustomerError', 'Email chưa đúng định dạng!');
            return;
        }

        $('#btnLogin').text('Đang gửi');
        $.ajax({
            url: '/api/auth/otp?email=' + encodeURIComponent(email),
            type: 'GET',
            success: function (response) {
                if (response === true) {
                    $('#btnLogin').text('Xác nhận OTP');
                    $('#otp').show();
                    Swal.fire({
                        icon: 'success',
                        title: 'Đã gửi mã OTP!',
                        text: 'Vui lòng kiểm tra hòm thư email của bạn để lấy mã xác nhận.',
                        timer: 3000,
                        showConfirmButton: true
                    });
                }
            },
            error: function (error) {
                $('#btnLogin').text('Gửi mã');
                const msg = (error.responseJSON && error.responseJSON.message) ? error.responseJSON.message : 'Email không tồn tại trong hệ thống.';
                messError(msg);
            }
        });
    }

    function login() {
        removeError();
        let formData = {
            username: $('#userEmailCustomer').val().trim(),
            password: $('#passCustomer').val()
        };
        if (formData.username === '') {
            showErrorOnInput('#userEmailCustomer', 'userEmailCustomerError', 'Vui lòng nhập email hoặc tên đăng nhập!');
            return;
        }
        if (formData.password === '') {
            showErrorOnInput('#passCustomer', 'passCustomerError', 'Vui lòng nhập mật khẩu!');
            return;
        }

        $('#btnLogin').text('Đang đăng nhập');
        $.ajax({
            url: '/api/auth/sign-in',
            type: 'POST',
            contentType: 'application/json',
            data: JSON.stringify(formData),
            success: function (response) {
                $('#btnLogin').text('Đăng nhập');
                if (!response || response.response === null) {
                    Swal.fire({
                        title: `${response.message || 'Đăng nhập thất bại'}`,
                        icon: "error",
                        timer: 2500,
                        showConfirmButton: true
                    });
                    return;
                }
                let tokenJWT = response.response["token"];
                Cookies.set('authToken', tokenJWT, { path: '/', secure: false, sameSite: 'Lax' });
                $.ajaxSetup({
                    headers: {
                        'Authorization': 'Bearer ' + tokenJWT
                    }
                });
                removeForm();
                Swal.fire({
                    icon: 'success',
                    title: 'Đăng nhập thành công!',
                    timer: 1500,
                    showConfirmButton: false
                }).then(() => {
                    window.location.reload();
                });
            },
            error: function (response) {
                $('#btnLogin').text('Đăng nhập');
                showErrorOnInput('#userEmailCustomer', 'userEmailCustomerError', 'Tên đăng nhập hoặc mật khẩu không chính xác.');
                showErrorOnInput('#passCustomer', 'passCustomerError', 'Vui lòng kiểm tra lại mật khẩu.');
            }
        });
    }

    function register() {
        removeError();
        let name = $('#customerName').val().trim();
        let username = $('#userNameCustomer').val().trim();
        let email = $('#userEmailCustomer').val().trim();
        let password = $('#passCustomer').val();
        let confirm = $('#confirm-password').val();
        let phoneNumber = $('#phoneNumber').val().trim();
        let isChecked = $('#remember-me').length === 0 || $('#remember-me').is(':checked');

        if (name === '') {
            showErrorOnInput('#customerName', 'customerNameError', 'Vui lòng nhập họ và tên!');
            $('#customerName').focus();
            return;
        }

        if (username === '') {
            showErrorOnInput('#userNameCustomer', 'userNameCustomerError', 'Vui lòng nhập tên tài khoản!');
            $('#userNameCustomer').focus();
            return;
        }

        if (email === '') {
            showErrorOnInput('#userEmailCustomer', 'userEmailCustomerError', 'Vui lòng nhập địa chỉ email!');
            $('#userEmailCustomer').focus();
            return;
        }

        var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailPattern.test(email)) {
            showErrorOnInput('#userEmailCustomer', 'userEmailCustomerError', 'Email không đúng định dạng!');
            $('#userEmailCustomer').focus();
            return;
        }

        if (password === '') {
            showErrorOnInput('#passCustomer', 'passCustomerError', 'Vui lòng nhập mật khẩu!');
            $('#passCustomer').focus();
            return;
        }

        if (password.length < 6) {
            showErrorOnInput('#passCustomer', 'passCustomerError', 'Mật khẩu phải có độ dài tối thiểu từ 6 ký tự!');
            $('#passCustomer').focus();
            return;
        }

        if (confirm === '') {
            showErrorOnInput('#confirm-password', 'confirm-passwordError', 'Vui lòng nhập lại mật khẩu!');
            $('#confirm-password').focus();
            return;
        }

        if (password !== confirm) {
            showErrorOnInput('#confirm-password', 'confirm-passwordError', 'Mật khẩu xác nhận không trùng khớp!');
            $('#confirm-password').focus();
            return;
        }

        if (phoneNumber === '') {
            showErrorOnInput('#phoneNumber', 'phoneNumberError', 'Vui lòng nhập số điện thoại!');
            $('#phoneNumber').focus();
            return;
        }

        const regexSdt = /(84|0[3|5|7|8|9])+([0-9]{8})\b/g;
        if (!regexSdt.test(phoneNumber)) {
            showErrorOnInput('#phoneNumber', 'phoneNumberError', 'Số điện thoại không đúng định dạng (10 số, bắt đầu bằng 03, 05, 07, 08, 09)!');
            $('#phoneNumber').focus();
            return;
        }

        if (!isChecked) {
            Swal.fire({
                icon: 'warning',
                title: 'Chưa đồng ý điều khoản',
                text: 'Vui lòng tích chọn đồng ý với Điều khoản dịch vụ để hoàn tất đăng ký.',
                confirmButtonText: 'Đã hiểu'
            });
            return;
        }

        let formData = {
            name: name,
            username: username,
            email: email,
            password: password,
            phoneNumber: phoneNumber
        };

        $('#btnLogin').text('Đang xử lý');

        $.ajax({
            url: '/api/auth/sign-up',
            type: 'POST',
            contentType: 'application/json',
            data: JSON.stringify(formData),
            success: function (response) {
                $('#btnLogin').text('Đăng ký');
                Swal.fire({
                    icon: 'success',
                    title: 'Đăng ký thành công!',
                    text: 'Tài khoản của bạn đã được tạo. Bạn có thể đăng nhập ngay bây giờ.',
                    confirmButtonText: 'Đăng nhập ngay'
                }).then(() => {
                    // Switch to login tab
                    $('#changeSign').click();
                    $('#userEmailCustomer').val(username);
                    $('#passCustomer').val(password);
                });
            },
            error: function (response) {
                $('#btnLogin').text('Đăng ký');
                let errorMsg = 'Đăng ký không thành công. Vui lòng kiểm tra lại thông tin.';
                if (response.responseJSON && response.responseJSON.message) {
                    errorMsg = response.responseJSON.message;
                } else if (response.responseText) {
                    try {
                        const parsed = JSON.parse(response.responseText);
                        if (parsed.message) errorMsg = parsed.message;
                    } catch(e){}
                }
                Swal.fire({
                    icon: 'error',
                    title: 'Đăng ký thất bại',
                    text: errorMsg,
                    confirmButtonText: 'Thử lại'
                });
            }
        });
    }

    function mess(message, redirectLocation) {
        Swal.fire({
            title: message,
            icon: "success",
            timer: 2000,
            timerProgressBar: true,
            showConfirmButton: false
        }).then(() => {
            if (redirectLocation) {
                window.location.href = redirectLocation;
            }
        });
    }

    function messError(errorMessage) {
        Swal.fire({
            title: errorMessage,
            icon: "error",
            timer: 3000,
            timerProgressBar: true,
            showConfirmButton: true
        });
    }
});