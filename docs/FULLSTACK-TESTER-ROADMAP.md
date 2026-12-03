# LỘ TRÌNH TESTER FULL-STACK — Linea QA (v4 · AI-first)

> **Phiên bản:** 4.0 · **Chốt:** 03/12/2026 · v4 đổi **cách chia việc** (§0); nội dung kỹ thuật §1–§8 giữ nguyên từ v3
> **Lịch từng ngày:** `TESTING-COMPASS.md` §7 · **Gantt + Plan vs Actual:** `PROJECT-PLAN.md`
> **Thời gian đọc:** khoảng 15 phút. Đọc 1 lần, sau đó chỉ tra §3 (vòng lặp module) và §4 (template).

---

## 0. Mô hình làm việc v4: AI-first (chốt 03/12/2026)

### 0.1 Vì sao đổi
Ở dự án thật năm 2026, AI (harness + skill + agent) đã làm phần lớn việc **soạn**: story, test case, script, báo cáo. Một dự án e-commerce cỡ Linea có thể chỉ cần 1–2 tester. Thứ AI **chưa thay được**, và là lý do công ty vẫn trả lương cho tester:
1. **Kiểm chứng** output của AI: thiếu case, sai spec, "bịa" dữ liệu.
2. **Quan sát app thật**: chạy, nhìn, nghi ngờ, tái hiện bug.
3. **Quyết định**: severity/priority, rủi ro nào chấp nhận, Go/No-Go.
4. **Điều phối AI**: viết yêu cầu rõ, dựng harness (CLAUDE.md, skill, agent).

→ Mục tiêu 30 ngày: trở thành **"QA điều phối AI" có nền tảng vững**. Tuy vậy, phỏng vấn ở VN vẫn kiểm tra tay (viết test case tại chỗ, severity vs priority), nên luôn giữ **20% luyện tay không AI**.

### 0.2 Chia việc
| Việc | Claude (Mentor + AI engineer) | Thong (QA điều phối AI) |
|---|---|---|
| Story, AC, câu hỏi làm rõ, trả lời PO | ✅ soạn hết | Đọc walkthrough, **giải thích lại** 2 điểm |
| Test case (Qase CSV import), kỹ thuật EP/BVA/DT/ST | ✅ soạn hết | **Review** theo checklist, ghi ≥ 3 phát hiện, import Qase |
| Chạy test trên app, quan sát | Hướng dẫn từng bước | ✅ **tự chạy**, chụp bằng chứng |
| Bug report | Nháp từ ghi chú/ảnh của Thong | ✅ **xác nhận tái hiện**, chốt severity, log Jira |
| Postman, SQL, Playwright, CI | ✅ viết hết, có comment | **Chạy, đọc hiểu, sửa 1 lỗi** mỗi bài |
| Test Plan, Summary Report, Go/No-Go | ✅ soạn | Duyệt số liệu, **ký quyết định** |
| AI QA harness (`.claude/` skill + agent) | ✅ dựng cùng (Sprint 3) | Dùng thật, ghi "AI sai ở đâu" |
| Luyện phỏng vấn | Ra đề, chấm | ✅ **làm tay, không AI** |

### 0.3 Vòng lặp mỗi module (thay §3 cũ)
| # | Bước | Ai | Đầu ra |
|---|---|---|---|
| 1 | Story + AC + clarification + PO trả lời → story baseline | Claude | `docs/stories/`, `docs/clarifications/` |
| 2 | Test case kèm kỹ thuật + traceability | Claude | CSV để **import Qase** |
| 3 | Review test case theo checklist | **Thong** | ≥ 3 phát hiện trong walkthrough |
| 4 | Chạy test trên app thật | **Thong** | Qase run + ảnh bằng chứng |
| 5 | Bug: Claude nháp → Thong xác nhận, chốt severity | Cả hai | Jira |
| 6 | Walkthrough: bối cảnh → các bước → vì sao → insight thật → câu phỏng vấn | Claude viết, **Thong đọc và trả lời** | `docs/walkthroughs/W<n>-*.md` |

