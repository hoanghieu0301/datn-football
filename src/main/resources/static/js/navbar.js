$(document).ready(function () {
    // Dynamic breadcrumb from document title or main page title
    const pageTitle = $('h2.page-title, h1, h2').first().text().trim() || document.title.replace('LockPitch', '').replace('-', '').trim();
    if (pageTitle) {
        $('#topbarCurrentPage').text(pageTitle);
    }

    // Get current staff info
    $.ajax({
        url: '/nhan-vien/get-nv',
        type: 'GET',
        dataType: 'json',
        success: (response) => {
            if (response && response.tenNhanVien) {
                const fullName = response.tenNhanVien.trim();
                $('#userDisplayName').text(fullName);
                
                // Generate initials for avatar (e.g. "Bùi Bá Thành" -> "BT")
                const parts = fullName.split(/\s+/);
                let initials = "NV";
                if (parts.length >= 2) {
                    initials = (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
                } else if (parts.length === 1 && parts[0].length >= 2) {
                    initials = parts[0].substring(0, 2).toUpperCase();
                }
                $('#userAvatarCircle').text(initials);

                // Backward compatibility for any elements expecting #navbarADMIN
                if ($('#navbarADMIN').length) {
                    $('#navbarADMIN').html(`
                        <li class="nav-item">
                            <span class="nav-link text-muted my-2">Xin chào <strong>${fullName}</strong>!</span>
                        </li>
                    `);
                }
            }
        },
        error: (xhr) => {
            // Silently fallback if not authenticated
        }
    });

    // Simple search filter in topbar
    $('#topbarSearchInput').on('keyup', function (e) {
        if (e.key === 'Enter') {
            const query = $(this).val().toLowerCase().trim();
            if (query) {
                // Find matching link in sidebar
                const matchingLink = $('.vertnav .nav-link').filter(function() {
                    return $(this).text().toLowerCase().includes(query);
                }).first();
                if (matchingLink.length) {
                    window.location.href = matchingLink.attr('href');
                }
            }
        }
    });
});