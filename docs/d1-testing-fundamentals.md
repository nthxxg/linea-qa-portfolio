# D1 — Nền tảng kiểm thử áp vào Linea (LQ-13)

> **Nguồn:** ISTQB CTFL v4.0.1 (§1.2.3, §1.3, §1.4.1, §5.1.3) · *Full Stack Testing* (Gayathri Mohan, Ch12 *First Principles*) · Bài giảng 02 *Software Testing Life Cycle*.
> **Dữ liệu thực tế:** repo app `nthxxg/linea-accessorize-jewelry` tại commit `62ae8c5`, lấy ngày 02/12/2026.
> **Cách đọc file này:** lý thuyết chỉ chiếm một dòng; phần còn lại là chuyện nó xảy ra thế nào trên Linea và người làm nghề xử lý ra sao.

---

## 0. Năm điều cần mang theo (TL;DR)

1. **Không bao giờ nói "app không có bug".** Hãy nói: *"Với phạm vi X, đã chạy Y case, chưa phát hiện lỗi mức S1/S2."*
2. **Không ai test hết được.** Việc của tester là **chọn** test gì, bỏ gì, và giải thích **vì sao** (dựa trên rủi ro).
3. **Bug ở Linea tập trung ở chỗ dính đến tiền:** giá, giảm giá, voucher, doanh thu. Mình có bằng chứng từ Git (§4).
4. **App đúng đặc tả vẫn có thể sai nghiệp vụ.** Linea từng ghi nhận doanh thu sai thời điểm mà code vẫn "chạy đúng".
5. **STLC không phải thác nước.** Trong Agile, các giai đoạn lặp lại mỗi Sprint và chồng lên nhau.

---

## 1. Ba khái niệm nền: Error → Defect → Failure (ISTQB §1.2.3)

| Khái niệm | Nghĩa | Ví dụ thật trên Linea (commit `b2056a3`, 29/04/2026) |
|---|---|---|
| **Error** (mistake) | Sai lầm của con người | Dev viết logic giá khuyến mãi ở **3 nơi** (giỏ hàng, checkout, đơn hàng), mỗi nơi tính một kiểu |
| **Defect** (bug, fault) | Chỗ sai nằm trong sản phẩm (code, tài liệu) | `orderService` lưu `unitPrice` khác với giá storefront hiển thị |
| **Failure** | Hệ thống chạy sai mà người dùng thấy được | Khách thấy giá X ở giỏ hàng, nhưng đơn hàng ghi nhận giá Y |
| **Root cause** | Nguyên nhân gốc | Không có **một nguồn duy nhất** cho logic giá. Bản fix tạo `resolveProductPricing` dùng chung cho cả 3 nơi |

> **Kinh nghiệm nghề:** tester báo **failure** (cái mình quan sát được), dev tìm **defect**, team phân tích **root cause** để lỗi không lặp lại. Bug report tốt mô tả failure thật rõ, **không đoán** defect nằm ở dòng code nào.
>
> **Testing ≠ Debugging:** testing là *tìm ra* failure; debugging là dev *tìm và sửa* defect. Ở Linea, bạn đóng cả hai vai, nhưng khi viết báo cáo phải tách bạch rõ hai việc này.

---

## 2. Bảy nguyên tắc kiểm thử × Linea (ISTQB §1.3)

### Bảng tổng hợp