### 0.4 Một ngày của Thong (~6 giờ)
| Tỉ lệ | Việc |
|---|---|
| 20% | Đọc walkthrough (học trước) |
| 30% | Review output của AI, ra quyết định |
| 30% | Chạy test trên app, log bug |
| 20% | Luyện tay không AI: 1 bài nhỏ / ngày (ví dụ viết 5 case tại chỗ) |

### 0.5 Thay đổi theo Sprint
| Sprint | Giữ (như Compass §7) | Thêm / đổi |
|---|---|---|
| S1 · 02–10/12 | M1 → M5 → M6 → M8 → M9, Test Run #1 | Claude soạn test case; Thong review + chạy. Còn dư giờ thì thêm **M10 Trả hàng** |
| S2 · 11–17/12 | Postman + Newman, SQL | Claude viết collection + SQL; Thong chạy, đối chiếu DB |
| S3 · 18–25/12 | Playwright + CI | **AI QA harness**: skill `story-review`, `testcase-from-ac`, `bug-report` + agent reviewer trong `.claude/`: điểm nhấn CV |
| S4 · 26–31/12 | Summary, Go/No-Go, README, video, mock interview | README có mục **"How I run QA with AI"** + bảng "AI sai ở đâu" |

---

## 1. "Tester full-stack" là gì, và cần bao nhiêu là đủ cho intern/fresher

*Full Stack Testing* (FST Ch1) liệt kê **10 kỹ năng**: manual exploratory, automated functional, continuous testing, data, visual, security, performance, accessibility, cross-functional (CFR), mobile.
**Tester full-stack không phải người giỏi đều 10 kỹ năng.** Đó là người **nhìn được chất lượng ở mọi tầng của hệ thống** và biết bug nằm ở tầng nào.

Linea có đúng các tầng đó:

```
┌───────────────────────────────────────────┐
│ YÊU CẦU   requirement/, api-specification/ │ ← Static testing, câu hỏi làm rõ, AC
├───────────────────────────────────────────┤
│ UI        React · localhost:8080           │ ← Test design, exploratory, GUI checklist, Playwright
├───────────────────────────────────────────┤
│ API       Express · localhost:3001/api     │ ← Postman, Newman
├───────────────────────────────────────────┤
│ DATA      PostgreSQL · linea_test          │ ← SQL kiểm tra dữ liệu
├───────────────────────────────────────────┤
│ PIPELINE  GitHub Actions                   │ ← CI chạy API test + E2E
└───────────────────────────────────────────┘
  QUY TRÌNH: Jira · Scrum · Git/PR · bug lifecycle · severity/priority · AI-assisted
```

**Độ sâu mục tiêu sau 30 ngày:**

| Mức | Tầng / kỹ năng | Nghĩa là |
|---|---|---|
| 🟢 **Sâu** (làm được khi phỏng vấn live) | Yêu cầu · UI manual · API (Postman) · Data (SQL) · Quy trình (Jira, bug) | Tự làm từ đầu, giải thích được vì sao |
| 🟡 **Biết làm** | Playwright cơ bản · CI | Viết và đọc được 5–8 test, sửa được khi đỏ |
| ⚪ **Đã demo** | Performance · Security · Accessibility | Đã chạy 1 lần, nói được KPI/kết quả, không đi sâu |
| ❌ **Không học** | Mobile, visual regression, chaos, IoT/blockchain | Không xuất hiện trong JD intern/fresher |

> 💡 **Kinh nghiệm nghề:** Khi phỏng vấn fresher, người ta hiếm khi hỏi bạn *biết bao nhiêu tool*. Họ hay hỏi *"bug này bạn tìm ở tầng nào, chứng minh bằng gì"*. Ví dụ: tổng tiền trên UI sai → gọi API xem response đúng không → query DB xem dữ liệu lưu đúng không. Trả lời được câu đó là đã "full-stack" ở mức fresher.

---

## 2. Thị trường VN yêu cầu gì → bạn chứng minh bằng gì

Tổng hợp từ tin tuyển intern/fresher/junior tester năm 2026 (ITviec, TopDev, JobsGO, trang tuyển dụng công ty; xem Nguồn ở cuối).

