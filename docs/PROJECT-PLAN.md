# PROJECT PLAN — Linea QA (01/12 → 31/12/2026)

> Tài liệu lập kế hoạch và truy vết tiến độ. Nội dung chi tiết từng ngày nằm ở `TESTING-COMPASS.md` §7 (roadmap v3). Lý do đổi hướng: `FULLSTACK-TESTER-ROADMAP.md`.
> **Cập nhật:** đánh dấu `done` / `active` trong Gantt ở mỗi Sprint Review; cập nhật bảng Plan vs Actual (§5) mỗi ngày.

---

## 1. Gantt hay Kanban? Phân tích để chọn

| Tiêu chí | **Gantt** | **Kanban** |
|---|---|---|
| Trả lời câu hỏi | *"Việc gì làm **khi nào**, cái gì phụ thuộc cái gì, khi nào xong?"* | *"Việc gì **đang ở trạng thái nào**, đang kẹt ở đâu?"* |
| Trục chính | **Thời gian** (ngày/tuần) | **Trạng thái** (To Do → Doing → Review → Done) |
| Thể hiện phụ thuộc | ✅ có (`after`) → thấy được **critical path** | ❌ không có |
| Thể hiện mốc (milestone) | ✅ có | ❌ không có |
| Phản ánh thay đổi hằng ngày | Kém: phải sửa ngày tay | ✅ Tốt: chỉ cần kéo thẻ |
| Ai thường dùng | PM, Test Manager khi **lập kế hoạch** và báo cáo cho khách | Team khi **làm việc hằng ngày** (daily standup) |
| Trong Scrum | Release plan, roadmap | Sprint board |

### Quyết định của Manager: dùng **cả hai**, mỗi loại một vai trò
1. **Gantt (Mermaid, file này) = Master Plan.** Lập một lần, cập nhật mỗi Sprint Review. Dùng để học **lập kế hoạch**: chia việc (WBS), xác định phụ thuộc, critical path, mốc. GitHub hiển thị trực tiếp biểu đồ Mermaid trong file `.md`, nên nó cũng là một phần của portfolio.
2. **Kanban = Jira board.** Đây là **nguồn sự thật hằng ngày** (`To Do → In Progress → In Review → Done`). Không duy trì một Kanban Mermaid song song, vì cập nhật tay hai nơi chắc chắn sẽ lệch nhau. Chỉ **chụp nhanh** board bằng Mermaid ở cuối mỗi Sprint để lưu vào báo cáo (§4).

> 💡 **Insight phỏng vấn:** Scrum **không** dùng Gantt để quản lý công việc trong sprint, vì sprint tự tổ chức theo board. Nhưng ngoài đời, khách hàng và quản lý vẫn hỏi *"bao giờ xong?"*, và Gantt là câu trả lời. Test Manager giỏi phải nói được **cả hai ngôn ngữ**.

---

## 2. Master Plan (Gantt) — roadmap v3, chốt 02/12/2026

> Đổi hướng ngày 02/12: black-box từ SRS/AC, Mentor kiêm PO, ưu tiên theo JD intern/fresher VN. Lý do và phần bị cắt: `FULLSTACK-TESTER-ROADMAP.md` §6.