| # | Nguyên tắc | Ý chính (1 dòng) | Bằng chứng / ví dụ trên Linea | Áp vào dự án |
|---|---|---|---|---|
| 1 | *Testing shows the presence, not the absence of defects* | Test chỉ chứng minh **có** lỗi, không chứng minh được **không có** lỗi | Module **Thanh toán VNPay**, **Trả hàng**, **Auth**: **0 commit fix**. Nhưng repo app chỉ có **1 file test** là `example.test.ts` với nội dung `expect(true).toBe(true)`. 0 fix ở đây nghĩa là **chưa ai tìm**, không phải là không có lỗi | Báo cáo dùng câu "chưa phát hiện trong phạm vi…", không dùng "đã ổn" |
| 2 | *Exhaustive testing is impossible* | Không thể test mọi tổ hợp, phải chọn | **Voucher** có 7 điều kiện → 2⁷ = **128** tổ hợp đúng/sai, chưa tính giá trị biên. **Đơn hàng** có 8 trạng thái → 8 × 8 = **64** cặp chuyển trạng thái cần cân nhắc | D5–D7 dùng EP, BVA, Decision Table, State Transition; ưu tiên theo bản đồ rủi ro (Compass §3) |
| 3 | *Early testing saves time and money* | Lỗi phát hiện càng sớm thì sửa càng rẻ | Bản fix doanh thu `c8d4c72` sửa **457 dòng** vì quy tắc "ghi nhận doanh thu khi nào" chỉ được phát hiện **sau khi** đã code xong báo cáo. Nếu có người hỏi câu đó lúc review đặc tả, chỉ cần sửa **1 câu** trong tài liệu | D3: static review `api-specification` trước khi viết test case |
| 4 | *Defects cluster together* | Phần lớn lỗi nằm ở một số ít module | Xem **§4**: nhóm **tiền** (giá, checkout, voucher, báo cáo) có các bản fix **lớn nhất** (300–500 dòng mỗi bản) | Dành nhiều test nhất cho M6, M7, M8 (Compass §3) |
| 5 | *Tests wear out* (pesticide paradox) | Chạy mãi một bộ test thì nó hết tìm ra lỗi mới | Repo app có sẵn **Bruno collection 24 folder**, hầu hết là request happy-path. Chạy lại 100 lần vẫn chỉ xác nhận những gì đã biết | Sprint 2 (Postman): thêm case negative/biên, thay đổi dữ liệu test. Mỗi bug tìm được → thêm 1 regression test |
| 6 | *Testing is context dependent* | Không có cách test chung cho mọi sản phẩm | Linea là **shop trang sức nhỏ, giá trị đơn cao**: sai giá, sai tồn kho, sai thanh toán = **mất tiền thật**; lệch UI vài pixel thì chấp nhận được. Bối cảnh dự án: 1 tester, 30 ngày, công cụ gói Free | Risk-based testing; không chạy perf/security lên Neon; chọn Qase Free |
| 7 | *Absence-of-defects fallacy* | Hết bug ≠ đúng nhu cầu người dùng | Trước `c8d4c72`, báo cáo tính doanh thu theo `createdAt` (lúc đặt hàng). Code chạy **đúng như được viết**, nhưng **sai nghiệp vụ**: đơn bị huỷ hoặc trả lại vẫn bị tính là doanh thu. Tương tự `1c5b3c4`: sản phẩm thuộc danh mục đã tắt vẫn hiện ra cho khách | Đặt câu hỏi nghiệp vụ cho PO. D9: exploratory test dưới vai **khách hàng thật** (validation), không chỉ kiểm theo đặc tả (verification) |

### Kinh nghiệm nghề theo từng nguyên tắc

**1. Presence of defects: cách nói chuyện quyết định độ tin cậy của bạn.**
- Không nên: "Em test xong rồi, không có bug."
- Nên: "Em đã chạy 42 case cho M1 và M5, pass 40, fail 2 (1 bug S2 đã log LQ-xx). Chưa test phần rate limit vì môi trường đang tắt `RATE_LIMIT_ENABLED`."

Câu thứ hai giúp Manager biết **rủi ro còn lại ở đâu**. Đó mới là sản phẩm thật sự của tester.

**2. Exhaustive testing: Manager không hỏi "test hết chưa?" mà hỏi "bỏ cái gì, vì sao?".**
Trong mỗi test plan và mỗi báo cáo, luôn có mục *Out of scope* kèm lý do. Ví dụ: "Không test đa trình duyệt Safari trong Sprint 1 vì 0 người dùng mục tiêu, rủi ro thấp."

