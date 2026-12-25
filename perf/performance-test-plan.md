# Performance Test Plan: Linea (LQ-85)

> **Trạng thái:** 7 tiêu chí ở §3 đã được Thong duyệt 24/12/2026 (D63). Đã đo 25/12/2026: [báo cáo](performance-report.md).
> **Nguồn gộp:** ISTQB CT-PT Syllabus 2018 (**PT**, kèm số trang) · sách *Full Stack Testing* chương 8 (**FST**) · tài liệu Google, k6, W3C (link cuối file) · code thật của Linea.
> **Nhãn:** **[QƯ]** = quy ước của dự án, không phải chuẩn ngành.

## 1. Khung chung trong 1 bảng

| Câu hỏi | Trả lời cho Linea | Nguồn |
|---|---|---|
| Đo để làm gì? | Tìm vấn đề lớn và có số gốc (baseline) để so sau khi sửa | PT tr. 34 |
| Đo ở đâu? | Cả hai tầng: trang web và API. API nhanh chưa chắc trang đã nhanh, vì trình duyệt còn phải tải ảnh và chạy JavaScript | FST ch. 8 |
| Đo bằng gì? | Lighthouse cho trang web, k6 cho API | §6 |
| Loại test? | **Load testing thu nhỏ**, thường gọi là smoke | PT tr. 12 |
| Khi nào tin được số? | Khi qua đủ 5 điều kiện hợp lệ ở §4 | PT tr. 11, thử nghiệm k6 |
| Không trả lời được gì? | Production chịu bao nhiêu khách | PT tr. 48 |

## 2. Chọn luồng theo rủi ro e-commerce

| Lớp | Luồng | Rủi ro với shop | Lúc nào |
|---|---|---|---|
| 1 | Trang chủ → danh sách → chi tiết sản phẩm | Trang chậm, khách bỏ đi trước khi mua | **Làm ngay (LQ-85)** |
| 2 | Nhiều người dùng lượt cuối của một voucher cùng lúc; nhiều người mua món cuối cùng | Sai tiền, sai kho | Để sau, việc riêng. Chấm theo **đúng/sai**, không theo tốc độ |
| 3 | Tìm kiếm, giỏ hàng, checkout có tải | Đơn hàng chậm hoặc lỗi lúc đông khách | Để sau, cần tài khoản test và cách khôi phục dữ liệu |
| 4 | Stress (quá tải), spike (tăng đột ngột), endurance (chạy lâu) | Sập khi có sale lớn | Khi có máy chủ riêng |

**Lớp 2, đọc từ code (chưa tái hiện, chưa phải bug):**
- **Kho:** database có luật chặn tồn kho âm, nên khó bán quá số lượng. Cần xem người đến sau nhận thông báo gì.
- **Voucher:** API kiểm tra số lượt trước rồi mới cộng, không thấy khoá ở giữa. Hai đơn cùng lúc có thể cùng dùng lượt cuối.

## 3. Tiêu chí đạt (đã duyệt, D63)

| # | Đo gì | Đạt khi | Điều kiện đo | Nguồn của mốc |
|---|---|---|---|---|
| 1 | LCP: nội dung lớn nhất hiện ra | ≤ 2,5 giây | Lighthouse mobile, 5 lần/trang, lấy median | Google |
| 2 | CLS: bố cục bị nhảy | ≤ 0,1 | như trên | Google |
| 3 | TBT: trang bị "đơ" khi tải | ≤ 200 ms | như trên | Google |
| 4 | Điểm Accessibility | ≥ 90/100 | như trên | [QƯ] |
| 5 | p95 của `GET /api/products?limit=24` | < 500 ms | 10 người dùng ảo, nghỉ 1 giây giữa 2 lần gọi, 3 lượt, **cả 3 đều đạt** | [QƯ], Test Plan §5.2.5 |
| 6 | Request hỏng | < 1% | Hỏng = không phải HTTP 200, **hoặc** 200 mà danh sách rỗng | [QƯ] |
| 7 | Thêm vào giỏ chỉ bằng bàn phím | Làm được | Thử tay: luôn thấy đang đứng ở đâu, không bị kẹt, thứ tự Tab hợp lý | WCAG 2.2 |