| Yêu cầu hay gặp trong JD | Mức | Bằng chứng trong repo này | Sprint |
|---|---|---|---|
| Viết test case/checklist **từ requirement**, có case biên và case âm | Bắt buộc | `test-cases/M*.csv` (có cột kỹ thuật thiết kế) | S1 |
| Log bug, theo dõi **bug lifecycle**, phân biệt **severity vs priority** | Bắt buộc | Jira `LQ` + `bug-reports/BUG-*.md` | S1 → S4 |
| Hiểu SDLC/STLC, làm việc theo **Agile/Scrum** | Bắt buộc | Sprint board, 4 Sprint Review, tag mỗi Sprint | S1 → S4 |
| Đọc hiểu tài liệu **tiếng Anh** | Hay gặp | Test case và bug report viết bằng tiếng Anh | S1 → |
| **Postman** / Swagger | Rất hay gặp | `api/` collection + Newman HTML report | S2 |
| **SQL** cơ bản để kiểm tra dữ liệu | Rất hay gặp | `sql/*.sql`, mỗi câu có comment quy tắc nghiệp vụ | S2 |
| Automation cơ bản (Playwright/Selenium) | Lợi thế | `e2e/` dùng POM | S3 |
| CI/CD | Lợi thế | `.github/workflows/` + badge xanh | S3 |
| Dùng **AI tool** để tăng năng suất | Lợi thế, đang tăng | `ai-assisted/M*-gap.md` (AI bỏ sót gì / tôi bỏ sót gì) | S1 → S3 |
| Kinh nghiệm test **e-commerce** | Điểm cộng | Toàn bộ dự án Linea | — |
| JMeter/k6, security | Hiếm ở mức fresher | `perf/` 1 báo cáo nhỏ | S3 (nửa ngày) |

> 💡 **Kinh nghiệm nghề:** Nhiều công ty outsource ở VN nhận test case và bug report bằng **tiếng Anh**. Viết bằng tiếng Anh ngay từ S1 vừa luyện ngoại ngữ, vừa giúp portfolio đọc được với cả công ty nước ngoài. Câu ngắn, thì hiện tại: *"Login fails with valid credentials after password reset."*

---

## 3. Vòng lặp mỗi module (v3 – đã thay bằng §0.3)

Mỗi module M1, M5, M6, M8, M9 đi đúng 9 bước này. Đây là **phần quan trọng nhất** của tài liệu.

| # | Bước | Ai làm | Đầu ra (vào repo) | Thời lượng | Cơ sở |
|---|---|---|---|---|---|
| 1 | **PO giao user story + AC** (Given/When/Then), dựa trên `requirement/` + `api-specification/` | Mentor (vai PO) | Jira Story + `docs/stories/M*.md` | — | ISTQB 4.5 |
| 2 | **Static review → câu hỏi làm rõ.** Đọc AC, tìm chỗ mơ hồ, thiếu, mâu thuẫn. Gửi PO ≥ 5 câu | **Intern** | `docs/clarifications/M*.md` (câu hỏi · trả lời PO · quyết định) | 30–45' | ISTQB Ch3, bài 11 |
| 3 | **Đọc knowledge doc ngắn** (chỉ kỹ thuật cần cho module đó) | Mentor viết, Intern đọc | `docs/knowledge/K*-*.md` | ≤ 15' | Bài 04–08 |
| 4 | **Thiết kế test case** từ AC đã chốt. Mỗi case ghi rõ kỹ thuật (EP/BVA/DT/ST/UC/Error guessing) và AC nó cover | **Intern** | Qase suite → export `test-cases/M*.csv` | 1.5–2h | ISTQB 4.2, 4.4 |
| 5 | **AI-assisted:** đưa cùng AC cho AI sinh bản nháp → so với bản của mình | **Intern** | `ai-assisted/M*-gap.md` | 30' | FST Ch3 (AI tools) |
| 6 | **Chạy test** trên app (Test Run trên Qase, ghi commit hash app) | **Intern** | Qase run → `evidence/` | 1–2h | ISTQB 5.3 |
| 7 | **Log bug** lên Jira theo mẫu §4 | **Intern** | Jira Bug + `bug-reports/BUG-*.md` (bug nổi bật) | theo số bug | ISTQB 5.5 |
| 8 | **Mentor review khắt khe** → sửa → PR → squash merge | Mentor review, Intern sửa | PR merged | 30' | — |
| 9 | **1 câu phỏng vấn** gắn với việc vừa làm | Intern trả lời | ghi vào `learning-log.md` | 10' | — |