**3. Early testing: câu hỏi đáng giá nhất của tester nằm ở buổi refinement, không phải lúc chạy test.**
Những câu kiểu "Doanh thu ghi nhận lúc đặt hay lúc giao?", "Voucher có áp dụng chồng với giá khuyến mãi không?", "Khách vãng lai huỷ đơn bằng cách nào?" rẻ hơn mọi test case. Đây là tinh thần **defect prevention over defect detection** mà *Full Stack Testing* Ch12 đặt lên hàng đầu, thông qua *three amigos* (BA + Dev + QA cùng soi một feature trước khi code).

**4. Defect clustering: tìm thấy 1 bug ở module nào thì đào sâu thêm module đó.**
Bug thường đi theo đàn. Thấy giá sai ở giỏ hàng → kiểm tra luôn checkout, đơn hàng, email xác nhận, báo cáo doanh thu, vì chúng dùng chung dữ liệu giá.

**5. Tests wear out: một bộ test không ai sửa trong 3 tháng là bộ test đã chết.**
Thói quen tốt: (a) mỗi bug → 1 test tái hiện nó (regression); (b) mỗi Sprint dành 30 phút xoá hoặc sửa case trùng lặp, đã lỗi thời. Ngoại lệ: **automation regression** được chạy lặp lại *có chủ đích*. Mục tiêu của nó là bắt lỗi **quay lại**, không phải tìm lỗi mới.

**6. Context dependent: câu hỏi đầu tiên khi vào một dự án mới.**
"Sản phẩm kiếm tiền bằng gì? Cái gì hỏng thì mất tiền hoặc mất khách?" Với Linea, câu trả lời là checkout + thanh toán + voucher + tồn kho. Đó là nơi bạn tiêu thời gian.

**7. Absence-of-defects fallacy: test theo ý định nghiệp vụ, không chỉ theo đặc tả.**
Đặc tả cũng có thể sai (bài học từ nguyên tắc 3). Khi kết quả "đúng spec" nhưng **trông vô lý với khách hàng**, cứ log thành câu hỏi hoặc bug loại *Requirement*. Tester giỏi là người dám hỏi "cái này có thật sự đúng không?".

---

## 3. STLC áp vào Linea (Bài giảng 02 × ISTQB §1.4.1)

### Sơ đồ

```mermaid
flowchart LR
  RA["1. Requirement Analysis<br/>D3 · static review spec<br/>+ ma trận truy vết"]:::todo
  TP["2. Test Planning<br/>D4 · 01-test-plan.md"]:::todo
  TD["3. Test Case Design<br/>D5–D7 · Qase LINEA<br/>EP · BVA · DT · ST"]:::todo
  ES["4. Environment Setup<br/>D0 · linea_test<br/>smoke test PASS"]:::done
  TE["5. Test Execution<br/>D8 Test Run #1 · D9 exploratory<br/>Sprint 2–3: API, E2E"]:::todo
  TC["6. Test Cycle Closure<br/>D9 Sprint Review · tag v0.1.0<br/>D30 Test Summary Report"]:::todo
  MC(["Monitoring & Control<br/>Jira board · Daily Report"]):::ongoing

  RA --> TP --> TD --> TE --> TC
  ES --> TE
  TC -. "Sprint tiếp theo" .-> RA
  MC -.- TP
  MC -.- TE

  classDef done fill:#1f6f43,stroke:#3fb950,color:#fff
  classDef todo fill:#30363d,stroke:#8b949e,color:#fff
  classDef ongoing fill:#1f4b8f,stroke:#58a6ff,color:#fff
```

Màu trong sơ đồ: xanh lá = đã xong, xám = chưa làm, xanh dương = diễn ra liên tục

### Bảng chi tiết: đầu vào, đầu ra, bằng chứng trong repo