```mermaid
gantt
    title Linea QA – Master Plan v3 (tester full-stack)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    tickInterval 1week
    weekday monday

    section Sprint 0 · Onboarding
    D0 Git, repo, Jira, Qase, DB test             :done, d0, 2026-12-01, 1d

    section Sprint 1 · Manual cốt lõi
    D1 Fundamentals + roadmap v3 + M1 story       :active, d1, after d0, 1d
    D2 M1 Auth test design + AI gap               :crit, d2, after d1, 1d
    D3 M1 chạy + bug · Test Plan                  :crit, d3, after d2, 1d
    D4 M5 Giỏ hàng                                :d4, after d3, 1d
    D5 M6 Checkout test design                    :crit, d5, after d4, 1d
    D6 M6 chạy + exploratory                      :crit, d6, after d5, 1d
    D7 M8 Voucher (Decision Table)                :crit, d7, after d6, 1d
    D8 M9 Đơn hàng (State Transition)             :d8, after d7, 1d
    D9 Test Run #1 + GUI checklist + Review 1     :crit, d9, after d8, 1d

    section Sprint 2 · API + Data
    D10 Postman setup + M1 Auth API               :d10, after d9, 1d
    D11 M5/M6 API + negative                      :crit, d11, after d10, 1d
    D12 Data-driven + RBAC/IDOR                   :d12, after d11, 1d
    D13 Newman CLI + report                       :crit, d13, after d12, 1d
    D14 SQL cơ bản                                :d14, after d13, 1d
    D15 SQL data testing                          :crit, d15, after d14, 1d
    D16 Case study 3 lớp + Review 2               :d16, after d15, 1d

    section Sprint 3 · Playwright + CI + AI
    D17 Playwright setup + locator                :d17, after d16, 1d
    D18 POM + login                               :crit, d18, after d17, 1d
    D19 E2E giỏ + checkout COD                    :crit, d19, after d18, 1d
    D20 E2E voucher + test data                   :d20, after d19, 1d
    D21 GitHub Actions CI                         :crit, d21, after d20, 1d
    D22 AI-assisted automation + flaky            :d22, after d21, 1d
    D23 Lighthouse + k6 smoke (½) + retest        :d23, after d22, 1d
    D24 Sprint Review 3                           :d24, after d23, 1d

    section Sprint 4 · Portfolio + Mock interview
    D25 Regression final + Summary Report         :crit, d25, after d24, 1d
    D26 README + 3 bug đáng kể                    :d26, after d25, 1d
    D27 GitHub Pages + video                      :d27, after d26, 1d
    D28 CV + Mock interview 1                     :crit, d28, after d27, 1d
    D29 Mock interview 2                          :d29, after d28, 1d
    D30 Retro + v1.0.0 + ứng tuyển                :crit, d30, after d29, 1d

    section Milestones
    Môi trường sẵn sàng                           :milestone, m0, 2026-12-01, 0d
    Test Plan approved                            :milestone, m1, 2026-12-04, 0d
    v0.1.0 Sprint 1                               :milestone, m2, 2026-12-10, 0d
    v0.2.0 Sprint 2                               :milestone, m3, 2026-12-17, 0d
    CI xanh · v0.3.0                              :milestone, m4, 2026-12-25, 0d
    Go/No-Go                                      :milestone, m5, 2026-12-26, 0d
    v1.0.0 Portfolio                              :milestone, m6, 2026-12-31, 0d
```

**Cách đọc biểu đồ**
- Thanh **đỏ** (`crit`) = **critical path**: trễ 1 ngày thì cả dự án trễ 1 ngày. Ví dụ: không có test case M1 → không có dữ liệu cho POM login (D18) → không có E2E trên CI (D21).
- Thanh **xanh đậm** (`active`) = việc đang làm hôm nay · `done` = đã xong.
- **Hình thoi** = milestone: mốc kiểm tra, không có độ dài.

---

## 3. Học cách lập kế hoạch: bản kế hoạch này được làm ra thế nào

Áp dụng được cho mọi dự án test sau này. Bước 1–6 tương ứng ISTQB **Ch5.1 Test Planning** và **5.2 Risk**.

| Bước | Làm gì | Áp dụng trong plan này |
|---|---|---|
| **1. Xác định mục tiêu và đầu ra** | Kết thúc dự án phải bàn giao cái gì? | Khuyến nghị Go/No-Go + portfolio (Compass §1.2) |
| **2. Phân rã công việc (WBS)** | Chia mục tiêu thành gói việc nhỏ, mỗi gói khoảng 1 ngày, có đầu ra kiểm chứng được | 31 gói D0–D30; S1 chia theo **module** (mỗi module = vòng lặp 9 bước) |
| **3. Sắp thứ tự theo rủi ro** | Domain e-commerce: **tiền > kho > dữ liệu cá nhân > giao diện** | Checkout, VNPay, Voucher, Đơn hàng, Trả hàng được test trước (Compass §3) |
| **4. Xác định phụ thuộc** | Việc nào cần đầu ra của việc khác? | Test Plan → Test case → Test Run; POM → E2E; E2E → CI |
| **5. Tìm critical path và mốc** | Chuỗi phụ thuộc dài nhất quyết định ngày kết thúc | Thanh đỏ + 7 milestone |
| **6. Dự phòng (buffer)** | Kế hoạch không có dự phòng là kế hoạch sẽ trễ | Sprint Review ở D9/D16/D24 vừa là buổi review, vừa là ngày đệm. **Ví dụ thật:** ngày 02/12 đổi hướng và cắt Vitest, TestRail, k6 race, ZAP (giảm phạm vi) |
| **7. Theo dõi Plan vs Actual** | So sánh kế hoạch với thực tế mỗi ngày, trễ thì **lập lại kế hoạch**, đừng giấu | Bảng §5 + Jira burndown chart |