- **3 trang của dòng 1–4:** `/`, `/danh-muc/cua-hang`, `/san-pham/lac-tay-bac-dinh-da-060275`.
- Mốc của Google vốn dành cho người dùng thật. Dùng cho Lighthouse trên máy local là [QƯ].
- **Không đổi mốc sau khi thấy số.** Không đạt thì ghi bug.

**4 từ cần nhớ**
- **p95:** 95% request nhanh hơn số này. Không dùng trung bình, vì vài request rất chậm sẽ bị che mất.
- **Think time:** thời gian khách dừng lại xem, trước khi bấm tiếp.
- **Throughput:** số request hệ thống xử lý mỗi giây.
- **Steady state:** lúc đủ 10 người dùng và tải đã ổn định. Chỉ chấm điểm đoạn này.

## 4. Kiểm tra số có tin được không, trước khi xem đạt hay không

Lý do: khi nghiên cứu, k6 được thử với một server giả đã tắt, và dòng p95 **vẫn báo xanh** với giá trị 0.

| | Điều kiện | Nếu sai |
|---|---|---|
| A | Ảnh chụp trong báo cáo Lighthouse có sản phẩm thật | Bỏ lượt, sửa môi trường |
| B | Mỗi lượt k6 có trên 400 request ở steady state [QƯ] | Server tắt, script sai, hoặc API quá chậm |
| C | CPU của máy không quá 80% | Tắt bớt app, chạy lại |
| D | p95 của 3 lượt lệch nhau không quá 20% (so với median), hoặc không quá 20 ms [QƯ] | Ghi "chưa ổn định", tìm nguyên nhân |
| E | Ghi lại mọi lỗi accessibility, kể cả khi điểm ≥ 90 | Bổ sung vào báo cáo |

Lượt không hợp lệ thì chạy lại và **ghi lý do**, không âm thầm xoá.

## 5. Thiết kế tải cho k6

**Một khách làm gì** (operational profile): khách vãng lai mở danh sách sản phẩm (tối đa 24 món một trang, hiện `linea_test` có 8 món đang bán), xem khoảng 1 giây, rồi đổi cách sắp xếp.

**Bao nhiêu khách, bao lâu** (load profile): khởi động 10 giây để lên đủ 10 người (không chấm) → steady state 60 giây (chấm) → lặp lại 3 lượt.

**Ước tính throughput** (PT tr. 44): số người dùng ÷ (thời gian xử lý + think time). Nếu API trả lời trong 0,1 giây: 10 ÷ (0,1 + 1) ≈ **9 request/giây**, tức khoảng 540 request mỗi lượt.

**4 kiểu sắp xếp xoay vòng:** nổi bật (không gửi `sort`), `newest`, `price_asc`, `price_desc`. Gọi mãi một địa chỉ thì dữ liệu nằm sẵn trong bộ nhớ đệm, số sẽ đẹp giả (PT tr. 47).

## 6. Tool

Theo tiêu chí chọn tool ở PT tr. 56–57.

| | Lighthouse (chạy qua Lighthouse CI) | k6 |
|---|---|---|
| Hợp với | Trang web trong Chrome | REST API |
| Ưu điểm | Tự chạy 5 lần, tự tìm lượt median, đo cả accessibility | Script JavaScript ngắn, tự chấm theo mốc |
| Nhược điểm | Mạng chậm là mô phỏng, chỉ bắt được một phần lỗi accessibility | Không đo giao diện và CPU |
| Bù lại bằng | Dòng 7 thử tay | Lighthouse và Activity Monitor |
| Dễ sai | Mặc định chạy 3 lần và lấy số dễ đạt nhất, phải đặt lại 5 lần và median | `check` chỉ ghi nhận, `threshold` mới quyết định đạt hay không |

## 7. Học và làm: 5 bước

