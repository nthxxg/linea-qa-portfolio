# TESTING COMPASS v3 — Dự án QA Linea Jewelry

> **Phiên bản:** 3.0 (roadmap đổi ngày 02/12, xem §7) · **Bắt đầu:** 01/12/2026 · **Kết thúc dự kiến:** 31/12/2026
> **Vai trò:** Senior Test Manager kiêm PO (Claude) · Intern Tester (Thong)
> **Mục tiêu cuối:** Khuyến nghị **Go/No-Go** cho Linea v1.0 + portfolio QA đủ sức xin Intern Tester/QC.
> **Nguồn kiến thức:** ISTQB CTFL v4.0.1 + *Full Stack Testing* (Gayathri Mohan, O'Reilly 2022) + *Git Thực Chiến* (MTikCode, 2026) + bài giảng 02–11 trong Project "Software Testing".

---

## 0. Cách làm việc giữa Manager và Intern

### 0.1 Ai làm gì

| Việc | Manager/PO (Claude) | Intern (Thong) |
|---|---|---|
| Đặt mục tiêu, phạm vi, ưu tiên | quyết định | góp ý |
| Giải thích kiến thức, giao task | Có | |
| Thiết kế test case, chạy test, tìm bug, viết báo cáo | review | **tự làm** |
| Code automation | giải thích, làm mẫu, review | viết và hiểu từng dòng |
| Quyết định severity bug | review | đề xuất |
| Khuyến nghị Go/No-Go | duyệt | viết |

### 0.2 Hai nơi làm việc

| Nơi | Dùng để |
|---|---|
| **Claude desktop** (Project "Software Testing") | **Gặp Manager**: nhận task, hỏi kiến thức, nộp bài để review, daily report, weekly review |
| **Claude Code** (trong repo) | **Bàn làm việc**: viết code test, chạy lệnh, tra code app |

### 0.3 Nhịp làm việc (giống công ty thật)

- **Mỗi ngày:** cuối ngày gửi **Daily Report** (mẫu ở §12.1) trong chat với Manager.
- **Mỗi tuần = 1 Sprint.** Cuối tuần có **Sprint Review**: demo sản phẩm, Manager chấm theo Definition of Done (§8), rút kinh nghiệm cho Sprint sau.
- **Bị kẹt quá 45 phút** thì hỏi ngay. Ở công ty, intern kẹt im lặng cả ngày là lỗi phổ biến nhất.

---

## 1. Product Brief (góc nhìn PO)

**Sản phẩm:** Linea Jewelry, website bán trang sức (B2C), chuẩn bị phát hành **v1.0**.
**Người dùng:** Khách vãng lai · Khách có tài khoản (CUSTOMER) · Nhân viên (STAFF) · Quản trị (ADMIN).

### 1.1 Năm luồng nghiệp vụ sống còn (Critical Business Flows)
Lỗi ở các luồng này nghĩa là **mất tiền, mất hàng hoặc mất niềm tin**:

1. **Mua hàng:** tìm sản phẩm → chọn biến thể (chất liệu, size) → giỏ hàng → áp voucher → checkout (có tài khoản hoặc khách vãng lai) → thanh toán COD hoặc VNPay
2. **Xử lý đơn:** STAFF/ADMIN xác nhận → đóng gói → giao → đã giao (tồn kho và lịch sử trạng thái phải đúng)
3. **Trả hàng & hoàn tiền:** khách yêu cầu → duyệt hoặc từ chối → hoàn tiền → nhập lại kho
4. **Nhập kho:** nhà cung cấp → phiếu nhập (GRN) → xác nhận → tăng tồn kho
5. **Tài khoản & phân quyền:** đăng ký, đăng nhập, quên mật khẩu; mỗi vai trò chỉ làm đúng việc của mình

### 1.2 Mục tiêu chất lượng cho v1.0 (Exit Criteria)
- 100% test case mức ưu tiên **P1** đã chạy · pass rate ≥ 95%
- **0 bug S1/S2 còn Open** trên 5 luồng sống còn
- API test và E2E chạy xanh trên CI
- `GET /api/products`: p95 < 500ms với 10 người dùng ảo trên máy local (D63, chi tiết: `perf/performance-test-plan.md`)
- Không có lỗ hổng IDOR hay leo thang quyền (privilege escalation)

---

## 2. Hiện trạng dự án

### 2.1 Kiến trúc
- `frontend/`: React 18 + Vite + TypeScript, chạy ở cổng **8080** · Zustand (`authStore`, `cartStore`) · React Query
- `backend/`: Express + Prisma + PostgreSQL, chạy ở cổng **3001** (`/api`) · JWT + refresh token · rate limit · cron dọn token lúc 3h sáng
- **Quy mô:** 25 nhóm route · khoảng 159 endpoint · hơn 40 bảng · 3 vai trò
- Seed: `backend/prisma/seed.ts` (tài khoản admin/staff/customer mẫu)

### 2.2 Tài sản có sẵn: tận dụng, không làm lại
| Có sẵn | Dùng vào việc |
|---|---|
| `docs/api-specification/` (đặc tả, `ERROR-CODES.md`, `UC-ENDPOINT-MAPPING.md`) | Test basis (cơ sở để thiết kế test) cho API test |
| `docs/business-logic-toan-bo-he-thong.md`, các file `*-workflow.md` | Test basis cho nghiệp vụ, đầu vào của static review |
| `bruno/` 23 collection | Tài liệu tham khảo request/body mẫu khi dựng **Postman collection** |
| `docs/chapter-6-system-testing.md` (106 TC × 18 feature) | Bản nháp Test Plan và test case. Sẽ **nâng cấp**, không xoá |
| `UML/` (use case, activity) | Test basis cho Use Case Testing |
| Vitest đã cài | (Ngoài phạm vi v3) |

### 2.3 Khoảng trống cần lấp: đây là phần bạn sẽ đưa vào CV
Test case có kỹ thuật thiết kế · quản lý trên Qase · bug trên Jira · API test tự động · SQL kiểm tra dữ liệu · Playwright E2E · CI · performance/security cơ bản · Test Summary Report · portfolio trình bày chuyên nghiệp.

---

## 3. Bản đồ module × mức rủi ro (ISTQB 5.2: Risk-based testing)

| # | Module | Code chính | Rủi ro | Trọng tâm test |
|---|---|---|---|---|
| M1 | Auth | `authService`, `rateLimiter`, `jobs/cleanupExpiredTokens` | **Cao** | BVA mật khẩu, rate limit (đăng nhập 10 lần/15 phút, email 3 lần/15 phút), token hết hạn |
| M2 | Phân quyền (RBAC) | `middlewares/auth.ts`, `authorize.ts` | **Cao** | Ma trận vai trò × endpoint, IDOR |
| M3 | Sản phẩm & biến thể + duyệt | `productService`, `variantService` | TB | State Transition `DRAFT → PENDING_APPROVAL → ACTIVE` |
| M4 | Danh mục, tìm kiếm, lọc | `categoryRoute`, `SearchResults.tsx` | Thấp–TB | EP cho bộ lọc |
| M5 | Giỏ hàng | `cartService`, `cartStore.ts` | TB | BVA số lượng so với tồn kho |
| M6 | **Đặt hàng** | `orderService.ts` (`$transaction`, CHECK `stock_non_negative`) | **Rất cao** | Tính tiền, trừ kho, race condition, khách vãng lai |
| M7 | **Thanh toán VNPay/COD** | `paymentService`, `vnpayLogService` | **Rất cao** | Callback kép (Return URL + IPN), huỷ giữa chừng, gọi lại callback 2 lần |
| M8 | **Voucher** | `voucherService` | **Cao** | Decision Table: loại · giá trị tối thiểu · giảm tối đa · giới hạn lượt · giới hạn/người · ngày hiệu lực · phạm vi |
| M9 | Quản lý đơn (Admin) | `AdminOrders.tsx`, `OrderStatusHistory` | **Cao** | State Transition 8 trạng thái |
| M10 | **Trả hàng & hoàn tiền** | `returnService` | **Cao** | State Transition + nhập lại kho |
| M11 | Kho, nhà cung cấp, GRN | `inventoryService`, `grnService` | TB | Đối chiếu tồn kho bằng SQL |
| M12 | Báo cáo | `reportService` | TB | Đối chiếu số liệu bằng SQL |
| M13 | Review, Wishlist, Thông báo, Banner, Blog, Email template, Audit log, Settings | — | Thấp | Smoke test |

### Máy trạng thái (input cho kỹ thuật State Transition)
```
Order:   PENDING → CONFIRMED → PACKAGING → SHIPPING → DELIVERED → RETURN_REQUESTED → RETURNED
             └──────────────→ CANCELLED   (huỷ được từ trạng thái nào? → câu hỏi cho static review)
Payment: PENDING → PAID → REFUND_PENDING → REFUNDED   |   PENDING → FAILED
Product: DRAFT → PENDING_APPROVAL → ACTIVE ⇄ INACTIVE → DELETED
Return:  PENDING → APPROVED → REFUND_PROCESSING → COMPLETED   |   PENDING → REJECTED
GRN:     DRAFT → CONFIRMED   |   DRAFT → REJECTED
```

---

## 4. Bảng ánh xạ kiến thức

| ISTQB CTFL v4.0 | Full Stack Testing | Áp vào Linea | Sản phẩm đầu ra |
|---|---|---|---|
| **Ch1** Fundamentals | Ch1 Shift-left | Mục tiêu, phạm vi test | Test Plan §1 |
| **Ch2** SDLC, test level/type | Ch3 Micro/Macro, Test Pyramid | Phân tầng unit/API/UI | Test Strategy |
| **Ch3** Static testing | — | Review đặc tả API và business logic | Static Review Log |
| **Ch4.2** EP, BVA, Decision Table, State Transition | (bài giảng 04–06, 08) | M1, M5, M8, M6/M9/M10 | Test case trên Qase |
| **Ch4.3** White-box | Ch3 Unit tests | Chỉ ôn lý thuyết cho phỏng vấn | Statement vs branch coverage |
| **Ch4.4** Experience-based | **Ch2** Exploratory (UI + API) | M6, M7 | Exploratory charter + ghi chép |
| **Ch4.5** User story, AC, ATDD | Ch1 | AC cho Checkout | Given/When/Then |
| **Ch5.1–5.2** Planning, Risk | Ch12 | §1.2, §3 | Test Plan, Risk Register |
| **Ch5.3** Metrics, Reporting | Ch12 | Pass rate, defect density | Test Summary Report |
| **Ch5.4** Config management | Ch4 Git | Repo QA, `.env.test` | Repo `linea-qa-portfolio` |
| **Ch5.5** Defect management | — | Bug thật | Jira |
| **Ch6** Tools | **Ch3** UI + Service tests | Playwright POM, Postman + Newman | `e2e/`, `api/` |
| (test type) | **Ch5** Data Testing | Order ↔ OrderItem ↔ Inventory ↔ Voucher | `sql/` |
| (Ch5.4, Ch6) | **Ch4** Continuous Testing | GitHub Actions | CI pipeline + badge |
| (non-functional) | **Ch8** Performance | k6 + Lighthouse | `perf/` + report |
| (non-functional) | **Ch7** Security | IDOR, RBAC (Postman) | Security checklist |
| (non-functional) | Ch9 Accessibility | Lighthouse/axe 3 trang | Mục phụ trong report |

**Đọc gì, khi nào:** xem `FULLSTACK-TESTER-ROADMAP.md` §5 (mentor tóm tắt thành knowledge doc ≤ 15 phút).

---

## 5. Bộ công cụ và quy ước

### 5.1 Công cụ (đã chốt)
| Mục đích | Công cụ | Ghi chú |
|---|---|---|
| Thiết kế test case (nháp) | **Google Sheets** | Decision table, BVA → import vào Qase · xuất `.csv` lên GitHub |
| Quản lý test case, test run | **Qase** (gói Free) | Kết quả Playwright đẩy vào Qase qua reporter |
| Quản lý bug, sprint | **Jira** (gói Free) | Scrum board, 4 sprint |
| ~~Làm quen TestRail~~ | ~~TestRail trial~~ | Đã bỏ khỏi phạm vi (roadmap v3) |
| API | **Postman** (chính) + **Newman** (chạy bằng dòng lệnh/CI) | Tool phổ biến nhất trong JD. Dùng Environment, Collection Variables, Pre-request Script, Tests (`pm.test`), Collection Runner + data file CSV/JSON |
| SQL | **DBeaver** + PostgreSQL | |
| UI E2E | **Playwright** (TypeScript) | |
| Unit | ~~Vitest~~ | Đã bỏ khỏi phạm vi (roadmap v3): unit test là việc của Dev |
| Performance | **k6** smoke + Lighthouse | Chỉ demo nửa ngày (D23) |
| Security | Postman (RBAC/IDOR) + DevTools | ZAP đã bỏ (roadmap v3) |
| CI / Portfolio | **GitHub Actions** + **GitHub Pages** | |

### 5.2 Quy ước đặt tên (một team thật luôn có phần này)
| Đối tượng | Quy ước | Ví dụ |
|---|---|---|
| Jira project | key `LQ` | `LQ-12` |
| Jira Epic | 1 Epic / Sprint | `Sprint 1 – Manual Foundation` |
| Qase project | `LINEA`, mỗi suite là 1 module | Suite `M8 Voucher` |
| Test case ID | ID tự sinh của Qase + tag kỹ thuật và AC (`TEMPLATES.md` §2.1) | `LINEA-12` · tag `tech-dt`, `US-M8-01-AC3` |
| Bug title | `[Module] Hành vi sai khi điều kiện` | `[M8] Voucher hết hạn vẫn áp dụng được khi checkout` |
| Postman collection | `Linea API – <module>` · folder theo route | `Linea API – M6 Orders` |
| Branch QA repo | `<type>/LQ-<số>-<mô-tả>` (xem §13.4) | `test/LQ-21-m1-login-e2e` |
| Commit | Conventional Commits + Jira key | `test(e2e): add login negative cases (LQ-21)` |
| Tag release | SemVer, 1 tag / Sprint | `v0.1.0` (Sprint 1) … `v0.3.0` (Sprint 3) · `v1.0.0` (Sprint 4) |

### 5.3 Thang Severity và Priority
| Severity (mức ảnh hưởng kỹ thuật) | Ý nghĩa ở Linea |
|---|---|
| **S1 Critical** · label `sev-critical` | Không đặt được hàng, không đăng nhập được, **sai tiền**, sai tồn kho, lộ dữ liệu người khác, leo thang quyền |
| **S2 Major** · label `sev-major` | Chức năng chính sai, **không có cách đi vòng** hợp lý |
| **S3 Minor** · label `sev-minor` | Chức năng sai nhưng có cách đi vòng, hoặc làm người dùng chậm lại (thiếu dấu bắt buộc, không autofocus) |
| **S4 Cosmetic** · label `sev-cosmetic` | Chỉ là hình thức: màu, căn lề, chính tả |

> **Đổi 14/12 (D22):** tên mức trước đây (S1 Blocker, S2 Critical, S3 Major, S4 Minor) lệch với label Jira đang dùng từ Sprint 1. Từ 14/12 tên mức **trùng với label**; các bug đã log giữ nguyên label.

| Priority (mức gấp về kinh doanh) | |
|---|---|
| **P1** | Sửa trước khi phát hành |
| **P2** | Sửa trong sprint này |
| **P3** | Đưa vào backlog |
| **P4** | Sửa khi rảnh |

> Câu hỏi phỏng vấn kinh điển: logo sai màu trên trang chủ là **S4 nhưng P1**. Tính năng báo cáo ít người dùng bị crash có thể là **S2 nhưng P3**.

---

## 6. Môi trường test (Test Environment Hygiene, FST Ch2)

1. **Cấm** chạy automation, performance hay security test trên database thật (Neon). Dùng PostgreSQL local hoặc Docker, database tên `linea_test`.
2. Database test phải **reset được**: `npx prisma migrate reset` + seed. Kết quả test phải lặp lại được.
3. Tài khoản test dùng domain `@linea.test`. **Không dùng email thật** trong repo QA (public).
4. VNPay chỉ dùng **sandbox**; IPN cần ngrok (`docs/VNPay-test-plan.md`).
5. Automation chạy với `RATE_LIMIT_ENABLED=false`, **riêng** test case rate limit thì bật lên.
6. Ghi lại phiên bản app đang test (commit hash của repo app) trong mỗi test run trên Qase.

---

## 7. Roadmap v3: 4 Sprint × 30 ngày (chốt 02/12/2026)

> **Lý do đổi hướng, mô hình tester full-stack, vòng lặp 9 bước mỗi module, cách dùng template:** xem **`FULLSTACK-TESTER-ROADMAP.md`** (đọc trước).
> Gantt, critical path, Plan vs Actual: **`PROJECT-PLAN.md`** · Bàn giao khi mở chat mới: bản trong Project `linea-qa/MENTOR-HANDOFF.md`.

**Nguyên tắc v3:** black-box từ `requirement/` + `docs/api-specification/` (không đọc source code) · Mentor kiêm PO · Intern tự làm khoảng 70% · mỗi module đi đủ **vòng lặp 9 bước** (ROADMAP §3) · test case và bug viết bằng **tiếng Anh** · mỗi task = 1 thẻ Jira + 1 PR.

Ký hiệu: [Đọc] knowledge doc ≤ 15' · [Tự làm] **Intern tự làm** (mentor chỉ review, tối đa 1 ví dụ mẫu) · [Claude Code] làm cùng Claude Code (giải thích từng dòng) · [Phỏng vấn] câu phỏng vấn

### Sprint 0: Onboarding (01/12), đã xong
- [x] **D0** Git, repo QA, Jira, Qase, DB `linea_test`, app chạy local (LQ-9, PR #1, #2)

### Sprint 1: Manual cốt lõi (02–10/12) · tag `v0.1.0`
**Sprint Goal:** *5 module quan trọng có user story, câu hỏi làm rõ, test case có case biên/âm trên Qase, Test Run #1 và bug thật trên Jira.*

| Ngày | Việc | Kỹ thuật / kiến thức | Jira |
|---|---|---|---|
| [ ] **D1** 02/12 | 7 nguyên tắc + STLC (PR #3) · PR roadmap v3 · sửa Jira theo module · **M1 bước 1–2**: PO giao story/AC Đăng ký, Đăng nhập, Quên mật khẩu → [Tự làm] câu hỏi làm rõ | ISTQB Ch1, Ch3, 4.5 | LQ-13, LQ-22, LQ-14 |
| [ ] **D2** 03/12 | **M1 bước 3–5**: PO trả lời → [Tự làm] test case → AI nháp → bảng gap | [Đọc] EP, BVA, Error guessing (bài 04) | LQ-14 |
| [ ] **D3** 04/12 | **M1 bước 6–7**: [Tự làm] chạy test, log bug · **Test Plan 1–2 trang** (mentor nháp theo Test Plan Template, Intern review) | [Đọc] Bug report, severity vs priority (ISTQB 5.5) | LQ-14, LQ-15 |
| [ ] **D4** 05/12 | **M5 Giỏ hàng**: story → câu hỏi → [Tự làm] test case → AI gap → chạy | BVA số lượng vs tồn kho | LQ-16 |
| [ ] **D5** 06/12 | **M6 Checkout**: story → câu hỏi → [Tự làm] test case | [Đọc] Use Case testing (bài 07) + Pairwise: loại khách × thanh toán × voucher (bài 08) | LQ-17 |
| [ ] **D6** 07/12 | **M6**: [Tự làm] chạy test + bug · exploratory 60' theo charter (khách vãng lai) | [Đọc] Exploratory testing (FST Ch2) | LQ-17 |
| [ ] **D7** 08/12 | **M8 Voucher**: story → câu hỏi → [Tự làm] decision table → test case → chạy | [Đọc] Decision Table (bài 05) | LQ-18 |
| [ ] **D8** 09/12 | **M9 Đơn hàng**: story → câu hỏi → [Tự làm] chuyển trạng thái hợp lệ **và không hợp lệ** → chạy | [Đọc] State Transition (bài 06) | LQ-19 |
| [ ] **D9** 10/12 | [Tự làm] Test Run #1 tổng hợp (regression 5 module) · Web GUI Checklist 3 trang · Test Summary Report S1 (template) · **Sprint Review 1** · tag `v0.1.0` | ISTQB 5.3 | LQ-20, LQ-21 |

### Sprint 2: API + Data (11–17/12) · tag `v0.2.0`
**Sprint Goal:** *Test được backend không cần UI; chứng minh dữ liệu đúng qua 3 lớp UI ↔ API ↔ DB.*

| Ngày | Việc | Kiến thức |
|---|---|---|
| [ ] **D10** 11/12 | Postman workspace + Environment `local-test` · [Tự làm] collection **M1 Auth**: login tự lưu token (Tests script), đối chiếu `02-auth.md` + `ERROR-CODES.md` | [Đọc] HTTP, REST, status code, JWT |
| [ ] **D11** 12/12 | [Tự làm] API **M5 Cart + M6 Orders**: assert status + body + schema · ≥ 20 request negative (thiếu field, sai kiểu, token hết hạn, sai vai trò) | [Đọc] Assertion, JSON schema |
| [ ] **D12** 13/12 | [Tự làm] Data-driven bằng Collection Runner + CSV · **RBAC/IDOR**: CUSTOMER A đọc đơn của B (security demo phần 1) | [Đọc] STRIDE, IDOR (FST Ch7) |
| [ ] **D13** 14/12 | [Claude Code] Newman CLI + `htmlextra` report · [Tự làm] log bug API lên Jira | [Đọc] Chạy test bằng dòng lệnh |
| [ ] **D14** 15/12 | [Tự làm] SQL 1 trên DBeaver: SELECT, WHERE, JOIN, GROUP BY, 10 bài trên dữ liệu Linea | [Đọc] SQL cho tester |
| [ ] **D15** 16/12 | [Tự làm] SQL 2 (data testing): đặt hàng → tồn kho giảm đúng · `usedCount` voucher · tổng tiền = tổng item − giảm giá | [Đọc] FST Ch5 |
| [ ] **D16** 17/12 | [Tự làm] Case study 1 đơn qua 3 lớp · **Sprint Review 2** · tag `v0.2.0` | — |

### Sprint 3: Playwright + CI + AI-assisted (18–25/12) · tag `v0.3.0`
**Sprint Goal:** *5–8 luồng chính chạy tự động bằng Playwright trên CI; quy trình AI-assisted có ghi chép.*

| Ngày | Việc | Kiến thức |
|---|---|---|
| [ ] **D17** 18/12 | [Claude Code] Cài Playwright (TypeScript) · codegen · locator `getByRole` · assertion | [Đọc] Test Pyramid, ISTQB Ch6 |
| [ ] **D18** 19/12 | [Claude Code]→[Tự làm] Page Object Model + test đăng nhập (dữ liệu lấy từ test case M1) | [Đọc] POM, antipatterns (FST Ch3) |
| [ ] **D19** 20/12 | [Tự làm] E2E thêm vào giỏ + checkout COD | — |
| [ ] **D20** 21/12 | [Tự làm] E2E voucher + case âm · tạo test data qua API (fixture) · **không** dùng `waitForTimeout` | [Đọc] Test data, flaky test |
| [ ] **D21** 22/12 | [Claude Code] GitHub Actions: Postgres service → seed → chạy app → Newman + Playwright → upload report · badge | [Đọc] CI (FST Ch4) |
| [ ] **D22** 23/12 | [Tự làm] **AI-assisted automation**: AI sinh script từ test case → review, sửa locator, ghi "AI sai gì" · xử lý 1 test flaky | [Đọc] AI trong testing |
| [ ] **D23** 24/12 | **Non-functional demo (nửa ngày):** Lighthouse 3 trang (performance + accessibility) + k6 smoke `GET /products` (đặt KPI **trước**) · nửa còn lại: [Tự làm] retest bug đã fix | [Đọc] KPI, Lighthouse |
| [ ] **D24** 25/12 | **Sprint Review 3** · tag `v0.3.0` | — |

### Sprint 4: Portfolio + Mock interview (26–31/12) · tag `v1.0.0`
**Sprint Goal:** *Portfolio gửi được nhà tuyển dụng; trả lời trôi chảy 3 dạng câu hỏi phỏng vấn kinh điển.*

| Ngày | Việc |
|---|---|
| [ ] **D25** 26/12 | [Tự làm] Regression Test Run final · **Test Summary Report** (template) + khuyến nghị Go/No-Go |
| [ ] **D26** 27/12 | [Tự làm] README "30 giây" · viết 3 bug **đáng kể** thành `bug-reports/BUG-*.md` theo STAR |
| [ ] **D27** 28/12 | [Tự làm] GitHub Pages · quay video demo 3–5 phút (Jira → Qase → 1 bug → CI) |
| [ ] **D28** 29/12 | [Tự làm] Sửa CV · tự chấm checklist ROADMAP §8 · [Phỏng vấn] **Mock interview 1**: viết test case login tại chỗ (20'), severity vs priority |
| [ ] **D29** 30/12 | [Phỏng vấn] **Mock interview 2**: kể 1 bug (STAR), Postman live, SQL live, đọc code Playwright |
| [ ] **D30** 31/12 | Retrospective 30 ngày · release `v1.0.0` · ứng tuyển 5 tin đầu tiên |

### Thẻ Jira Sprint 1 (sửa từ thẻ D2–D9 cũ)
| Thẻ | Tiêu đề mới |
|---|---|
| LQ-14 | `[M1] Auth – story review, test design, execution` |
| LQ-15 | `Test Plan v1 (1–2 pages)` |
| LQ-16 | `[M5] Cart – story review, test design, execution` |
| LQ-17 | `[M6] Checkout – story review, test design, execution + exploratory` |
| LQ-18 | `[M8] Voucher – decision table, test design, execution` |
| LQ-19 | `[M9] Order status – state transition, test design, execution` |
| LQ-20 | `Test Run #1 + Web GUI checklist` |
| LQ-21 | `Sprint Review 1 + Test Summary Report S1` |
| LQ-22 *(mới)* | `docs: roadmap v3 full-stack tester` |

---

## 8. Definition of Done

| Sản phẩm | Đạt khi |
|---|---|
| Test case | ID · module · tiêu đề · điều kiện tiên quyết · các bước · dữ liệu test · kết quả mong đợi · **kỹ thuật thiết kế** · priority · ID yêu cầu (truy vết) |
| Bug report | Người khác tái hiện được ngay · 1 bug = 1 vấn đề · có severity + priority · có bằng chứng · có môi trường + commit hash |
| API test (Postman) | Assert status **và** body (+ schema cho endpoint chính) · token lấy tự động, không dán tay · có test negative · không hard-code ID · chạy xanh bằng Newman |
| SQL | Comment giải thích câu SQL kiểm tra quy tắc nghiệp vụ nào |
| Playwright | Dùng POM · không dùng `waitForTimeout` cứng · chạy 3 lần liên tiếp đều xanh · có HTML report |
| CI | Pipeline xanh · có badge |
| Performance | Đặt KPI **trước** khi chạy · báo cáo so sánh kết quả với KPI |
| Test Summary Report | Số liệu · phân tích · rủi ro còn lại · khuyến nghị Go/No-Go có lý do |
| Daily report | Gửi đúng mẫu §12.1 |
| Tài liệu có bản `.docx` | `.docx` được build lại + `--check` pass trong cùng commit với `.md`; PR sửa `.md` mà thiếu `.docx` là **chưa Done** |
| Git / PR | Mỗi Dx = 1 branch + 1 PR · commit đúng Conventional Commits có Jira key · PR có mô tả theo template · không commit secret · `main` luôn xanh |

---

## 9. Trình bày cho nhà tuyển dụng (3 tầng độ sâu)

| Tầng | Người xem thấy gì | Làm bằng |
|---|---|---|
| **30 giây** | README: tóm tắt, các con số (TC, bug, pass rate), badge CI, ảnh dashboard | `README.md` |
| **2 phút** | Trang GitHub Pages: Test Plan, Summary Report, bug nổi bật, Playwright report | GitHub Pages |
| **5 phút** | Video demo: Jira → Qase run → vòng đời 1 bug → CI | YouTube (unlisted) |
| **Phỏng vấn** | Mở Jira/Qase thật, chia sẻ màn hình | Tài khoản thật |

Bằng chứng từ tool private: xuất CSV/PDF và chụp màn hình đưa vào `evidence/`.
**Ghi CV trung thực:** *Test management: Qase, Jira* (chỉ ghi tool đã thực sự dùng).

---

## 10. Cấu trúc repo `linea-qa-portfolio`

```
linea-qa-portfolio/
├── README.md                    ← trang 30 giây
├── CLAUDE.md                    ← quy tắc cho Claude Code (copy từ §11)
├── docs/
│   ├── TESTING-COMPASS.md       ← file này (chuyển từ repo app sang ở D0)
│   ├── learning-log.md
│   ├── 01-test-plan.md
│   ├── 02-static-review-log.md
│   ├── 03-rbac-matrix.md
│   ├── 07-security-checklist.md
│   ├── 09-test-summary-report.md
│   └── references/              ← gitignore
├── test-cases/                  ← *.csv xuất từ Qase/Sheets
├── bug-reports/                 ← BUG-xxx.md cho các bug nổi bật
├── exploratory/
├── evidence/                    ← ảnh chụp, export Jira/Qase
├── api/                         ← Postman collection + environment (.json, không chứa secret) + data CSV + Newman report
├── e2e/                         ← Playwright: pages/, specs/, fixtures/
├── sql/
├── perf/
└── .github/workflows/test.yml
```
Khi làm việc trong Claude Code, mở repo QA rồi gõ `/add-dir ../linea-accessorize-jewelry`.

---

## 11. Quy tắc cho Claude Code

1. Mỗi session chỉ làm **1 mục Dx**. Mở đầu: *"Làm D7 trong docs/TESTING-COMPASS.md"*.
2. Task [Tự làm]: **không làm hộ**. Giải thích, đưa 1 ví dụ, chờ Intern làm xong rồi review theo §8.
3. Task [Claude Code]: giải thích **vì sao** trước khi viết code, comment từng khối, cuối session tóm tắt 3 điều cần nhớ.
4. Luôn nêu task ứng với **chương ISTQB nào**; thuật ngữ viết dạng **English (Tiếng Việt)**.
5. Tra sách: chỉ đọc **đúng chương** trong `docs/references/`.
6. Gặp bug: **không sửa code app**. Ghi bug theo mẫu §12.2.
7. Cấm chạy test vào database production (§6).
8. **Git:** không commit thẳng vào `main`. Mỗi task: tạo branch theo §13.4 → commit nhỏ → push → mở PR (`gh pr create`). Claude **giải thích từng lệnh git trước khi chạy**. Lệnh nguy hiểm (`reset --hard`, `push --force`, `clean -f`, `branch -D`) phải hỏi Intern trước.
9. Hết session: tick `[x]` + nhắc viết learning log và daily report.
10. **File `.md` có bản `.docx` đi kèm** (vd. `docs/01-test-plan.md`): mỗi lần sửa `.md` phải build lại `.docx` (`python3 tools/build-test-plan-docx.py`) và chạy `--check` pass, **trong cùng commit**.

---

## 12. Biểu mẫu

### 12.1 Daily Report (gửi Manager cuối ngày)
```
D<x> – <ngày>
Đã xong: ...
Sản phẩm: <link file / Qase run / Jira issue>
Bug mới: <số lượng> (S1: _, S2: _, S3: _, S4: _)
Học được: <1–2 câu, có thuật ngữ ISTQB>
Vướng mắc: ... (hoặc "không có")
Ngày mai: D<x+1> ...
```

### 12.2 Bug Report
```
Title:      [M8] Voucher hết hạn vẫn áp dụng được khi checkout
Env:        local · FE 8080 / BE 3001 · app commit <hash> · Chrome 1xx
Severity:   S2   Priority: P1
Precondition: Voucher SALE10 có validTo = hôm qua; đã đăng nhập customer01
Steps:      1. ... 2. ... 3. ...
Expected:   Hiện lỗi "Voucher đã hết hạn", không giảm giá
Actual:     Giảm 10%, đặt hàng thành công
Evidence:   ảnh/video + response API + câu SQL
Linked TC:  LINEA-12
```

### 12.3 Exploratory Charter (FST Ch2)
```
Charter:  Khám phá <khu vực> bằng <tài nguyên/kỹ thuật> để tìm <loại rủi ro>
Time-box: 60 phút
Ghi chú:  (ghi trong lúc test) ...
Bug:      ...
Câu hỏi:  ...
Ý tưởng test tiếp theo: ...
```

### 12.4 Pull Request template (`.github/pull_request_template.md`)
```
## Mục đích
D<x> – <tên task> · Jira: LQ-<số>

## Thay đổi
- ...

## Bằng chứng
- [ ] Ảnh / report / link Qase run

## Checklist
- [ ] Đạt Definition of Done (§8)
- [ ] Commit đúng Conventional Commits, có Jira key
- [ ] Không có secret (mật khẩu, token, email thật)
- [ ] CI xanh
- [ ] .docx rebuilt + --check passed (if a .md with a .docx twin changed)
```

---

## 13. Git & GitHub cho QA (Git Thực Chiến × dự án)

> Vì sao tester cần Git giỏi: repo test là **code** (Playwright, Postman, SQL); bug report cần **commit hash** để dev tái hiện đúng phiên bản; và `git log`/`blame`/`bisect` là công cụ điều tra bug mà nhiều tester bỏ qua.

### 13.1 Chọn workflow nào? (Git Thực Chiến Ch12)
| Workflow | Bản chất | Dùng ở đâu trong dự án |
|---|---|---|
| **GitHub Flow** | `main` luôn chạy được + branch ngắn + PR + merge | **Workflow chính của repo QA**: 1 người, phát hành liên tục |
| **Git Flow** | `main` + `develop` + `feature/` + `release/` + `hotfix/` | Học để **trả lời phỏng vấn** + luyện **hotfix drill** ở D30 (nhiều công ty outsource Việt Nam dùng) |
| **Trunk-based** | Commit thẳng vào `main`, cần CI mạnh + feature flag | Chỉ cần biết khái niệm |

**Quyết định của Manager:** GitHub Flow + **squash merge** + **mỗi Sprint 1 annotated tag** (lấy phần "release có version" của Git Flow mà không phải duy trì nhánh `develop`).

### 13.2 Setup một lần (D0)
```bash
git config --global user.name  "Nguyen ... Thong"
git config --global user.email "<email GitHub>"
git config --global init.defaultBranch main
git config --global core.autocrlf input          # macOS
git config --global pull.rebase true             # pull = fetch + rebase
git config --global alias.lg "log --oneline --graph --all"
ssh-keygen -t ed25519 -C "<email GitHub>"         # thêm public key vào GitHub
ssh -T git@github.com
brew install gh && gh auth login                  # GitHub CLI
```
**Branch protection cho `main`** (Settings → Branches): Require pull request · Require status checks (bật từ D24) · Block force push · Require linear history.

### 13.3 Vòng lặp mỗi task (Git Thực Chiến Ch15, áp vào QA)
```bash
git switch main && git pull                       # 1. lấy bản mới nhất
git switch -c test/LQ-21-m1-login-e2e            # 2. branch cho đúng 1 task Dx
# ... làm việc ...
git status && git diff                            # 3. xem trước khi add
git add -p                                        # 4. stage có chọn lọc
git commit -m "test(e2e): add login negative cases (LQ-21)"
git push -u origin test/LQ-21-m1-login-e2e       # 5. push
gh pr create --fill                               # 6. mở PR (template tự hiện)
# Manager review → sửa → push tiếp
gh pr merge --squash --delete-branch              # 7. merge sau khi được duyệt
git switch main && git pull && git fetch --prune  # 8. dọn dẹp
```

### 13.4 Quy ước
**Branch:** `<type>/LQ-<số>-<mô-tả-ngắn>`

| type | Dùng cho | Ví dụ |
|---|---|---|
| `docs/` | Test plan, report, review log, test case CSV | `docs/LQ-4-test-plan` |
| `test/` | Script Playwright, Postman, SQL, k6 | `test/LQ-30-checkout-e2e` |
| `ci/` | GitHub Actions | `ci/LQ-40-newman-playwright` |
| `fix/` | Sửa script test bị sai | `fix/LQ-33-flaky-cart-locator` |
| `chore/` | Cấu hình, dependency | `chore/LQ-2-init-playwright` |
| `bugfix/` | (**repo app**, vai Dev) sửa bug app | `bugfix/LQ-15-expired-voucher` |

**Commit type cho QA:** `test` · `docs` · `ci` · `fix` · `refactor` (ví dụ tách POM) · `chore`. Tiêu đề ≤ 72 ký tự, viết thường, không có dấu chấm cuối; body giải thích **vì sao**.

**Liên kết Jira:** đặt key `LQ-xx` trong tên branch và commit. Nếu cài app *GitHub for Jira*, issue sẽ tự hiện branch/PR liên quan.

### 13.5 Release theo Sprint (Git Thực Chiến Ch10, Ch16)
```bash
git switch main && git pull
git tag -a v0.1.0 -m "Sprint 1 – Manual Foundation
- Test Plan approved
- 60+ test cases (M1, M5, M6, M8, M9, M10)
- 8 bugs logged (S1:0 S2:2 S3:4 S4:2)"
git push origin v0.1.0                    # tag KHÔNG tự đi theo git push
gh release create v0.1.0 --notes-from-tag
```

### 13.6 Bộ bài tập Git (drill)
| Ngày | Drill | Chương | Tình huống thật |
|---|---|---|---|
| D12 | Conflict | Ch7 | Hai người cùng sửa 1 file test case |
| D18 | `rebase -i` + `--force-with-lease` | Ch8–9 | Dọn commit WIP trước khi review |
| D20 | `stash` | Ch10 | Đang làm dở thì có việc gấp |
| D22 | Vai Dev: `bugfix/` → PR → retest | Ch15 | Vòng đời bug: tìm → sửa → kiểm tra lại |
| D26 | `bisect` trên repo app | Ch14 | "Hôm qua còn chạy, ai làm hỏng?" |
| D28 | `revert` / `reset` / `reflog` | Ch11 | Lỡ tay xoá commit |
| D30 | Hotfix theo Git Flow | Ch16 | Lỗi nghiêm trọng trên production |

### 13.7 Kỹ năng Git dành riêng cho tester
```bash
# Ghi phiên bản app khi log bug
git -C ../linea-accessorize-jewelry rev-parse --short HEAD

# Module nào nhiều commit fix nhất? (defect clustering)
git -C ../linea-accessorize-jewelry log --oneline --grep="^fix" --name-only \
  | grep -E "^backend/src/services" | sort | uniq -c | sort -rn

# Code liên quan bug thay đổi khi nào, bởi commit nào?
git log -S "usageLimitPerUser" --oneline
git blame -L 40,80 backend/src/services/voucherService.ts

# Phạm vi regression: giữa 2 bản build, file nào thay đổi?
git diff --name-only v0.2.0..HEAD
```

### 13.8 Câu hỏi phỏng vấn Git hay gặp
`fetch` khác `pull` thế nào? · `merge` khác `rebase` thế nào, và khi nào **không** được rebase? · `revert` khác `reset` thế nào? · Lỡ commit file `.env` thì xử lý ra sao? · Git Flow khác GitHub Flow thế nào? · Tag dùng để làm gì? · Bạn dùng Git trong công việc testing như thế nào? *(trả lời bằng §13.7)*