> 💡 **Insight về domain e-commerce:** ước lượng (estimation) thường trễ nhất ở các phần **tích hợp bên ngoài** (VNPay, email, upload ảnh), vì chúng phụ thuộc thứ bạn không kiểm soát (sandbox chậm, ngrok đổi URL). Vì vậy M7 VNPay được làm bằng **exploratory testing** ở D9, chứ không viết automation sớm.

> 💡 **Khi bị trễ thì làm gì?** Đừng âm thầm làm bù. Có 3 cách và người quyết định là Manager: **(a) giảm phạm vi** (bỏ việc ưu tiên thấp, ví dụ D27), **(b) dời mốc**, **(c) tăng nguồn lực**. Trong dự án này nguồn lực cố định, nên thường chọn (a). Báo trễ sớm là dấu hiệu của tester chuyên nghiệp.

---

## 4. Kanban: Jira là chính, Mermaid để chụp nhanh

### 4.1 Luồng công việc trên Jira board
```
To Do ──► In Progress ──► In Review (PR đang mở) ──► Done (PR đã merge + đạt DoD)
```
**WIP limit:** cột `In Progress` tối đa **2 thẻ**. Làm xong việc này rồi mới bắt đầu việc khác.

### 4.2 Vòng đời bug (cấu hình ở D8)
```
New ──► Open ──► In Progress (Dev sửa) ──► Fixed ──► Retest ──┬─► Closed
                                                               └─► Reopened ──► In Progress
       └─► Rejected / Duplicate / Won't Fix
```

### 4.3 Mẫu chụp nhanh board cuối Sprint (dán vào Sprint Review)
```mermaid
---
config:
  kanban:
    ticketBaseUrl: 'https://<your-site>.atlassian.net/browse/#TICKET#'
---
kanban
  todo[To Do]
    t9[D9 Exploratory M6 + M7]@{ ticket: 'LQ-10', priority: 'High' }
  doing[In Progress]
    t8[D8 Test Run 1]@{ ticket: 'LQ-9', assigned: 'Thong', priority: 'Very High' }
  review[In Review]
    t7[D7 TC M9 + M10]@{ ticket: 'LQ-8', assigned: 'Thong' }
  done[Done]
    t0[D0 Onboarding]@{ ticket: 'LQ-1' }
```
> Ghi chú: Kanban của Mermaid là loại biểu đồ khá mới, nên một số trình xem (kể cả GitHub, tuỳ phiên bản) có thể chưa hiển thị được. Nếu không hiện, chụp ảnh board Jira đưa vào `evidence/`.

---

## 5. Plan vs Actual (cập nhật mỗi ngày)

| Ngày | Kế hoạch (v3) | Thực tế | Trạng thái | Ghi chú / lý do lệch |
|---|---|---|---|---|
| 01/12 | D0 Onboarding | D0 xong, PR #1, #2 | ✅ | |
| 02/12 | D1 Fundamentals + roadmap v3 + M1 story | PR #3 (D1) | ⏳ | Đổi roadmap sang v3 trong ngày |
| 03/12 | D2 M1 test design + AI gap | | | |
| 04/12 | D3 M1 chạy + bug · Test Plan 🔺 | | | |
| 05/12 | D4 M5 Giỏ hàng | | | |
| 06/12 | D5 M6 Checkout test design | | | |
| 07/12 | D6 M6 chạy + exploratory | | | |
| 08/12 | D7 M8 Voucher | | | |
| 09/12 | D8 M9 Đơn hàng | | | |
| 10/12 | D9 Test Run #1 + Review 1 🔺 | | | |
| … | (thêm dòng khi bắt đầu Sprint mới) | | | |

Trạng thái: ✅ đúng hạn · ⚠️ trễ ≤ 1 ngày · 🔴 trễ > 1 ngày (báo Manager ngay) · ⏳ đang làm