**Mẫu bảng AI-assisted (bước 5)** — `ai-assisted/M1-gap.md`:

| Loại | Case | Vì sao bị bỏ sót | Bài học |
|---|---|---|---|
| AI có, tôi thiếu | Email có khoảng trắng đầu/cuối | Tôi chỉ nghĩ đến định dạng sai | Thêm "trim" vào checklist error guessing |
| Tôi có, AI thiếu | Rate limit 10 lần/15 phút | AI không đọc ERROR-CODES.md | AI chỉ biết những gì mình đưa cho nó |
| AI sai | AI cho mật khẩu 6 ký tự là hợp lệ | AI đoán, spec ghi 8 | **Luôn kiểm chứng AI bằng spec** |

> 💡 **Vì sao viết trước rồi mới hỏi AI?** Nếu hỏi AI trước, bạn sẽ bị "neo" vào bản của AI và không luyện được tư duy. Nhà tuyển dụng cũng hay hỏi: *"AI viết test case được rồi, công ty cần bạn làm gì?"* Câu trả lời nằm ngay trong bảng này: bạn là người **kiểm chứng và lấp lỗ hổng**.

---

## 4. Template của khoá học dùng ở đâu

| Template (Project → `Template/`) | Dùng ở | Điều chỉnh cho giống công ty |
|---|---|---|
| **Test Plan Template.docx** (RUP) | `docs/01-test-plan.md`, ngày D3 | Bản gốc khoảng 35 trang, thực tế Agile chỉ cần **1–2 trang**. Giữ các mục: 1.2 Scope · 3 Target Test Items · 4 Inclusions/Exclusions · 5 Test Approach · 6 Entry/Exit · 7 Deliverables · 9 Environment · 12 Risks |
| **Test Cases template-v1.1.xlsx** | Bước 4 (Qase) | Giữ cột của template (Feature ID, Test case ID, Description, Steps, Expected, Actual, Status, Tester, Date, Remark). Làm trên **Qase**, các cột bổ sung (Technique, AC Ref) đưa vào **tag**; repo chỉ lưu CSV export. Chi tiết: `docs/TEMPLATES.md` §2.1 |
| **Test Report template-v1.1.xlsx** (sheet *Bug report*) | Bước 7 | Template chỉ có Title, Description, Severity High/Low. Ở công ty, bug **thiếu bước tái hiện sẽ bị Dev trả lại**. **Thêm:** `Steps to Reproduce`, `Expected`, `Actual`, `Priority`, `Environment + build (commit hash)`, `Evidence` |
| **Test Summary Report template.xlsx** | Sprint Review 1 (D9) và báo cáo cuối (D25) | Giữ công thức Coverage. Map severity: Fatal = S1 · Serious = S2 · Medium = S3 · Cosmetic = S4 |
| **Web GUI Checklist template.xlsx** | D9: checklist 3 trang (Trang chủ · Danh mục · Chi tiết sản phẩm) | Bỏ checkpoint không áp dụng được (ví dụ "màu nền tối"), ghi N/A + lý do |

---

## 5. Đọc gì, khi nào (mentor tóm tắt thành knowledge doc, bạn không cần đọc cả chương)

| Sprint | ISTQB CTFL v4.0.1 | Full Stack Testing | Bài giảng |
|---|---|---|---|
| **S1** Manual | Ch3 Static · 4.2 EP/BVA/DT/ST · 4.4 Experience-based · 4.5 User story, AC · 5.5 Defect | Ch2 Exploratory | 03 Test doc · 04 Domain · 05 Decision Table · 06 State Transition · 07 Use Case · 08 All-pairs · 11 Static |
| **S2** API + Data | 5.3 Metrics (đọc lướt) | Ch2 bài tập API · Ch3 Service tests · **Ch5 Data/SQL** · Ch7 chỉ phần STRIDE + IDOR | — |
| **S3** Automation + CI | Ch6 Tools · 2.2 Test levels/Pyramid | **Ch3** UI tests + antipatterns · **Ch4** CI · Ch8 chỉ phần KPI · Ch9 Lighthouse | 10 Automation |
| **S4** Release | 5.1–5.3 Plan, Metrics, Report | Ch12 First principles | 02 STLC (ôn) |

