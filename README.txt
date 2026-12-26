AMC PROPERTY SEARCH - WEB APP

Nội dung:
- index.html: ứng dụng web responsive, có thể mở bằng trình duyệt để xem thử.
- manifest.webmanifest, service-worker.js, icon.svg: hỗ trợ cài như ứng dụng PWA khi được host bằng HTTPS.
- Dữ liệu được nhúng từ sheet Data của Excel AMC, gồm 543 bản ghi.
- Không đưa Mã KH hoặc Column1 vào ứng dụng.
- Bộ lọc liên kết: Tỉnh/Thành phố -> Miền -> Sale -> Quận/Huyện.
- Tìm kiếm theo khách hàng, số thửa, địa bàn; lọc diện tích và giá.
- Đánh dấu yêu thích, xem tab yêu thích; xuất CSV.
- Chia sẻ link riêng của từng tài sản (sau khi deploy).

YÊU CẦU TRƯỚC KHI PHÁT HÀNH:
Dữ liệu có tên khách hàng và mô tả thửa đất. Người có link có thể xem toàn bộ dữ liệu. Chỉ phát hành nếu AMC đã phê duyệt việc chia sẻ dữ liệu theo cách này.
YÊU THÍCH: lưu trong localStorage của trình duyệt/thiết bị hiện tại; không đồng bộ giữa thiết bị hoặc người dùng.

CÁCH ĐƯA LÊN WEB:
1. Tải giải nén thư mục.
2. Đưa toàn bộ nội dung thư mục lên static hosting hỗ trợ HTTPS (ví dụ website/hosting nội bộ hoặc static host được AMC phê duyệt).
3. Đặt index.html ở thư mục gốc của site; giữ nguyên các file manifest, service-worker.js, icon.svg.
4. Sau khi host, gửi URL cho Sale. PWA cài đặt được khi dùng HTTPS.
5. Để cập nhật Excel, tạo lại bản app từ workbook mới rồi triển khai lại thư mục.

Ghi chú:
- Đây là bản frontend tĩnh, không có backend, đăng nhập hoặc nhật ký truy cập.
- Chưa có đồng bộ favorites giữa thiết bị.
- Không thể tự xuất bản lên Internet nếu chưa có tài khoản/hosting và phê duyệt của AMC.
