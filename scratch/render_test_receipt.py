from playwright.sync_api import sync_playwright
import re

html_content = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Biên lai chuyển tiền qua tài khoản - LockPitch</title>
</head>
<body style="margin: 0; padding: 30px 10px; background-color: #f1f3f5; font-family: Arial, Helvetica, sans-serif; color: #1f2937; line-height: 1.4;">

    <!-- Wrapper Table -->
    <table border="0" cellpadding="0" cellspacing="0" width="100%" style="table-layout: fixed;">
        <tr>
            <td align="center">
                <!-- White Paper Container (like standard bank receipt) -->
                <table border="0" cellpadding="0" cellspacing="0" width="100%" style="max-width: 680px; background-color: #ffffff; padding: 35px 35px 40px 35px; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.08), 0 2px 4px -1px rgba(0, 0, 0, 0.04); border: 1px solid #e2e8f0;">
                    <tr>
                        <td>
                            
                            <!-- Header: Logo Brand -->
                            <table border="0" cellpadding="0" cellspacing="0" width="100%">
                                <tr>
                                    <td align="left" style="padding-bottom: 12px;">
                                        <div style="font-size: 24px; font-weight: 800; color: #15803d; letter-spacing: -0.5px; font-family: 'Segoe UI', Arial, sans-serif;">
                                            Lock<span style="color: #22c55e;">Pitch</span>
                                        </div>
                                        <div style="font-size: 11px; text-transform: uppercase; letter-spacing: 0.5px; color: #6b7280; margin-top: 2px;">
                                            Hệ thống đặt sân &amp; thanh toán trực tuyến
                                        </div>
                                    </td>
                                </tr>
                            </table>

                            <!-- Green Horizontal Line Divider -->
                            <div style="border-top: 2px solid #2e7d32; margin-bottom: 22px;"></div>

                            <!-- Title -->
                            <div style="text-align: center; margin-bottom: 25px;">
                                <div style="font-size: 20px; font-weight: 700; color: #111827; margin-bottom: 4px;">
                                    Biên lai chuyển tiền qua tài khoản
                                </div>
                                <div style="font-size: 13px; color: #4b5563;">
                                    (Payment Receipt)
                                </div>
                            </div>

                            <!-- Main Table (Bordered Grid like Vietcombank Receipt) -->
                            <table border="1" cellpadding="0" cellspacing="0" width="100%" style="border-collapse: collapse; border: 1px solid #b0b0b0; font-size: 13px; width: 100%;">
                                
                                <!-- Ngày, giờ giao dịch -->
                                <tr>
                                    <td width="38%" style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Ngày, giờ giao dịch</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Trans. Date, Time</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827;">
                                        18:40 Thứ Tư 18/11/2026
                                    </td>
                                </tr>

                                <!-- Số lệnh giao dịch -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Số lệnh giao dịch</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Order Number</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827;">
                                        HD5JI60QVD
                                    </td>
                                </tr>

                                <!-- Tài khoản nguồn -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Tài khoản nguồn</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Debit Account</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827;">
                                        0977222334
                                    </td>
                                </tr>

                                <!-- Tên người chuyển tiền -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Tên người chuyển tiền</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Remitter's name</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827; text-transform: uppercase;">
                                        <strong>HOANG XUAN HIEU</strong>
                                    </td>
                                </tr>

                                <!-- Tài khoản người hưởng -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Tài khoản người hưởng</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Credit Account</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827;">
                                        LOCKPITCH_VNPAY
                                    </td>
                                </tr>

                                <!-- Tên người hưởng -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Tên người hưởng</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Beneficiary Name</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827;">
                                        HỆ THỐNG ĐẶT SÂN LOCKPITCH
                                    </td>
                                </tr>

                                <!-- Tên ngân hàng hưởng -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Tên ngân hàng hưởng</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Beneficiary Bank Name</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827;">
                                        Cổng thanh toán điện tử VNPay
                                    </td>
                                </tr>

                                <!-- Chi tiết ca sân & lịch thi đấu (Bảng danh sách ca sân) -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: top; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Chi tiết đặt sân</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Details of Reservation</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 10px; vertical-align: middle;">
                                        <table border="1" cellpadding="5" cellspacing="0" width="100%" style="border-collapse: collapse; border: 1px solid #d1d5db; font-size: 12px; width: 100%;">
                                            <thead>
                                                <tr style="background-color: #f9fafb; color: #374151; font-weight: 600;">
                                                    <th style="padding: 6px 4px; text-align: center; width: 28px; border: 1px solid #d1d5db;">STT</th>
                                                    <th style="padding: 6px 8px; text-align: left; border: 1px solid #d1d5db;">Sân bóng</th>
                                                    <th style="padding: 6px 6px; text-align: center; border: 1px solid #d1d5db;">Ngày đá</th>
                                                    <th style="padding: 6px 6px; text-align: center; border: 1px solid #d1d5db;">Khung giờ</th>
                                                    <th style="padding: 6px 8px; text-align: right; border: 1px solid #d1d5db;">Giá thuê</th>
                                                    <th style="padding: 6px 8px; text-align: right; border: 1px solid #d1d5db;">Tiền cọc</th>
                                                </tr>
                                            </thead>
                                            <tbody>
                                                <tr>
                                                    <td style="padding: 6px 4px; text-align: center; color: #4b5563; border: 1px solid #d1d5db;">1</td>
                                                    <td style="padding: 6px 8px; font-weight: 600; color: #111827; border: 1px solid #d1d5db;">Bóng đá 1 (Thanh Xuân)</td>
                                                    <td style="padding: 6px 6px; text-align: center; color: #374151; border: 1px solid #d1d5db;">19/11/2026</td>
                                                    <td style="padding: 6px 6px; text-align: center; color: #111827; font-weight: 500; border: 1px solid #d1d5db;">08:00 - 09:00</td>
                                                    <td style="padding: 6px 8px; text-align: right; color: #374151; border: 1px solid #d1d5db;">200,000 VND</td>
                                                    <td style="padding: 6px 8px; text-align: right; font-weight: 600; color: #15803d; border: 1px solid #d1d5db;">100,000 VND</td>
                                                </tr>
                                                <tr>
                                                    <td style="padding: 6px 4px; text-align: center; color: #4b5563; border: 1px solid #d1d5db;">2</td>
                                                    <td style="padding: 6px 8px; font-weight: 600; color: #111827; border: 1px solid #d1d5db;">Bóng đá 1 (Thanh Xuân)</td>
                                                    <td style="padding: 6px 6px; text-align: center; color: #374151; border: 1px solid #d1d5db;">19/11/2026</td>
                                                    <td style="padding: 6px 6px; text-align: center; color: #111827; font-weight: 500; border: 1px solid #d1d5db;">07:00 - 08:00</td>
                                                    <td style="padding: 6px 8px; text-align: right; color: #374151; border: 1px solid #d1d5db;">200,000 VND</td>
                                                    <td style="padding: 6px 8px; text-align: right; font-weight: 600; color: #15803d; border: 1px solid #d1d5db;">100,000 VND</td>
                                                </tr>
                                                <tr>
                                                    <td style="padding: 6px 4px; text-align: center; color: #4b5563; border: 1px solid #d1d5db;">3</td>
                                                    <td style="padding: 6px 8px; font-weight: 600; color: #111827; border: 1px solid #d1d5db;">Bóng đá 1 (Thanh Xuân)</td>
                                                    <td style="padding: 6px 6px; text-align: center; color: #374151; border: 1px solid #d1d5db;">19/11/2026</td>
                                                    <td style="padding: 6px 6px; text-align: center; color: #111827; font-weight: 500; border: 1px solid #d1d5db;">09:00 - 10:00</td>
                                                    <td style="padding: 6px 8px; text-align: right; color: #374151; border: 1px solid #d1d5db;">200,000 VND</td>
                                                    <td style="padding: 6px 8px; text-align: right; font-weight: 600; color: #15803d; border: 1px solid #d1d5db;">100,000 VND</td>
                                                </tr>
                                            </tbody>
                                        </table>
                                    </td>
                                </tr>

                                <!-- Số tiền -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Số tiền</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Amount</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827;">
                                        <strong style="font-size: 14.5px;">300,000 VND</strong>
                                    </td>
                                </tr>

                                <!-- Loại phí (Split into 2 subcells like Vietcombank Receipt) -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: top; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Loại phí</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Charge Code</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 0; vertical-align: top;">
                                        <table border="0" cellpadding="0" cellspacing="0" width="100%" style="border-collapse: collapse; width: 100%;">
                                            <tr>
                                                <td width="48%" style="padding: 8px 12px; vertical-align: top; border-right: 1px solid #b0b0b0;">
                                                    <div style="color: #111827;">Người chuyển trả</div>
                                                    <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Exclude</div>
                                                </td>
                                                <td width="52%" style="padding: 8px 12px; vertical-align: top; font-size: 12.5px; line-height: 1.5;">
                                                    <div>
                                                        <span style="color: #4b5563;">Tổng tiền thuê sân:</span><br>
                                                        <strong>600,000 VND</strong>
                                                    </div>
                                                    <div style="margin-top: 4px;">
                                                        <span style="color: #4b5563;">Tiền cọc đã trả:</span><br>
                                                        <strong style="color: #15803d;">300,000 VND</strong>
                                                    </div>
                                                    <div style="margin-top: 4px;">
                                                        <span style="color: #4b5563;">Số tiền còn lại tại sân:</span><br>
                                                        <strong style="color: #b91c1c;">300,000 VND</strong>
                                                    </div>
                                                </td>
                                            </tr>
                                        </table>
                                    </td>
                                </tr>

                                <!-- Nội dung chuyển tiền -->
                                <tr>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; background-color: #ffffff;">
                                        <div style="font-weight: 600; color: #111827;">Nội dung chuyển tiền</div>
                                        <div style="font-size: 11.5px; font-style: italic; color: #4b5563;">Details of Payment</div>
                                    </td>
                                    <td style="border: 1px solid #b0b0b0; padding: 8px 12px; vertical-align: middle; color: #111827; text-transform: uppercase;">
                                        HOANG XUAN HIEU chuyen tien coc dat san HD5JI60QVD
                                    </td>
                                </tr>
                            </table>

                            <!-- Thank you message -->
                            <div style="text-align: center; margin-top: 25px; margin-bottom: 22px;">
                                <div style="font-size: 13.5px; font-weight: 600; color: #111827;">
                                    Cám ơn Quý khách đã sử dụng dịch vụ của LockPitch!
                                </div>
                                <div style="font-size: 12px; font-style: italic; color: #4b5563; margin-top: 2px;">
                                    Thank you for banking with LockPitch!
                                </div>
                            </div>

                            <!-- Receipt Notes (like Vietcombank notice in Image 1) -->
                            <div style="font-size: 12px; line-height: 1.55; color: #374151; margin-bottom: 18px;">
                                <p style="margin: 0 0 10px 0; text-align: justify;">
                                    <em>Lưu ý:</em> Biên lai chuyển tiền này không thay cho các cam kết pháp lý khác, đây là chứng từ xác nhận khách hàng đã hoàn tất thanh toán tiền cọc giữ sân qua cổng thanh toán VNPay và đặt chỗ thành công trên hệ thống LockPitch.<br>
                                    <span style="font-style: italic; color: #6b7280;">This confirmation is not LockPitch's commitment regarding customer's obligation with third party.</span>
                                </p>

                                <p style="margin: 0 0 6px 0; font-weight: 600; color: #111827;">
                                    Để đảm bảo thuận tiện khi nhận sân thi đấu, Quý khách thực hiện theo đúng hướng dẫn sau:
                                </p>
                                <div style="margin: 0 0 4px 0; padding-left: 8px;">- Bước 1: Quý khách vui lòng đến trước giờ thi đấu ít nhất 10 - 15 phút.</div>
                                <div style="margin: 0 0 4px 0; padding-left: 8px;">- Bước 2: Xuất trình Số lệnh giao dịch (Mã hóa đơn) hoặc Số điện thoại tại quầy lễ tân để làm thủ tục nhận sân.</div>
                                <div style="margin: 0 0 8px 0; padding-left: 8px;">- Bước 3: Hoàn tất thanh toán số tiền còn lại tại quầy (bằng tiền mặt hoặc chuyển khoản) và nhận sân thi đấu.</div>
                                <div style="font-style: italic; color: #6b7280; margin-bottom: 12px;">
                                    To ensure safety and timely arrangement, please follow check-in instructions. Information is updated regularly on LockPitch portal.
                                </div>
                            </div>

                            <!-- Footer Support Hotline -->
                            <div style="border-top: 1px dashed #cbd5e1; padding-top: 14px; text-align: center; font-size: 11.5px; color: #6b7280;">
                                Cần hỗ trợ, vui lòng liên hệ Hotline: <strong style="color: #111827;">1900 6868</strong> | Email: <strong style="color: #111827;">support@lockpitch.vn</strong> (08:00 - 22:00 hàng ngày).
                            </div>

                        </td>
                    </tr>
                </table>
            </td>
        </tr>
    </table>
</body>
</html>"""

with open("scratch/rendered_receipt.html", "w", encoding="utf-8") as f:
    f.write(html_content)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, channel="chrome")
    page = browser.new_page(viewport={"width": 900, "height": 1300})
    import os
    abs_path = os.path.abspath("scratch/rendered_receipt.html")
    page.goto(f"file:///{abs_path}")
    page.wait_for_timeout(1000)
    page.screenshot(path="C:/Users/hoang/.gemini/antigravity/brain/d02250d8-a4de-4b66-839e-f2f984144444/receipt_email_vcb_style.png", full_page=True)
    browser.close()
    print("Screenshot saved to receipt_email_vcb_style.png")