| Bước | Đọc | Làm trên Linea | Đầu ra |
|---|---|---|---|
| 1. Lập kế hoạch (xong) | PT tr. 33–37 | Duyệt §3 | D63 |
| 2. Thiết kế tải | PT tr. 40–45 | Hiểu §5 | Load profile |
| 3. Chuẩn bị | PT tr. 45–49 | Cài tool, build app, kiểm dữ liệu, chạy thử 1 người dùng | Môi trường sẵn sàng, script |
| 4. Chạy | PT tr. 50–51 | k6 × 3 lượt, Lighthouse 3 trang × 5 lần, **không chạy cùng lúc**; thử bàn phím | Số liệu thô |
| 5. Phân tích, báo cáo | PT tr. 51–54 | Đọc theo thứ tự: hợp lệ (§4) → lỗi → p95 → max | Báo cáo 1 trang, bug nếu có |

**Vì sao luôn xem thêm max?** Trong lần thử với server giả bị treo 5 giây, p95 vẫn chỉ 23 ms, chỉ có max (4,3 giây) cho thấy sự cố.

**Báo cáo 1 trang gồm 5 phần** (rút gọn từ PT tr. 53–54): kết luận · bảng kết quả so với §3 · môi trường và phiên bản · vấn đề kèm bằng chứng · giới hạn và đề xuất.

## 8. Rủi ro đã thấy khi đọc code (static testing, PT tr. 13)

Đây là **dự đoán**, chỉ thành bug khi đo thật và Thong xác nhận.

| Rủi ro | Dấu hiệu | Dòng KPI |
|---|---|---|
| Trang chủ hiện chậm trên mobile | Ảnh hero 2,8 MB. Ở tốc độ mạng Lighthouse giả lập (1,6 Mbps), riêng ảnh này cần khoảng 14 giây để tải | 1 |
| Mọi trang tải nặng | Toàn bộ JavaScript nằm trong 1 file khoảng 2 MB | 1, 3 |
| API chậm dần khi shop lớn lên | Mỗi lần xem danh sách, API lấy hết ảnh và mọi điểm đánh giá của từng sản phẩm | 5 (dữ liệu ít nên có thể **chưa lộ ra**) |

## 9. Môi trường và giới hạn

- **Frontend:** bản build mới nhất, mở ở cổng 8080 (API chỉ cho phép cổng này). Không đo `npm run dev`.
- **Database:** `linea_test` trên máy. **Cấm chạy vào Neon.**
- **Backend** chạy chế độ development và ghi log từng câu SQL, nên có thể chậm hơn thật.
- **k6, app và database chung một máy**, giành CPU của nhau.
- **Dữ liệu ít:** 8 sản phẩm đang bán (SQL 25/12), chưa đầy một trang 24 món. Không thêm sản phẩm giả để khỏi ảnh hưởng Run #9, nên KPI 5 chỉ đúng cho lượng dữ liệu này.
- **Không có mạng thật.** Báo cáo ghi "10 người dùng ảo, khoảng 9 request/giây", không ghi "hệ thống chịu được 10 khách".
- **INP** (độ trễ khi bấm) không đo được bằng cách này, ghi "chưa đo".

## 10. Câu hỏi phỏng vấn

**"Hệ thống chịu được 500 user" có phải là một yêu cầu performance tốt không?**
Chưa. Thiếu 3 thứ: mỗi user làm gì và nhanh cỡ nào, thời gian phản hồi tối đa là bao nhiêu, và đo trong môi trường nào. PT tr. 44 có ví dụ: cùng 500 user nhưng tải có thể chênh nhau 60 lần.

---
**Nguồn:** ISTQB CT-PT Syllabus, Version 2018, © ISTQB · Gayathri Mohan, *Full Stack Testing*, ch. 8 · [Core Web Vitals](https://web.dev/articles/vitals) · [TBT](https://web.dev/articles/tbt) · [Lighthouse: độ dao động](https://github.com/GoogleChrome/lighthouse/blob/main/docs/variability.md) · [Lighthouse: mạng giả lập](https://github.com/GoogleChrome/lighthouse/blob/main/docs/throttling.md) · [k6: checks](https://grafana.com/docs/k6/latest/using-k6/checks/) · [k6: ngưỡng CPU](https://grafana.com/docs/k6/latest/testing-guides/running-large-tests/) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
