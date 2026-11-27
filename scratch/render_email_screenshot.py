import asyncio
from playwright.async_api import async_playwright

# Sample data mimicking the actual invoice HDQEQG2X4B
email_html = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Xác nhận đặt sân & Hóa đơn thanh toán - LockPitch</title>
</head>
<body style="margin: 0; padding: 0; background-color: #f4f6f8; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #333333; line-height: 1.5;">
    <table border="0" cellpadding="0" cellspacing="0" width="100%" style="table-layout: fixed; background-color: #f4f6f8; padding: 25px 10px;">
        <tr>
            <td align="center">
                <!-- Main Container -->
                <table border="0" cellpadding="0" cellspacing="0" width="100%" style="max-width: 650px; background-color: #ffffff; border: 1px solid #d1d5db; border-radius: 8px; overflow: hidden;">
                    
                    <!-- Header -->
                    <tr>
                        <td style="background-color: #1b4332; padding: 25px 30px; text-align: center; color: #ffffff;">
                            <div style="font-size: 24px; font-weight: 700; letter-spacing: 0.5px; margin-bottom: 4px;">
                                LockPitch
                            </div>
                            <div style="font-size: 13px; text-transform: uppercase; letter-spacing: 1px; color: #b7e4c7; margin-bottom: 12px;">
                                Hệ Thống Đặt Sân Thể Thao Trực Tuyến
                            </div>
                            <div style="display: inline-block; background-color: #2d6a4f; border: 1px solid #40916c; border-radius: 4px; padding: 5px 14px; font-size: 12px; font-weight: 600; color: #d8f3dc;">
                                XÁC NHẬN ĐÃ THANH TOÁN TIỀN CỌC QUA VNPAY
                            </div>
                        </td>
                    </tr>

                    <!-- Body Content -->
                    <tr>
                        <td style="padding: 25px 30px;">
                            
                            <!-- Greeting -->
                            <p style="margin: 0 0 10px 0; font-size: 15px; color: #111827;">
                                Kính chào <strong><span>Hiếu Hoàng</span></strong>,
                            </p>
                            <p style="margin: 0 0 20px 0; font-size: 14px; line-height: 1.6; color: #4b5563;">
                                Cảm ơn bạn đã lựa chọn sử dụng dịch vụ tại <strong>LockPitch</strong>. Giao dịch thanh toán tiền cọc của bạn đã được ghi nhận thành công trên hệ thống. Dưới đây là thông tin chi tiết hóa đơn đặt sân:
                            </p>

                            <!-- Invoice Info Table -->
                            <table border="0" cellpadding="6" cellspacing="0" width="100%" style="background-color: #f9fafb; border: 1px solid #e5e7eb; border-radius: 6px; margin-bottom: 20px; font-size: 13px;">
                                <tr>
                                    <td width="50%" style="padding: 8px 12px; border-bottom: 1px solid #f3f4f6; color: #6b7280;">
                                        Mã hóa đơn: <br>
                                        <strong style="font-size: 14px; color: #111827;">HDQEQG2X4B</strong>
                                    </td>
                                    <td width="50%" style="padding: 8px 12px; border-bottom: 1px solid #f3f4f6; color: #6b7280;">
                                        Thời gian đặt: <br>
                                        <strong style="font-size: 14px; color: #111827;">15/11/2026 22:09</strong>
                                    </td>
                                </tr>
                                <tr>
                                    <td width="50%" style="padding: 8px 12px; color: #6b7280;">
                                        Số điện thoại: <br>
                                        <strong style="font-size: 14px; color: #111827;">0977222334</strong>
                                    </td>
                                    <td width="50%" style="padding: 8px 12px; color: #6b7280;">
                                        Email nhận vé: <br>
                                        <strong style="font-size: 14px; color: #111827;">hoangxuanhieu0301@gmail.com</strong>
                                    </td>
                                </tr>
                            </table>

                            <!-- Table of Booked Courts -->
                            <div style="margin: 0 0 10px 0; font-size: 14px; font-weight: 700; color: #111827; text-transform: uppercase;">
                                Chi tiết dịch vụ đặt sân
                            </div>
                            
                            <table border="1" cellpadding="8" cellspacing="0" width="100%" style="border-collapse: collapse; border: 1px solid #d1d5db; font-size: 13px; margin-bottom: 20px;">
                                <thead>
                                    <tr style="background-color: #f3f4f6; color: #374151; font-weight: 600; text-align: left;">
                                        <th style="padding: 9px 8px; text-align: center; width: 35px; border: 1px solid #d1d5db;">STT</th>
                                        <th style="padding: 9px 10px; border: 1px solid #d1d5db;">Sân bóng</th>
                                        <th style="padding: 9px 10px; border: 1px solid #d1d5db;">Ngày đá</th>
                                        <th style="padding: 9px 10px; border: 1px solid #d1d5db;">Khung giờ</th>
                                        <th style="padding: 9px 10px; text-align: right; border: 1px solid #d1d5db;">Giá thuê</th>
                                        <th style="padding: 9px 10px; text-align: right; border: 1px solid #d1d5db;">Đã cọc</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr style="background-color: #ffffff;">
                                        <td style="padding: 10px 8px; text-align: center; color: #6b7280; border: 1px solid #d1d5db;">1</td>
                                        <td style="padding: 10px 10px; font-weight: 600; color: #111827; border: 1px solid #d1d5db;">
                                            <span>Sân Bóng Đá Mỹ Đình 1</span>
                                            <div style="font-size: 11px; color: #6b7280; font-weight: normal;">HDCTYUHU6Q</div>
                                        </td>
                                        <td style="padding: 10px 10px; color: #374151; border: 1px solid #d1d5db;">16/11/2026</td>
                                        <td style="padding: 10px 10px; color: #111827; font-weight: 500; border: 1px solid #d1d5db;">
                                            <span>12:00 - 13:00</span>
                                        </td>
                                        <td style="padding: 10px 10px; text-align: right; color: #111827; border: 1px solid #d1d5db;">200.000 đ</td>
                                        <td style="padding: 10px 10px; text-align: right; color: #166534; font-weight: 600; border: 1px solid #d1d5db;">100.000 đ</td>
                                    </tr>
                                    <tr style="background-color: #ffffff;">
                                        <td style="padding: 10px 8px; text-align: center; color: #6b7280; border: 1px solid #d1d5db;">2</td>
                                        <td style="padding: 10px 10px; font-weight: 600; color: #111827; border: 1px solid #d1d5db;">
                                            <span>Sân Bóng Đá Mỹ Đình 1</span>
                                            <div style="font-size: 11px; color: #6b7280; font-weight: normal;">HDCTL4PY9I</div>
                                        </td>
                                        <td style="padding: 10px 10px; color: #374151; border: 1px solid #d1d5db;">16/11/2026</td>
                                        <td style="padding: 10px 10px; color: #111827; font-weight: 500; border: 1px solid #d1d5db;">
                                            <span>11:00 - 12:00</span>
                                        </td>
                                        <td style="padding: 10px 10px; text-align: right; color: #111827; border: 1px solid #d1d5db;">350.000 đ</td>
                                        <td style="padding: 10px 10px; text-align: right; color: #166534; font-weight: 600; border: 1px solid #d1d5db;">175.000 đ</td>
                                    </tr>
                                </tbody>
                            </table>

                            <!-- Summary Box -->
                            <table border="0" cellpadding="6" cellspacing="0" width="100%" style="background-color: #f9fafb; border: 1px solid #d1d5db; border-radius: 6px; padding: 12px 16px; margin-bottom: 20px; font-size: 13px;">
                                <tr>
                                    <td style="padding: 5px 10px; color: #4b5563;">Tổng tiền thuê sân:</td>
                                    <td style="padding: 5px 10px; font-weight: 600; text-align: right; color: #111827;">550.000 đ</td>
                                </tr>
                                <tr>
                                    <td style="padding: 5px 10px; color: #166534; font-weight: 600;">Tiền cọc đã thanh toán (VNPay):</td>
                                    <td style="padding: 5px 10px; font-weight: 700; text-align: right; color: #166534;">275.000 đ</td>
                                </tr>
                                <tr style="border-top: 1px solid #e5e7eb;">
                                    <td style="padding: 8px 10px 4px 10px; color: #b91c1c; font-weight: 600;">Số tiền còn lại thanh toán tại sân:</td>
                                    <td style="padding: 8px 10px 4px 10px; font-size: 15px; font-weight: 700; text-align: right; color: #b91c1c;">275.000 đ</td>
                                </tr>
                            </table>

                            <!-- Important Notices (Clean, standard text without emojis) -->
                            <div style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-left: 3px solid #2563eb; padding: 12px 16px; border-radius: 4px; margin-bottom: 20px;">
                                <div style="font-weight: 700; font-size: 13px; color: #1e3a8a; margin-bottom: 6px;">
                                    Lưu ý khi đến nhận sân:
                                </div>
                                <ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.6; color: #334155;">
                                    <li>Vui lòng đến trước giờ thi đấu ít nhất <strong>10 - 15 phút</strong> để làm thủ tục nhận sân.</li>
                                    <li>Khi đến quầy lễ tân, xuất trình <strong>Mã hóa đơn</strong> hoặc <strong>Số điện thoại</strong> để nhân viên mở đèn & chuẩn bị sân.</li>
                                    <li>Số tiền còn lại sẽ được thanh toán trực tiếp tại quầy bằng tiền mặt hoặc chuyển khoản.</li>
                                </ul>
                            </div>

                            <p style="margin: 0; font-size: 13px; line-height: 1.5; color: #6b7280; text-align: center;">
                                Cần hỗ trợ hoặc có thắc mắc, vui lòng liên hệ Hotline: <strong style="color: #111827;">1900 6868</strong> (8:00 - 22:00 hàng ngày).
                            </p>
                        </td>
                    </tr>

                    <!-- Footer -->
                    <tr>
                        <td style="background-color: #f9fafb; border-top: 1px solid #e5e7eb; padding: 18px 30px; text-align: center; font-size: 12px; color: #6b7280;">
                            <div style="font-weight: 600; color: #374151; margin-bottom: 4px;">
                                LockPitch - Hệ Thống Đặt Sân Thể Thao Trực Tuyến
                            </div>
                            <div>
                                Đây là email tự động từ hệ thống. Quý khách vui lòng không trả lời thư này.
                            </div>
                        </td>
                    </tr>
                </table>
            </td>
        </tr>
    </table>
</body>
</html>
"""

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True)
        page = await browser.new_page(viewport={'width': 800, 'height': 1100})
        await page.set_content(email_html)
        await page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/email_invoice_new_clean.png", full_page=True)
        await browser.close()
        print("Saved email_invoice_new_clean.png")

asyncio.run(run())