**Không học sâu:** bài 09 White-box (chỉ ôn câu hỏi phỏng vấn *statement vs branch coverage*) · FST Ch6, 10, 11, 13.

---

## 6. Cắt gì so với roadmap v2, và vì sao

Theo quy tắc **"bị trễ thì giảm phạm vi"** (PROJECT-PLAN §3), dựa trên mức độ xuất hiện trong JD fresher:

| Bỏ / dời | Lý do | Nếu còn thời gian |
|---|---|---|
| Vitest unit test + coverage (repo app) | Unit test là việc của Dev; JD fresher tester gần như không yêu cầu | S4, sau mock interview |
| TestRail trial | Qase đủ chứng minh kỹ năng quản lý test case | Không làm |
| k6 race condition, OWASP ZAP | Vượt mức fresher, tốn ngày | Không làm |
| Git drill bisect, rebase -i, undo | Hiếm khi được hỏi | Tự luyện cuối tuần |
| D2 Pyramid, D3 Static review thành ngày riêng | Static review chuyển thành **bước 2 của mọi module** (sát thực tế hơn); Pyramid gộp vào S3 | — |
| Đọc source code để thiết kế test | Đổi sang **black-box** từ SRS/AC | Chỉ dùng repo app để dựng môi trường |

---

## 7. Nhịp một ngày

```
Đầu ngày   "Bắt đầu ngày mới"  → mentor tóm trạng thái + giao việc
15'        Đọc knowledge doc
~70%       Tự làm (câu hỏi, test case, chạy test, bug, script)
           Gửi sản phẩm → mentor review khắt khe → sửa
           Branch → commit → PR → squash merge · cập nhật thẻ Jira
10'        Trả lời 1 câu phỏng vấn
Cuối ngày  "Tui hết làm nổi nữa rồi" → Daily Report + handoff
```

---

## 8. Checklist "sẵn sàng phỏng vấn" (tự chấm ở D28)

- [ ] Viết 15 test case cho màn hình đăng nhập trong 20 phút, có ít nhất 8 case âm/biên
- [ ] Giải thích severity vs priority bằng 2 ví dụ trên Linea
- [ ] Kể 1 bug theo **STAR** (Situation, Task, Action, Result), có link Jira
- [ ] Trong Postman: login → lưu token tự động → gọi API cần auth → viết 3 assertion
- [ ] Viết câu SQL JOIN để kiểm tra tồn kho sau khi đặt hàng
- [ ] Đọc 1 test Playwright, giải thích locator và vì sao không dùng `waitForTimeout`
- [ ] Mô tả pipeline CI: chạy khi nào, chạy gì, đỏ thì xử lý ra sao
- [ ] Nói được "AI giúp gì / AI sai gì" bằng ví dụ thật từ `ai-assisted/`

---

## Nguồn
- Tin tuyển dụng: [ITviec – Software Tester (Postman, SQL)](https://itviec.com/it-jobs/software-tester-postman-sql-bao-hiem-truc-tuyen-ibaohiem-4318) · [ITviec – Software Tester (Jira, Postman)](https://itviec.com/viec-lam-it/software-tester-jira-postman-cong-ty-tnhh-teenup-1454) · [SmartOSC – QC Fresher](https://careers.smartosc.com/?p=32764) · [JobsGO – Junior Tester](https://jobsgo.vn/viec-lam/junior-tester-27833120722.html) · [Tuổi Trẻ Việc làm – IT Tester](https://vieclam.tuoitre.vn/en/search-job/it-tester.35C7E69A.html) · [One Mount – QC Engineer Intern/Fresher](https://careerportal.vinuni.edu.vn/job/one-mount-ctv-qc-engineer-internfresher-15080)
- ISTQB CTFL Syllabus v4.0.1 · Gayathri Mohan, *Full Stack Testing* (O'Reilly, 2022) · bài giảng 02–11 · template trong Project "Software Testing"