| Giai đoạn | Entry criteria (cần có trước) | Hoạt động chính | Deliverable trong repo / công cụ | Ngày |
|---|---|---|---|---|
| 1. Requirement Analysis | `docs/api-specification/` (20 file), `requirement/`, `SYSTEM_ANALYSIS_EN.md`, `ENDPOINT-TO-UC.md` | Static review đặc tả, tìm chỗ mơ hồ/mâu thuẫn; dựng ma trận truy vết (yêu cầu ↔ test) | `docs/02-static-review-log.md` · Qase *Requirements* + *Traceability Matrix* | D3 |
| 2. Test Planning | Bản đồ rủi ro (Compass §3), exit criteria (Compass §1.2) | Phạm vi, chiến lược, môi trường, lịch, rủi ro | `docs/01-test-plan.md` (Manager duyệt) | D4 |
| 3. Test Case Design | Test plan đã duyệt | Thiết kế case bằng kỹ thuật, chuẩn bị test data | Qase suite M1, M5–M10 → xuất CSV vào `test-cases/` | D5–D7 |
| 4. Environment Setup | Kiến trúc (FE :8080 → API :3001 → DB :5432) | Dựng DB `linea_test`, seed, smoke test | `evidence/d0/` | D0 (xong) |
| 5. Test Execution | Case sẵn sàng, smoke PASS | Chạy test, so actual/expected, log bug | Qase Test Run · Jira Bug · `bug-reports/` | D8–D9, Sprint 2–3 |
| 6. Test Cycle Closure | Đã chạy xong theo kế hoạch | Tổng kết số liệu, bài học, khuyến nghị Go/No-Go | Sprint Review · tag `v0.1.0` · `docs/09-test-summary-report.md` | D9, D30 |

**Entry/exit criteria (ISTQB §5.1.3):** trong Agile, entry criteria được gọi là **Definition of Ready** và exit criteria là **Definition of Done**. Linea đã có DoD ở Compass §8. Ví dụ entry criteria quan trọng nhất cho bước 5: **smoke test PASS**. Bạn đã làm đúng điều này ở E7.

### Kinh nghiệm nghề về STLC
- **Thứ tự trên lý thuyết ≠ thứ tự thực tế.** Ở Linea, môi trường (bước 4) được dựng **trước** cả phân tích yêu cầu, vì không có môi trường thì không khám phá được app. Ở công ty cũng vậy: các giai đoạn chồng lên nhau và lặp lại mỗi Sprint.
- **Mỗi giai đoạn phải để lại một deliverable nhìn thấy được.** Không có file thì coi như chưa làm. Đây là lý do repo QA của bạn có `evidence/`.
- **Phỏng vấn hay hỏi:** "STLC khác SDLC thế nào?" Trả lời ngắn: SDLC là vòng đời **làm ra** phần mềm, STLC là vòng đời **kiểm thử** nằm bên trong nó. Tester tham gia từ giai đoạn yêu cầu, không phải đợi code xong (nguyên tắc 3).

---

## 4. Bằng chứng: *Defects cluster together* từ lịch sử Git

### 4.1 Lệnh và dữ liệu thô
```bash
# Tổng số commit và số commit fix
git -C ../linea-accessorize-jewelry log --oneline | wc -l                                  # 408
git -C ../linea-accessorize-jewelry log --format='%s' | grep -ciE '^fix'                   # 26

# Service backend nào bị fix nhiều nhất (Compass §13.7)
git -C ../linea-accessorize-jewelry log --oneline -i --grep="^fix" --name-only \
  | grep -E "^backend/src/services" | sort | uniq -c | sort -rn | head
```
Kết quả thô: `productService` 4 · `orderService` 3 · `voucherService`, `variantService`, `materialService`, `inventoryService`, `grnService` mỗi file 2.

### 4.2 Làm sạch dữ liệu (bước mà nhiều người bỏ qua)
Trong 26 commit `fix`, có **9 commit chỉ dịch thông báo lỗi sang tiếng Việt**. Đó là thay đổi văn bản, không phải lỗi hành vi, nên bị loại. Còn lại **17 fix thật**, phân theo chủ đề:

| Nhóm | Số fix | Commit tiêu biểu | Quy mô |
|---|---|---|---|
| **Tiền: giá, checkout, voucher, doanh thu** | **6** | `b2056a3` giá khuyến mãi lệch giữa giỏ/checkout/đơn · `e0a46a8` tính giảm giá ở checkout · `9f77c31` voucher FREE_SHIPPING + trần giảm % · `c8d4c72` doanh thu theo ngày giao · `d1c99b3` lọc hàng giảm giá · `c83b12d` kiểu Decimal của giá | **Lớn nhất:** 300–500 dòng mỗi bản |
| Giao diện (header, dialog, giỏ hàng drawer, trang admin) | 6 | `bae40aa`, `304bd3d`, `0158abc` | Nhỏ |
| Danh mục / tìm kiếm | 2 | `1c5b3c4` sản phẩm thuộc danh mục đã tắt vẫn hiện · `ae4ff46` bộ lọc chất liệu | Vừa |
| Phân quyền (RBAC) | 1 | `bc46000` STAFF xem được danh sách user ngoài phạm vi | Nhỏ nhưng **rủi ro bảo mật** |
| Email · Lint | 2 | `fd87f7b`, `474543f` | Nhỏ |

### 4.3 Kết luận
- **Cụm lỗi nằm ở logic tiền.** Chỉ chiếm 6/17 fix, nhưng là những bản sửa **lớn và nhiều chỗ nhất**. Kết quả này khớp với các module được đánh giá rủi ro *Cao/Rất cao* ở Compass §3 (M6, M7, M8, M12).
- Bản đồ rủi ro **dự đoán** và lịch sử fix **quan sát được** trỏ cùng một hướng. Đây đúng là cách ISTQB mô tả: cụm lỗi là đầu vào cho **risk-based testing**.
- **Hành động:** M6 Checkout, M8 Voucher, M7 Payment được ưu tiên test case và test data nhiều nhất trong Sprint 1.

### 4.4 Giới hạn của số liệu (phải ghi ra)
1. **Phụ thuộc thói quen đặt tên commit:** chỉ đếm được commit có message bắt đầu bằng `fix`. Bug được sửa lẫn trong commit `feat` thì bị bỏ sót.
2. **Mẫu nhỏ:** 26/408 commit (6%), và trong đó 9 commit là nhiễu.
3. **Đường dẫn bị nhiễu:** commit gần nhất `62ae8c5` đã chuyển frontend vào `frontend/`, nên lịch sử trước đó nằm ở đường dẫn cũ `src/`.
4. **"0 fix" không có nghĩa là "0 lỗi"** (nguyên tắc 1): Payment, Return, Auth không có test tự động nào (repo app có `docs/VNPay-test-plan.md` nhưng chưa có bằng chứng đã chạy).

> **Kinh nghiệm nghề:** số liệu là **tín hiệu, không phải kết luận**. Một tester đáng tin luôn ghi rõ dữ liệu lấy từ đâu, đã làm sạch thế nào, và giới hạn của nó. Biết làm sạch dữ liệu trước khi kết luận là kỹ năng phân biệt junior với mid-level.

---

## 5. Câu hỏi phỏng vấn liên quan (tự trả lời được là đạt D1)

1. Error, defect, failure khác nhau thế nào? Cho ví dụ từ dự án của bạn. → §1
2. Nguyên tắc nào trong 7 nguyên tắc bạn thấy rõ nhất trong dự án? → §4 (defect clustering có số liệu)
3. Pesticide paradox là gì, bạn xử lý thế nào? → §2 nguyên tắc 5
4. Verification khác validation thế nào? → §2 nguyên tắc 7
5. Làm sao biết khi nào thì dừng test? → exit criteria (§3), rủi ro còn lại được stakeholder chấp nhận
