# Domain reference · E-commerce (Linea Jewelry)

> **Dùng cho:** skill `testcase-design-from-ac` (bước Inputs + Edge-case sweep) và error guessing (đoán lỗi).
> **Nguồn:** [Compass §3](TESTING-COMPASS.md) (bản đồ rủi ro), bug thật LQ-25..52 (Jira), code app đọc ngày 14/12 (chỉ để tìm rủi ro, **không** dùng làm kết quả mong đợi, xem CLAUDE.md rule 5).
> **Cập nhật:** mỗi khi có bug mới thuộc một mẫu lỗi chưa có trong file này. Lần cuối: 14/12/2026.

## 1. 5 rủi ro kinh doanh lớn nhất

| # | Rủi ro | Mất gì | Module | Bằng chứng |
|---|---|---|---|---|
| 1 | Tính sai tiền: tạm tính, phí ship, giảm giá, tổng | Tiền, khiếu nại | M6, M8 | LQ-51; FE và BE tính giảm giá khác nhau (đọc code 12/12) |
| 2 | Bán quá tồn kho, kho lệch DB | Đơn không giao được | M5, M6, M11 | LQ-36, LQ-38 |
| 3 | Lộ hoặc lẫn dữ liệu giữa người dùng | Riêng tư, uy tín | M1, M5, M2 | LQ-27, LQ-30, LQ-36 |
| 4 | Dữ liệu sai được lưu (không validate, không trim) | Giao hàng hỏng, báo cáo sai | M6 | LQ-46, LQ-47, LQ-48 |
| 5 | Xoá/sửa dữ liệu gốc làm hỏng giỏ và đơn cũ | Lịch sử đơn sai | M3, M6 | LQ-50 |

## 2. Danh sách đoán lỗi (error guessing)
1. **FE và BE tính khác nhau** (giá, giảm giá, phí ship). Luôn so màn hình với DB.
2. **BE tin số liệu client gửi lên** (ví dụ `shippingFee`). Kiểm bằng API, không chỉ UI.
3. **Kiểm ở UI nhưng không kiểm ở BE** (hoặc ngược lại): ô bị chặn ở FE vẫn qua được bằng API.
4. **Không trim, chấp nhận toàn dấu cách** (LQ-47, LQ-48).
5. **Thông báo lỗi tiếng Anh/kỹ thuật** lọt ra giao diện tiếng Việt (LQ-47 "Validation failed").
6. **Trạng thái mặc định sai** khi tải trang (LQ-52).
7. **Nhãn sai nghĩa** ("Tạm tính" hiện tổng, LQ-51).
8. **Gộp giỏ khi đăng nhập** nhân đôi số lượng (LQ-38).
9. **Tìm kiếm / lọc chỉ chạy trên trang đang xem** của danh sách có phân trang (Admin Mã giảm giá, 14/12). Luôn thử tìm một mục nằm ở **trang cuối**.

## 3. Edge case đặc thù e-commerce (bổ sung cho 9 nhóm sweep của skill)

| Nhóm sweep | Edge case | Đã gặp |
|---|---|---|
| `edge-stale` | Giá, kho, voucher đổi giữa lúc mở checkout và lúc bấm đặt | LQ-49 (giá sale) |
| `edge-ref` | Xoá/ẩn biến thể, sản phẩm, voucher đang có trong giỏ hoặc đơn | LQ-50 |
| `edge-concurrency` | 2 người lấy món cuối / lượt voucher cuối cùng lúc | chưa test |
| `edge-session` | Khách vãng lai vs thành viên được luật khác nhau | M6 |
| `edge-consistency` | Cùng một số tiền ở giỏ, checkout, email, chi tiết đơn, DB | LQ-51 |
| `edge-time` | Hết hạn đúng lúc đặt; DB lưu UTC, người dùng ở UTC+7 | M6 (lọc SQL) |

## 4. Rủi ro riêng M8 Voucher (gợi ý từ code 14/12, cần PO chốt)
Mô hình: 3 loại `PERCENTAGE`, `FIXED_AMOUNT`, `FREE_SHIPPING`; điều kiện: `isActive`, `validFrom`/`validTo`, `minOrderValue`, `maxDiscount`, `usageLimit`, `usageLimitPerUser`, phạm vi danh mục/sản phẩm.

| # | Điều cần kiểm | Vì sao nghi |
|---|---|---|
| V1 | Giảm % có bị chặn bởi "giảm tối đa" ở **cả** màn hình **và** đơn đã lưu? | FE chặn, BE `createOrder` không chặn |
| V2 | Giảm cố định lớn hơn tiền hàng → tổng âm? | FE đưa về 0, BE trừ thẳng |
| V3 | Voucher chỉ cho 1 danh mục/sản phẩm có bị áp cho món khác? | BE không đọc phạm vi |
| V4 | Giới hạn mỗi người với khách vãng lai | BE bỏ qua khi không đăng nhập |
| V5 | Lượt dùng cuối cùng, 2 đơn cùng lúc | Đếm `usedCount` không khoá |
| V6 | Hết hạn đúng biên `validTo`, giờ UTC vs giờ VN | So sánh thời gian UTC |
| V7 | Mã gõ chữ thường / có dấu cách | Tìm mã khớp chính xác |
| V8 | Huỷ đơn có trả lại lượt voucher? | Code có rollback, cần xác nhận |
| V9 | Admin xoá voucher đã dùng | Đơn cũ có thể mất liên kết (giống LQ-50) |
| V10 | Giảm % đặt trên 100 | Validation chỉ chặn số âm |

## 5. Máy trạng thái liên quan
Xem [Compass §3](TESTING-COMPASS.md) (Order, Payment, Product, Return, GRN). Voucher không có state riêng, chỉ có cờ `isActive` + khoảng ngày.
