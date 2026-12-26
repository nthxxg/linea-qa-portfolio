# 02 · Playbook kiểm thử E2E: Linea Jewelry

> **Tài liệu sống:** được cập nhật trong PR cuối của mỗi module (CLAUDE.md rule 11). Lần cập nhật: **26/12/2026**, sau Sprint Review 4.
> **Mục đích:** ghi lại **quy trình đã thực sự làm** trên Linea theo 6 phase của STLC (slide 02 *Software Testing Life Cycle*, slide 03 *Test documentation*), mỗi bước kèm ví dụ thật, lỗi đã gặp và câu hỏi phỏng vấn.
> **Không thay thế:** `TESTING-COMPASS.md` (quy ước, Definition of Done), `01-test-plan.md` (kế hoạch chính thức), Jira/Qase (dữ liệu thật). Tài liệu này chỉ **dẫn link** tới các nguồn đó, không chép lại.

## Mục lục

> File `.md` không có số trang, nên mỗi mục dùng **số mục (§)** cố định và **thời gian đọc** ước tính. Bấm vào tên mục để nhảy tới. Trong Obsidian, bật plugin *GFM Heading Links* để link chạy giống trên GitHub (xem §0).

- [§0 Cách dùng](#0-cách-dùng) · 1 phút: bắt đầu từ đâu, câu hỏi nào thì đọc file nào
- [§1 Vòng lặp một module](#1-vòng-lặp-một-module-bản-thực-tế-sau-m1--m9) · 2 phút: nhìn toàn cảnh 6 phase, mỗi phase ra sản phẩm gì, ai làm
- [§2 Sáu phase STLC](#2-6-phase-lý-thuyết--làm-ở-linea--lỗi-hay-gặp--phỏng-vấn): làm từng phase thế nào trên Linea
  - [§2.1 Requirement analysis](#21-phase-1--requirement-analysis) · 2 phút: tài liệu sơ sài → tìm rủi ro, khám phá app, hỏi PO, viết AC
  - [§2.2 Test planning](#22-phase-2--test-planning) · 2 phút: ít thời gian → chọn phạm vi theo rủi ro, ước lượng point, ghi quyết định
  - [§2.3 Test case design](#23-phase-3--test-case-design) · 2 phút: điều kiện nào dùng kỹ thuật nào; review và import case do AI viết
  - [§2.4 Environment setup](#24-phase-4--environment-setup) · 2 phút: dữ liệu test bị lệch, kết quả không lặp lại được
  - [§2.5 Test execution](#25-phase-5--test-execution) · 2 phút: chấm Pass/Fail, đối chiếu DB bằng SQL, tái hiện và log bug
  - [§2.6 Test cycle closure](#26-phase-6--test-cycle-closure) · 2 phút: khi nào xong một chu kỳ: regression, export, PR, report
- [§3 Case study theo module](#3-case-study-theo-module-số-liệu-thật) · 2 phút: ví dụ thật M1, M5, GUI, M6, M8, API, sửa bug D26, Run #6, M9, Playwright, CI, M10, Performance, Run #9 và tổng kết từng sprint
- [§4 Full-stack](#4-full-stack-các-tầng-test-theo-sách-full-stack-testing) · 1 phút: tầng test nào đã làm, tầng nào sắp làm
- [§5 Sổ tay sai lầm](#5-sổ-tay-sai-lầm-đã-gặp) · 2 phút: lỗi đã mắc và cách tránh, đọc trước phỏng vấn
- [§6 Nhật ký cập nhật](#6-nhật-ký-cập-nhật) · 1 phút: tài liệu đã thêm gì sau mỗi module

---

## 0. Cách dùng
1. Bắt đầu một module mới: đọc **§1 (vòng lặp)**, rồi đọc phase đang làm ở **§2**.
2. Cần ví dụ: xem **§3 case study**. Mọi con số đều lấy từ Jira, Qase export hoặc learning log.
3. Trước phỏng vấn: đọc lại các ô **Phỏng vấn** và **§5 sổ tay sai lầm**.
4. **Đọc bằng Obsidian:** mở repo làm vault. Link trong mục lục dùng kiểu GitHub (`#ten-muc`), Obsidian mặc định không hiểu kiểu này. Cách xử lý: *Settings → Community plugins → Browse* → cài **GFM Heading Links** → Enable. Nếu không muốn cài plugin, dùng bảng **Outline** ở thanh bên phải (danh sách tiêu đề tự động, bấm để nhảy tới).

| Cần gì | Đọc ở đâu |
|---|---|
| Quy ước tên, severity, Definition of Done | [TESTING-COMPASS](TESTING-COMPASS.md) §5, §8 |
| Điều kiện vào/ra một chu kỳ test | [Test Plan](01-test-plan.md) §6.2 |
| Ai làm gì giữa AI và tester | [Roadmap](FULLSTACK-TESTER-ROADMAP.md) §0.2 |
| Kế hoạch và quyết định của sprint | [S2-planning](reports/S2-planning.md), [S3-planning](reports/S3-planning.md), [S4-planning](reports/S4-planning.md) (mỗi sprint 1 file) |
| Lý thuyết kỹ thuật thiết kế case | slide 04–08 (thư mục knowledge của project) + ISTQB CTFL v4.0.1 chương 4 |

[Về mục lục](#mục-lục)

---

## 1. Vòng lặp một module (bản thực tế sau M1 → M9)
Slide 02 chia STLC thành 6 phase. Ở Linea, mỗi module (M1 Auth, M5 Cart, M6 Checkout…) đi trọn 6 phase trong khoảng 2–3 ngày. Quy trình này **chi tiết hơn** vòng 6 bước của ROADMAP §0.3, vì đã bổ sung thêm bảng rủi ro, khám phá, SQL và regression sau thực tế M5–M6.

| Phase STLC | Bước ở Linea | Đầu ra | Ai |
|---|---|---|---|
| 1. Requirement analysis | 1.1 Khám phá theo charter · 1.2 Bản đồ chức năng FE / BE / DB, hai bên chốt (D69) · 1.3 ≤ 5 câu hỏi A/B cho PO · 1.4 Story + AC trên Jira | Bản đồ chức năng, bug ứng viên, story | Thong khám phá, AI điền bản đồ, Thong chốt |
| 2. Test planning | Ước lượng point, chọn P1 theo rủi ro, ghi quyết định | `S<n>-planning.md`, Jira sprint | Cả hai, Thong chốt |
| 3. Test case design | Chọn kỹ thuật → viết case (CSV) → Thong review → import Qase | Suite Qase `LINEA-xxx` | AI viết, Thong review |
| 4. Environment setup | `linea_test`, tài khoản `qa_*`, bảng dữ liệu test, SQL kiểm dữ liệu trước Run (rule 12: đủ × 2 + 1, bước 1 của mỗi case = Data check) | `test-data.md`, kết quả smoke | Thong |
| 5. Test execution | Run trên Qase → SQL trước/sau → tái hiện → log bug | Run export, bug Jira | Thong chạy, AI nháp bug |
| 6. Test cycle closure | Kiểm điều kiện kết thúc → case regression → export → PR → Done | PR merge, Jira Done | Thong, AI hỗ trợ |

**Ba nguyên tắc xuyên suốt** (rút ra từ Sprint 1):
- **Nhiều nguồn sự thật (multi-oracle):** tài liệu app chỉ đúng khoảng 40% (Thong, 06/12). Kết quả mong đợi đến từ **quyết định PO + kỳ vọng người dùng**, không chép từ code (CLAUDE.md rule 5).
- **Giao diện đúng chưa chắc dữ liệu đúng:** luôn đối chiếu bằng SQL (FST Ch5 *Data testing*).
- **Chưa tái hiện được thì chưa log bug** (Test Plan §6.2.2).

[Về mục lục](#mục-lục)

---

## 2. 6 phase: lý thuyết → làm ở Linea → lỗi hay gặp → phỏng vấn

### 2.1 Phase 1 · Requirement analysis
**Slide 02 nói:** phân tích yêu cầu để hiểu phạm vi, hỏi stakeholder khi chưa rõ, nhận diện rủi ro, lập Requirements Traceability Matrix. **ISTQB:** 3.1–3.2 (static testing, review), 4.4.2 (exploratory), 4.5 (user story, AC), 5.2 (risk).

**Làm ở Linea:**
1. **Bảng rủi ro (gray-box):** Mentor đọc docs và code của module, ghi những chỗ dễ sai. Ví dụ M6: phí ship do client gửi lên và server tin luôn; FE giới hạn giảm tối đa của voucher nhưng BE thì không; số điện thoại chỉ kiểm "không rỗng".
2. **Khám phá theo charter (30–45 phút, mẫu Compass §12.3):** Thong dùng app thật, ghi lại *làm gì, thấy gì, mã đơn*. Mentor chỉ phân loại kết quả, không đoán thay.
3. **Câu hỏi A/B cho PO (≤ 5 câu):** mỗi câu có 2 lựa chọn và một đề xuất. Câu trả lời được ghi vào bảng quyết định của sprint (ví dụ D9: *trim khoảng trắng trước, chỉ toàn dấu cách = rỗng; SĐT = 10 số, bắt đầu bằng 0*).
4. **Story + AC trên Jira** theo mẫu Connextra + Given/When/Then, 3–7 AC, tiếng Anh dễ đọc (ví dụ LQ-45, 7 AC).

**Bản đồ chức năng (feature map), bắt buộc trước khi viết case từ 26/12 (D69):** M1 đến M10 bắt đầu bằng bảng rủi ro do Mentor viết. Cách đó làm sót edge case, nên từ module tiếp theo làm theo thứ tự:
1. **Thong khám phá app trước** (45 phút), ghi lại điều đã thấy.
2. **Mentor đọc code và DB, điền bảng** dưới đây cho từng chức năng.
3. **Hai bên cùng soát.** Chỗ lệch giữa FE, BE, DB là câu hỏi cho PO, chưa phải bug.
4. Mỗi edge case phải có **một test case hoặc một lý do bỏ qua**. Chốt xong mới viết case.

Ví dụ thật: ô "Số tiền hoàn" của M10, lúc chưa sửa LQ-90 và LQ-91.

| Hỏi | Trả lời |
|---|---|
| FE cho làm gì? | Điền sẵn tổng tiền đơn (gồm cả phí ship), chỉ chặn số ≤ 0 |
| BE kiểm gì? | Không kiểm số tiền |
| DB lưu gì? | Số tiền hoàn trong `return_requests`; tồn kho được cộng lại |
| Lệch ở đâu? | Không nơi nào chặn hoàn nhiều hơn số khách đã trả |
| Hỏi PO | Tối đa bao nhiêu? (D49) Có hoàn phí ship không? (D50) |
| Edge case → case | Tối đa + 1đ → LINEA-235 · số điền sẵn → LINEA-234 · đơn miễn phí ship → LINEA-248 · gọi API với số 0, số âm, chữ → chưa có case, đã ghi là khoảng trống |

Dòng cuối cho thấy ích lợi của bảng: chỗ chưa test hiện ra ngay, thay vì bị quên.

**Lỗi hay gặp:** coi tài liệu app là chân lý · hỏi tester về logic bên trong app (thay vào đó: đọc code hoặc đưa 1 câu SQL) · viết AC trước khi hỏi.
**Insight thực tế:** charter #1 của M6 tìm ra 2 bug **trước khi viết case** (LQ-46, LQ-47). Đây là *shift left*: lỗi phát hiện càng sớm thì sửa càng rẻ (ISTQB 2.1.5).

> **Phỏng vấn:** *"Tài liệu yêu cầu chỉ có một dòng 'giỏ hàng'. Bạn bắt đầu test thế nào?"*
> Gợi ý: khám phá app thật theo charter, lập danh sách rủi ro, hỏi PO bằng câu hỏi đóng (A/B), viết AC rồi mới thiết kế case.

### 2.2 Phase 2 · Test planning
**Slide 02 nói:** xác định mục tiêu và phạm vi, chiến lược, môi trường, ước lượng thời gian, mốc bàn giao, vai trò. **ISTQB:** 5.1 (test plan, entry/exit criteria, estimation, prioritization), 5.2 (risk-based testing).

**Làm ở Linea:**
1. **Test Plan tổng** (`01-test-plan.md`): cập nhật **từng mục** ở mỗi Sprint Review, không chỉ sửa ngày (rule 9).
2. **Bản ghi sprint** (`reports/S2-planning.md`): đầu vào, khoảng trống, bảng quyết định (ai quyết), mục tiêu, backlog có point, kế hoạch theo ngày, rủi ro (rule 10).
3. **Ước lượng:** story point Fibonacci, 1 point ≈ 2–3 giờ. Sprint 2 có 23 point. Đến 13/12, khi biết Thong có 5 giờ/ngày, kế hoạch được cắt lại thành **Day plan v2**.
4. **Ưu tiên theo rủi ro:** chỉ chạy P1 cho M6/M8 (D3). Có sẵn thứ tự cắt khi trễ: IDOR → API M6.
5. **Sprint sau No-Go** ([S3-planning](reports/S3-planning.md), 18/12): đưa việc sửa bug critical vào sprint như một task có point (D30), rồi lên lịch ngay **Run xác nhận + hồi quy** (Run #6, D34) trước khi làm module mới.

**Lỗi hay gặp:** chồng việc trễ hạn lên sprint sau mà không lập lại kế hoạch · không ghi ai quyết định.
**Insight thực tế:** Sprint 1 dự kiến làm M1, M5, M6, M8, M9 nhưng chỉ xong M1 + M5 (M1 mất 4 ngày, M5 mất 3 ngày). Vì vậy Sprint 2 đo **velocity** bằng point.

> **Phỏng vấn:** *"Sắp hết thời gian mà còn 40% case chưa chạy. Bạn làm gì?"*
> Gợi ý: chạy theo thứ tự rủi ro (P1 trước), báo rõ phần chưa phủ trong report, đề xuất phạm vi còn lại cho sprint sau.

### 2.3 Phase 3 · Test case design
**Slide 02 nói:** thiết kế case, tạo dữ liệu test, cập nhật traceability. Mỗi case gồm input, các bước, kết quả mong đợi. **Kỹ thuật:** slide 04 Domain (EP + BVA), 05 Decision table, 06 State transition, 07 Use case, 08 All-pairs. **ISTQB:** 4.2, 4.4.

**Chọn kỹ thuật theo loại điều kiện** (cách đã dùng ở [W1](walkthroughs/W1-m1-test-design.md)):

| Loại điều kiện | Kỹ thuật | Ví dụ ở Linea |
|---|---|---|
| Dữ liệu có khoảng, có định dạng | EP + BVA | M1 username 3–30 ký tự; M6 SĐT 9/10/11 số |
| Một luồng nghiệp vụ | Use case (basic + alternate flow) | M6 đặt hàng COD: thành viên, khách vãng lai |
| Nhiều điều kiện kết hợp | Decision table | M8 voucher (14/12) |
| Vòng đời trạng thái | State transition | M1 trạng thái tài khoản; M9 đơn hàng (8 trạng thái, Sprint 3) |
| Lỗi đoán được, bảo mật | Error guessing | M1 dò tài khoản qua thông báo lỗi |

**Làm ở Linea:**
1. Mentor viết file CSV để import vào Qase, mỗi case gắn tag `tech-<kỹ thuật>` và `<story>-AC<n>` (TEMPLATES §2.1). Dữ liệu viết dạng biến `{customer_a}`.
2. **Thong review** từng lô ≤ 10 case (bảng: ID | kiểm gì | input | mong đợi) và ghi phát hiện. Ví dụ ở M1, review tìm ra 4 lỗi trong bộ 62 case.
3. Import vào Qase và kiểm lại cây suite. Mỗi bước có SQL phải **ghi nguyên câu lệnh + 1 dòng giải thích**.

**Lỗi hay gặp:** bước điền sẵn giá trị hợp lệ cho chính trường đang test (M1) · mong đợi ghi mã HTTP mà tester chạy trên giao diện không thấy được (M1) · import tạo suite trùng tên (M6, 12/12) · bước Qase không phải chuỗi JSON nên import lỗi (13/12).
**Edge case nằm ở story hay ở test case?** (14/12, M8) Hỏi: *"kết quả mong đợi đã suy ra được từ AC chưa?"* Chưa (cần PO quyết, ví dụ voucher cố định lớn hơn tiền hàng) thì đưa vào **AC** hoặc Open question. Rồi (ví dụ đơn đúng bằng mức tối thiểu, hết hạn đúng giờ, bấm áp mã 2 lần) thì chỉ là **test case** sinh ra từ BVA và edge-case sweep, gắn tag `edge-*`. Story giữ ngắn (3–7 AC), còn edge case nằm trong bộ case.

**Skill và domain reference là 2 lớp khác nhau** (14/12): skill `testcase-design-from-ac` chứa **cách làm** chung cho mọi lĩnh vực (chọn kỹ thuật, edge-case sweep 9 nhóm, quality gate). File domain reference (skill gọi là `references/domain-<lĩnh vực>.md`) chứa **kiến thức riêng** của lĩnh vực (rủi ro lớn, lỗi hay gặp, edge case đặc thù). Linea dùng [03-domain-ecommerce.md](03-domain-ecommerce.md), viết từ Compass §3 và bug thật LQ-25..52. Thiếu file này thì AI chỉ sinh được case chung chung. Lý do có bước này: 11 case P1 của M6 chỉ bắt được 3/7 bug, 4 bug còn lại do khám phá tìm ra (LQ-49..52).

**Insight thực tế:** 42/62 case M1 là case âm. Bug thật nằm ở đường âm và đường biên nhiều hơn "happy path".

> **Phỏng vấn:** *"AI viết 62 case, bạn có 45 phút để review. Bạn soi case nào trước?"*
> Gợi ý: P1, case phụ thuộc cách hiểu spec, và case khó chạy trên môi trường.

### 2.4 Phase 4 · Environment setup
**Slide 02 nói:** chuẩn bị phần cứng, phần mềm, dựng môi trường, chạy smoke test để xác nhận sẵn sàng. **ISTQB:** 1.4.1 (test implementation), Compass §6.

**Làm ở Linea:**
1. Chỉ test trên DB local **`linea_test`** (kết nối DBeaver màu xanh), **không bao giờ** dùng Neon.
2. Tài khoản `qa_*`; khách vãng lai dùng Gmail `+alias`. Trong Qase, Jira và repo chỉ ghi tên biến, **không ghi email thật**.
3. **Bảng dữ liệu test** (ví dụ M6: `{customer_a}`, `{variant_a}` BT-Piper-Hoop-WHIT, tồn kho ≥ 5) kèm câu SQL kiểm tra trước khi chạy:
   ```sql
   -- Tồn kho của 2 biến thể dùng trong Run (phải ≥ mức yêu cầu)
   SELECT sku, "stockQuantity", "isActive" FROM product_variants
   WHERE sku IN ('BT-Piper-Hoop-WHIT', 'NV-001-6-YELL');
   ```
4. Nạp thêm hàng qua trang admin `/quan-tri/kho-hang` → "Điều chỉnh". Không UPDATE tay trong DB, vì như vậy chỉ sửa 1 bảng và để lệch lịch sử kho.
5. **Giữ nguyên dữ liệu cũ** giữa các Run (D10). Case chỉ đọc đơn mới nhất và so sánh trước/sau.
6. **Kiểm tra sẵn sàng dữ liệu (test data readiness check, CLAUDE.md rule 12, chốt 16/12):** trước mỗi lần chạy, lập bảng *mục dữ liệu · cần bao nhiêu · hiện có · đạt?* từ **một câu SQL**, rồi tester xác nhận mới chạy.
   - **Đủ để retest:** cần = lượng 1 lần chạy dùng × 2 + 1. Ví dụ folder Postman Checkout tạo 5 đơn, nên kho biến thể cần ≥ 11.
   - **Đúng chỗ:** tồn kho và giá tính **theo biến thể**, không theo số tổng của sản phẩm trên trang admin. Giá khách trả = giá KM cấp sản phẩm nếu thấp hơn giá biến thể (`utils/pricing.ts`).
   - **Tồn tại:** kiểm dữ liệu có thật trước khi viết bước cần nó (16/12: DB chưa có đơn của thành viên nào ngoài qa_a, nên test IDOR phải dùng đơn khách).
   - **Không sửa dữ liệu cho vừa điều kiện:** chọn dữ liệu khác. Mọi thay đổi dữ liệu phải thống nhất trước và ghi vào learning-log (ai, sửa gì, trước → sau).
   - **Để ý request làm thay đổi dữ liệu:** Newman Cart (C01, C08) xoá sạch giỏ qa_a, nên sau Newman phải dựng lại điều kiện đầu của case UI (19/12).
7. **Migration và bí mật:** migration DB của bản sửa chỉ chạy trên `linea_test`; Neon chỉ chạy `prisma migrate deploy` khi Thong quyết định trước demo (D32). File `postman/environments/Line_local.environment.yaml` có thể bị Postman ghi secret thật: **không bao giờ commit** khi nó có thay đổi.

**Lỗi hay gặp:** tồn kho của biến thể test giảm dần qua các case · thao tác admin giữa chừng làm hỏng dữ liệu test (xem LQ-50).
**Insight thực tế:** ghi commit hash của app vào mô tả Run trên Qase (Test Plan §6.2.1). Khi dev hỏi "bản nào?", bạn trả lời được ngay.

> **Phỏng vấn:** *"Vì sao không test trên database production?"*
> Gợi ý: test có tính phá huỷ, phải lặp lại được và cô lập; dữ liệu thật của khách không được phép bị ảnh hưởng.

### 2.5 Phase 5 · Test execution
**Slide 02 nói:** chạy case, so sánh thực tế với mong đợi, báo cáo defect. **ISTQB:** 5.5 (defect management), 2.2.3 (confirmation, regression). **FST:** Ch5 Data testing.

**Làm ở Linea:**
1. Tạo Run trên Qase: `Run #<n> – <module> – P<x>`, đánh số liên tục qua các sprint (Run #4 = M6 P1).
2. Mỗi case có bước kiểm DB thì chạy SQL **trước và sau**. Ví dụ lấy đơn mới nhất:
   ```sql
   -- 5 đơn mới nhất: thành viên hay khách, người nhận, các khoản tiền
   SELECT "orderCode", ("userId" IS NOT NULL) AS member, "recipientName", "recipientPhone",
          subtotal, "shippingFee", "discountAmount", "totalAmount", "createdAt"
   FROM orders ORDER BY "createdAt" DESC LIMIT 5;
   ```
   DB lưu giờ **UTC**: cộng 7 tiếng để ra giờ Việt Nam.
3. Case sai → ghi Actual bằng tiếng Anh vào comment của Qase → **Thong tái hiện** → Mentor nháp bug → Thong log lên Jira → *Add defect* trên Qase (dán link Jira).
4. Bug theo mẫu Compass §12.2. Tiêu đề `[Module][FE/BE] hành vi sai`. Label `sev-*` + label module. **Không đặt parent** (D14). Priority ghi trong Description.
5. Một nguyên nhân gốc = một bug, dù làm fail nhiều case. Nếu điều kiện tiên quyết bị chính bug đang test làm hỏng thì case là *Failed*, không phải *Blocked*.
6. **Sau khi dev sửa bug (ISTQB 2.2.3, Run #6 19/12):**
   - **Kiểm thử xác nhận (confirmation testing):** chạy lại đúng case đã tìm ra bug. Case của bug **chưa sửa** (LINEA-161..165) không phải hồi quy: chạy chỉ để ghi "still reproduces".
   - **Phân tích ảnh hưởng (impact analysis):** đọc diff của bản sửa (giá, đồng bộ giỏ, token) để chọn case **từng Passed** quanh code bị sửa. Đó mới là **kiểm thử hồi quy (regression testing)**.
   - **Chạy smoke API trước (Newman):** ô đỏ của bug chưa sửa là **known failures** (đường nền). Chỉ một ô **ngoài** danh sách đó đỏ mới là hồi quy.
   - **Bất thường ngoài Expected:** case vẫn chấm theo Expected của nó (Passed), rồi log **bug riêng** và gắn vào case. Ví dụ LQ-72: bản sửa LQ-55 làm API trả `minOrderValue`, đánh thức một đoạn code ngủ quên nên toast "gỡ mã" hiện sau khi đặt hàng xong. Cùng nguyên nhân đó sửa luôn LQ-60 (*fixed as a side effect*).
   - **Bước đối chứng (control step):** muốn chứng minh "bị chặn" thì phải chứng minh **ngay trước đó vẫn làm được**. Lần kiểm khoá tài khoản đầu tiên ra 401 vì token đã hết hạn 15 phút, nên chưa kết luận được. Lần hai có bước đối chứng (201 → khoá → 200) mới chứng minh được LQ-73.

**Lỗi hay gặp:** lọc SQL theo tên nên bỏ sót đơn (nên lọc theo khoảng thời gian) · case Failed nhưng một bước vẫn đánh Passed (case 159) · severity trên Qase lệch với Jira · tiêu đề bug thiếu tiền tố.
**Insight thực tế:** hỏi **"dòng dữ liệu này từ đâu ra?"**. Một dòng giỏ hàng có `variantId` NULL đã dẫn tới bug LQ-50: xoá biến thể làm mất liên kết của cả 5 đơn cũ. Cách "đi vòng" của admin (xoá rồi tạo lại biến thể vì không xoá được giá khuyến mãi, LQ-49) đã che một bug thứ hai.

**P1 hay High? (14/12)** Hai thang khác nhau cho hai thứ khác nhau. **Priority của bug** dùng P1–P4 theo [Compass §5.3](TESTING-COMPASS.md) (P1 = sửa trước khi phát hành), ghi trong Description vì Jira space này không có field Priority. **Priority của test case** dùng high/medium/low là giá trị có sẵn của Qase (high = chạy trước). Tên khác nhau nhưng ý giống nhau: mức gấp. Còn severity (sev-*) là mức ảnh hưởng, không phải mức gấp.

**Insight M8 (14/12): FE và DB khớp nhau vẫn có thể cùng sai.** Voucher 50%, "tối đa 50.000" trên đơn 800.000: màn hình và DB đều ghi giảm 400.000. Hai tầng khớp nhau nhưng **sai so với lời hứa trên trang Ưu đãi** ("Tối đa -50.000"). Oracle cho tiền là **điều khách được hứa** (trang Ưu đãi, PO), không phải sự khớp FE = DB.

> **Phỏng vấn:** *"Phân biệt severity và priority, cho ví dụ ở dự án của bạn."*
> Gợi ý: LQ-51 "Tạm tính" hiện sai số là lỗi hiển thị (severity thấp), nhưng làm khách nghi ngờ tiền nên có thể được ưu tiên sửa sớm. Logo sai màu ở trang chủ: S4 nhưng P1 (Compass §5.3).

### 2.6 Phase 6 · Test cycle closure
**Slide 02/03 nói:** đảm bảo mọi hoạt động test đã xong, ghi bài học, lập Test Summary Report và Test Closure Report. **ISTQB:** 5.3 (monitoring, control, completion; test report).

**Làm ở Linea** (điều kiện kết thúc chu kỳ: Test Plan §6.2.2):
1. Mọi case có trạng thái cuối; mọi case Failed được nối với bug Jira.
2. Mỗi bug tìm ngoài test case có **1 case regression** (M6: LINEA-161..165 cho LQ-47, LQ-49..52).
3. Export repository + run export từ Qase, che email, rồi đưa vào `test-cases/<module>_qase-export.csv` và `<module>_run<n>_qase-export.csv`.
4. Thong tự chạy lệnh Git: branch `test/LQ-<n>-…` → commit một dòng `test(LQ-n): …` → PR (body `## What` + `## Jira`) → squash merge → Jira Done.
5. Cuối module/sprint: chạy `python3 tools/build-traceability.py` để sinh **ma trận truy vết** (traceability matrix). Chiều xuôi AC → case → kết quả → bug (`test-cases/<module>_traceability.csv`) cho biết AC nào chưa có case. Chiều ngược bug → nguồn (`test-cases/defect_traceability.csv`) cho biết bug nào chưa có case hồi quy. Bảng nối case → bug nằm ở `test-cases/case-defect-links.csv`.
6. **Go/No-Go cuối sprint:** còn bug critical thì No-Go và ghi quyết định cùng người quyết (Sprint 2: D26, có 5 critical → sprint sau dành khoảng 2 ngày vai Dev sửa, rồi Run xác nhận). Sprint 3: 0 critical mở → đủ để demo portfolio trên local, chưa phát hành thật vì còn 18 major ([S3-summary](reports/S3-summary.md)).
7. Cuối sprint: export bug Jira (List → JQL `project = LQ AND type = Bug`, thêm **cột** Labels → CSV - visible fields), soát label module + `sev-*` từng bug trước khi đếm; Test Summary (`reports/S<n>-summary.md` + `S<n>_*.csv`), cập nhật Test Plan từng mục theo §13.4 + build `.docx`, gắn tag `v0.<n>.0`.

**Lỗi hay gặp:** `#4` trên GitHub tự thành link tới PR #4 (viết "Run 4") · CSV dùng CRLF trong khi repo yêu cầu LF · email thật lọt vào comment của export (06/12) · sau squash merge, `git branch -d` báo "not fully merged" (kiểm bằng `git cherry main <nhánh>` rồi mới `-D`) · Sprint Review chỉ sửa ngày trong Test Plan.
**Insight thực tế:** case regression LINEA-149 đã bắt lại bug LQ-38 ở Run #3. Regression là "lưới an toàn" cho lần sửa sau. Ma trận truy vết 17/12 cho thấy **độ phủ AC 100% chưa phải là đủ**: bug critical LQ-30 nằm ở case chỉ gắn BR-15 (không AC nào), và 10/31 bug được tìm ngoài Qase (charter, checklist, Postman).

> **Phỏng vấn:** *"Khi nào bạn coi một chu kỳ test là kết thúc?"*
> Gợi ý: theo exit criteria đã thống nhất (mọi case có trạng thái, mọi Failed có bug, bug đã tái hiện, có regression cho bug khám phá, kết quả đã export và báo cáo), không phải "khi hết giờ".

[Về mục lục](#mục-lục)

---

## 3. Case study theo module (số liệu thật)

| Module · ngày | Phase nổi bật | Kỹ thuật | Kết quả | Bài học |
|---|---|---|---|---|
| **M1 Auth** · 03–06/12 · LQ-14 | Review story (12 câu hỏi Q0–Q11), 62 case (W1) | EP, BVA, Use case, State transition, Error guessing | Run #1 P1: 23 case, 14 Passed / 9 Failed · bug LQ-25..30 (LQ-30 critical: đặt lại mật khẩu không đăng xuất các phiên khác) | Thiết kế kỹ nhưng chậm (4 ngày); cần cắt theo rủi ro |
| **M5 Cart** · 06–09/12 · LQ-16 | Bảng rủi ro R1–R7 + khám phá có SQL trước khi viết case | EP, BVA, Use case | 25 case · Run #2 P1 7/7, Run #3 P2 9/2 · bug LQ-32, LQ-35..38 · LINEA-149 bắt lại LQ-38 | Khám phá + SQL tìm ra 3 lỗi đồng bộ giỏ hàng từ sớm |
| **GUI checklist** · 10/12 · LQ-20 | Checklist theo Test Plan §5.2.4 | Checklist-based (ISTQB 4.4.3) | Bug LQ-39..41 | Mục "được phép?" trong checklist là sự thật cần kiểm, không phải ý kiến |
| **M6 Checkout** · 12–13/12 · LQ-17 | Bảng rủi ro, 2 charter, 3 quyết định PO, story LQ-45 | Use case, EP, BVA (9/10/11 số), data testing | 11 case LINEA-150..160 · Run #4: 8 Passed / 3 Failed · bug LQ-46..52 · regression LINEA-161..165 · PR #18 | Phần lớn bug nằm ở dữ liệu nhập và toàn vẹn dữ liệu, không ở luồng chính |
| **M8 Voucher** · 14/12 · LQ-18 | Bảng rủi ro V1–V10 từ code, 1 charter khám phá (2 đơn thật), 3 quyết định PO (D18–D20), story LQ-54 | Decision table, BVA, EP, data testing (SQL đối chiếu tiền) | 15 case LINEA-181..195 · Run #5: 11 Passed / 4 Failed · bug LQ-55..60 (2 critical sai tiền) | API kiểm mã trả thiếu `maxDiscount`/`minOrderValue` nên 1 lỗi thiết kế sinh ra 2 bug; FE = DB vẫn có thể cùng sai, oracle là lời hứa với khách |
| **API Postman + Newman** · 15–16/12 · LQ-42 | 4 collection (Auth, Cart, Checkout, Voucher) gọi thẳng API để chia lỗi FE/BE; kiểm tra sẵn sàng dữ liệu (rule 12) | API testing, RBAC, IDOR, parameter tampering, control test (test xanh chứng minh BE đúng) | Newman 16/12: Cart 13 assertion/3 fail, Checkout 17/6, Voucher 23/8, khớp 100% dự đoán · tầng lỗi: BE = LQ-25, 27, 28, 30, 38, 46, 47, 48, 55, 56, 57; FE = LQ-26, 32, 36, 37, 60 · bug mới LQ-61 (phí ship lấy từ client, critical), LQ-62..64 · báo cáo HTML `evidence/LQ-42/` | 4 lần chạy hỏng vì dữ liệu (kho hết, giá bị sửa, token): kiểm dữ liệu trước khi chạy và đọc lý do của mọi ô xanh |
| **Traceability + Sprint Review 2** · 17/12 · LQ-43, LQ-44 | Sinh ma trận AC × case × kết quả × bug bằng script từ export Qase; soát Jira trước khi báo cáo | Requirements coverage, defect clustering | AC phủ M1 20/20, M5 20/21 (LQ-31 AC7 thiếu case), M6 7/7, M8 7/7 · 10 bug sai/thiếu label được sửa trên Jira rồi export lại · Sprint 2 xong 24/24 điểm, tag v0.2.0 | Ma trận chỉ ra chỗ hở mà con số pass rate không thấy; số liệu báo cáo chỉ đúng khi dữ liệu Jira đúng |
| **Sửa bug vai Dev (D26)** · 17–18/12 · LQ-67 | Sửa 5 bug critical trên nhánh `bugfix/LQ-n-…` của app, tối đa nửa ngày/bug, có unit test cho đồng bộ giỏ | Code review, unit test (Vitest), retest nhiều tầng | App PR #1 (LQ-61/55/56), #2 (LQ-35 + LQ-65 mới), #3 (LQ-30, migration `passwordChangedAt`) · bug mới LQ-66 (đa tab) | Retest chỉ nhìn UI sẽ bỏ sót *masked defect*; chức năng đồng bộ phải test lặp lại |
| **Run #6 xác nhận + hồi quy** · 18–19/12 · LQ-68 | Phạm vi theo phân tích ảnh hưởng (D34), Newman làm smoke, kiểm khoá tài khoản theo luật PO (D35) | Confirmation, regression, impact analysis, control step | Newman: LQ-61/55/56 xanh, không hồi quy · Qase Run 6: 13 Passed / 3 Failed (bug chưa sửa LQ-47/51/52) / 2 Skipped · LQ-60 fixed as a side effect · bug mới LQ-72 (toast sau khi đặt hàng, regression), LQ-73 (tài khoản bị khoá vẫn dùng token cũ ≤ 15 phút) | Hồi quy thật nằm quanh code vừa sửa: 1 bản sửa đúng vẫn có thể đánh thức code cũ |
| **M9 Trạng thái đơn hàng** · 19–21/12 · LQ-19 | Bảng rủi ro R1–R6 từ code, charter khám phá 5 nhánh (A–E) trên 6 đơn thật, 8 quyết định PO (D37–D44), story LQ-80 (7 AC) | State transition (0-switch + mũi tên cấm), decision table (vai trò), BVA (200/201), IDOR, race test bằng `curl &` | 17 case LINEA-215..231, data từng bước gán sẵn mã đơn · Run #7: 13 Passed / 4 Failed (sau retest 222) · AC 7/7 covered, 5 AC failed · bug LQ-74..79 (charter) + LQ-81 (khách vãng lai không nhận email "đã giao") | Expected phải đọc từ **đúng màn hình** (banner chỉ có ở admin) và đúng **giới hạn FE** (200, không phải 300 của BE); race "Passed" chỉ nói *chưa thấy lỗi*, không nói *an toàn* |
| **Playwright E2E** · 21/12 · LQ-69 | 5 luồng, mỗi luồng canh giữ một nhóm bug critical đã sửa; test tự tạo và tắt voucher | Test tự động E2E, Page Object Model (gom locator và thao tác của một trang vào một file), API làm bước chuẩn bị và oracle | 8 test, 8/8 xanh, lặp ×3 19/19 xanh ([evidence/LQ-69](../evidence/LQ-69/README.md)) · PR #28 · tìm ra gốc của LQ-51 (API đơn hàng thiếu `subtotal`) | Hai lần chạy đầy đủ đầu tiên đều có 4 test đỏ (lần 1 do dữ liệu test, lần 2 do locator), không phải do app: đọc nguyên nhân trước khi log bug |
| **CI GitHub Actions** · 21/12 · LQ-70 | Mỗi lần push/PR dựng máy sạch: Postgres 16 mới, migrate, seed, `ci/e2e-fixture.sql`, rồi chạy Playwright | Continuous testing, kiểm dữ liệu tự động trước khi test | Lần 1 đỏ ở bước cài frontend (`package-lock.json` lệch), lần 2 xanh 8/8 · PR #29 · Newman chưa vào CI (D45) | Xanh trên máy sạch chứng minh test không dựa vào dữ liệu riêng của máy tester |
| **Sprint Review 3** · 21/12 · LQ-71 | Soát nhãn Jira rồi mới đếm bug, cập nhật Test Plan v1.4 từng mục, đóng sprint sớm 4 ngày (D46) | Test reporting, defect clustering | 20/20 điểm · PR #30, tag v0.3.0 · 0 critical mở, 35 bug mở ([S3-summary](reports/S3-summary.md)) | 7/11 bug mới nằm ở M9: lỗi dồn vào rìa của máy trạng thái (defect clustering) |
| **M10 Đổi trả** · 22–24/12 · LQ-82 | Charter khám phá 5 nhánh trên đơn thật, 10 luật PO (D48–D50, D52–D58) chốt trước khi viết case, story LQ-99 (8 AC) | State transition, BVA (tối đa + 1đ, 7 ngày ± vài phút), RBAC, IDOR, stale data (2 tab) | 16 case LINEA-232..247 · Run #8: 5 Passed / 11 Failed sau retest 5 case, khớp dự đoán · 10 bug (1 critical: hoàn nhiều hơn số khách trả) | Chốt luật trước khi test thì hành vi sai mới lộ ra là bug; mỗi luật chưa có trong code là một case Failed |
| **Performance + Accessibility** · 24–25/12 · LQ-85 | Chốt 7 KPI trước khi đo (D63), 5 điều kiện để số đo đáng tin, kế hoạch theo khung ISTQB CT-PT | Load test thu nhỏ (k6, 10 người dùng ảo), Lighthouse 3 trang × 5 lần, thử bàn phím | Đạt 5/7 KPI · bug LQ-103..107 ([báo cáo](../perf/performance-report.md)) | API nhanh chưa chắc trang nhanh: API khoảng 15 ms mà trang vẫn chậm vì ảnh quá nặng |
| **Newman trong CI** · 25/12 · LQ-86 | Mỗi push/PR: Postgres mới + backend thật, chạy 3 collection Cart, Checkout, Voucher; so kết quả với danh sách bug đã biết `ci/newman-known-failures.csv` (D64) | Continuous testing, regression, đường nền known failures | Lần 1 trên GitHub xanh sau 1 phút 6 giây: 34 request, 56 phép kiểm, 12 đỏ đều là bug đã biết · PR #34 · đọc log thấy 4 ô xanh giả, sửa test: 40 đạt / 16 đỏ, vẫn là 8 bug cũ | Job xanh chưa có nghĩa mọi phép kiểm đều đúng: đọc log của lần chạy đầu tiên |
| **Sửa lộ dữ liệu ở API công khai** · 25/12 · LQ-103, LQ-107 | Tìm mọi chỗ cùng lỗi trước khi sửa, duyệt kế hoạch rồi mới cho sửa code | Confirmation, regression, kiểm theo vai trò (khách, khách đã đăng nhập, admin) | App PR #5 · T1–T4 đạt, Newman và Playwright xanh với app mới · bug mới LQ-108, LQ-109 | Bug report ghi 1 chỗ, thực tế lộ ở nhiều API: ẩn mặc định an toàn hơn vá từng chỗ |
| **Run #9 hồi quy cuối** · 25/12 · LQ-87 | Chọn case theo rủi ro: bug vừa sửa, luồng chính, bug còn mở; kiểm dữ liệu từng case trước khi chạy | Confirmation, regression, Go/No-Go theo tiêu chí đã chốt từ đầu | 14 case: 12 Passed / 2 Failed (LQ-58, LQ-59, đã dự đoán) · No-Go phát hành, Go demo (D68) · PR #35 ([S4-summary](reports/S4-summary.md)) | Pass rate chỉ nói về case đã viết; báo cáo phải nêu cả phần chưa test (6/13 module có case) |

**Sprint 4 tổng (phần test, đến 26/12):** 21 case mới (LINEA-232..252), Run #8 + Run #9 có 30 lượt chạy, Passed 17 / Failed 13; 19 bug mới (1 critical, 8 major, 10 minor), sửa 4; toàn dự án 61 bug, còn 50 mở, 0 critical. Khuyến nghị: *No-Go phát hành, Go demo trên local* ([S4-summary](reports/S4-summary.md)).

**Sprint 3 tổng:** 19 case mới (LINEA-196, 197 và 215..231), Run #6 + Run #7 có 35 case, đã chạy 33 (94%), Passed 26 / Failed 7 / Skipped 2; 8 test Playwright xanh trong CI; 11 bug mới (3 major, 7 minor, 1 cosmetic), sửa 7 (5 critical, 1 major, 1 minor), còn 35 bug mở. Khuyến nghị: *đủ để demo portfolio trên local, chưa sẵn sàng phát hành* ([S3-summary](reports/S3-summary.md)).

**Sprint 2 tổng:** 31 case mới (M6 11, M8 15, regression 5), đã chạy 26, Passed 19 / Failed 7; API 4 collection (53 assertion, 17 fail đều là bug đã biết); 17 bug mới (3 critical sai tiền, 10 major, 4 minor), tổng 31 bug mở. Khuyến nghị: *chưa sẵn sàng phát hành* ([S2-summary](reports/S2-summary.md)).

**Sprint 1 tổng:** 87 case, đã chạy 48 (55%), Passed 30 / Failed 18, 14 bug (2 critical, 6 major, 6 minor). Khuyến nghị: *chưa sẵn sàng phát hành* khi còn 2 bug critical ([S1-summary](reports/S1-summary.md)).

[Về mục lục](#mục-lục)

---

## 4. Full-stack: các tầng test theo sách Full Stack Testing

| Tầng (FST) | Ở Linea | Trạng thái |
|---|---|---|
| Ch2 Manual exploratory | Charter M5, M6, M8, M9 | Đang dùng mỗi module |
| Ch5 Data testing | SQL đối chiếu giao diện và DB | Đang dùng |
| Ch6 Visual | GUI checklist (thủ công) | Xong, Sprint 1 |
| Ch7 Security | Bug bảo mật LQ-27, LQ-30, LQ-35, LQ-61 (sửa phí ship qua API), LQ-73 (tài khoản bị khoá vẫn dùng token cũ, luật PO D35), LQ-103 (API công khai lộ giá vốn), LQ-107 (API công khai lộ sản phẩm đã ẩn); RBAC (403) và IDOR (404) đã kiểm đạt; lộ stack trace (chưa log) | Xong, LQ-42 (16/12), Run #6 (19/12) |
| API (Postman + Newman) | Xác nhận lỗi ở FE hay BE; báo cáo Newman HTML; smoke hồi quy sau bản sửa | Xong, LQ-42 (15–16/12), Run #6 (18/12) |
| Unit test (Ch3, tầng dưới cùng) | `frontend/src/hooks/useCartSync.test.ts` (Vitest) viết khi sửa LQ-35/LQ-65 ở vai Dev | Xong, D26 (17/12), mới có ở app repo |
| Ch3 Automated functional | Playwright TS trong `e2e/`: POM, fixture, phiên lưu sẵn (`storageState`), API làm setup/oracle, mock dịch vụ tỉnh thành bên ngoài; 5 luồng critical = 8 test, 8/8 xanh và lặp ×3 19/19 xanh local 21/12 (`evidence/LQ-69/`) | Xong, LQ-69 (21/12) |
| Ch4 Continuous testing | GitHub Actions `.github/workflows/e2e.yml`: Postgres mới + app repo (token read-only) + `ci/e2e-fixture.sql` → Playwright mỗi push/PR (~2 phút). `.github/workflows/api.yml`: Newman chạy 3 collection, chỉ đỏ khi có lỗi mới (D64) | Xong, LQ-70 (21/12), LQ-86 (25/12) |
| Performance (Lighthouse, k6) | Smoke trên local, KPI đặt trước (D63). API p95 khoảng 15 ms, đạt; LCP 11–47 giây trên mobile giả lập, không đạt (LQ-104). [Báo cáo](../perf/performance-report.md) | Xong, LQ-85 (25/12) |
| Accessibility (Lighthouse + thử bàn phím) | Điểm 91 / 86 / 83, cần ≥ 90; thêm vào giỏ chỉ bằng bàn phím: đạt. Bug LQ-105, LQ-106 | Xong, LQ-85 (25/12) |

[Về mục lục](#mục-lục)

---

## 5. Sổ tay sai lầm đã gặp

| Ngày | Phase | Sai lầm | Cách tránh |
|---|---|---|---|
| 06/12 | 1 | Tin tài liệu app (chỉ đúng khoảng 40%) | Dùng nhiều nguồn sự thật, PO quyết định |
| 07/12 | 1 | Hỏi tester về logic bên trong app | Đọc code hoặc đưa đúng 1 câu SQL |
| 04/12 | 3 | Bước điền sẵn giá trị cho trường đang test | Để trống trường đó ở bước chuẩn bị |
| 12/12 | 3 | Import tạo 2 suite "M6 Checkout" | Kiểm cây suite trước và sau khi import |
| 12/12 | 3 | Bước ghi "Run SQL-1" mà không có câu lệnh | Luôn ghi nguyên câu SQL + giải thích |
| 13/12 | 3 | Bước Qase không phải chuỗi JSON nên import lỗi | Escape `"` bên trong thành `\"` |
| 14/12 | 3 | Case M8 chỉ ghi biến `{v_pct10}`, giá trị và câu SQL để ở file test-data riêng, nên khi chạy phải chuyển tab | Giá trị **quyết định kết quả** (mã, %, mức tối thiểu, câu SQL) ghi thẳng vào Preconditions + cột **Input data** của case. File test-data chỉ dùng để **chuẩn bị** dữ liệu một lần |
| 12/12 | 5 | Lọc SQL theo tên nên bỏ sót đơn | Lọc theo khoảng `createdAt` (giờ UTC) |
| 12/12 | 5 | Case Failed nhưng một bước vẫn Passed | Trạng thái từng bước phải khớp với Actual |
| 14/12 | 5 | Đánh Passed vì app chạy "giống như mình đã thấy" (LINEA-194, mã chữ thường bị từ chối) | **Expected = hành vi app phải có** (AC, quyết định PO D19), không phải hành vi hiện tại. Actual khác Expected → **Failed** + gắn bug (LQ-57). Nếu Expected chép theo hành vi hiện tại, case sẽ Passed mãi và che luôn bug |
| 13/12 | 5 | Workaround của admin che mất bug thứ hai | Ghi lại mọi thao tác admin trong phiên test |
| 13/12 | 5 | Đề xuất đặt parent cho bug | Bug không có parent; label = module chứa lỗi |
| 14/12 | 5 | Đọc lỗi 400 của BE rồi kết luận "trường này phải bắt buộc" (M8, ô Đơn tối thiểu) | Xem **ý định trên UI** trước (không có `*`, gợi ý "0 = không giới hạn"). Mở DevTools → Network xem **Payload** (FE gửi gì) và **Response** (BE từ chối gì) để biết lỗi nằm ở tầng nào |
| 06/12 | 6 | Email thật lọt vào comment của export | Quét `@` trước khi commit |
| 10/12 | 6 | Sprint Review chỉ sửa ngày trong Test Plan | Cập nhật từng mục theo checklist §13.4 |
| 13/12 | 6 | `#4` tự thành link trên GitHub | Viết "Run 4" |
| 13/12 | 6 | Thêm dòng AI vào commit/PR của tester | Commit một dòng, PR `## What` + `## Jira` |
| 13/12 | 6 | Bảng Markdown không hiện trong Obsidian (GitHub vẫn hiện) | Luôn để **1 dòng trống trước bảng** |
| 14/12 | 6 | Squash merge lấy **tiêu đề PR** làm commit trên `main` (PR #19 thành "Docs/LQ-53-e2e-playbook") | Sửa tiêu đề PR thành dạng `type(LQ-n): summary` **trước** khi bấm merge |
| 15/12 | 5 | Test API chỉ kiểm status 400; body hỏng (biến `{{stockPlusOne}}` chưa có) cũng trả 400, nên test xanh giả | Kiểm thêm **lý do**: `code` hoặc message (ví dụ "tồn kho"); biến dẫn xuất tự tính ở Pre-request của từng request |
| 15/12 | 5 | Gọi `PUT /cart/:productId` thiếu `?variantId=` → 404, suýt tưởng bug | Trước khi kết luận 4xx là bug, đối chiếu API contract (docs/api-specification, Swagger, code route) |
| 15/12 | 5 | Postman AI gợi ý "Fix: update test expectation" (đổi 400 thành 201) | Không bấm: sửa kỳ vọng cho khớp bug là che bug. Kỳ vọng = hành vi đúng |
| 15/12 | 5 | Nhìn màu đỏ của mã 401 rồi tưởng test fail | Màu status code ≠ kết quả test; xem tab Test Results / Runner |
| 15/12 | 5 | Đếm 1 bug thành 2 vì 1 request đỏ 2 test (C04) | Lỗi dây chuyền (cascading failure): báo cáo theo bug, không theo số ô đỏ |
| 16/12 | 4 | Câu SQL lấy giá biến thể (8,9 triệu) nên tester tưởng sai điều kiện, tự sửa giá sản phẩm cho vừa | Giá khách trả đọc ở `order_items."unitPrice"` hoặc logic giá; không sửa dữ liệu cho vừa điều kiện, chọn dữ liệu khác; sửa thì ghi trước → sau (rule 12) |
| 16/12 | 4 | Viết bước IDOR cần "đơn của thành viên khác" khi DB chưa có đơn nào như vậy | Kiểm dữ liệu tồn tại trước khi viết bước (rule 12) |
| 16/12 | 5 | Kho biến thể hết sau folder Checkout, nên lần chạy Cart và Voucher cho **xanh giả** (C04, V07, V09, V10 từ chối vì "không đủ tồn kho") | Đọc message của mọi ô xanh; chuẩn bị dữ liệu × 2 + 1 cho retest; test kiểm cả lý do |
| 16/12 | 5 | Request setup (tạo voucher) lỗi 401 nhưng Runner vẫn chạy tiếp, sinh kết quả rác | Setup lỗi thì dừng run: `pm.execution.setNextRequest(null)` |
| 15/12 | 6 | PR chỉ có 1 commit: ô squash lấy **commit message**, không lấy tiêu đề PR (PR #21) | Trước khi merge, đọc lại ô squash và sửa thành `type(LQ-n): summary` |
| 16/12 | 5 | Postman v12 nối Git lưu collection dạng YAML, không có nút Export, Newman không đọc được | Chuyển YAML sang JSON v2.1 bằng `tools/postman-yaml-to-v21.py` (ra `newman/`, gitignore); chạy lại script sau mỗi lần sửa YAML |
| 16/12 | 5 | Lần chạy Newman đầu: mọi request `[errored] request url is empty`, 22 ô đỏ | `errored` = request **không được gửi** (lỗi công cụ), khác `failed` (app trả sai). Nhìn `total data received: 0B` là biết; sửa công cụ rồi chạy lại, không log bug |
| 17/12 | 6 | Báo cáo Sprint Review suýt đếm sai: 10 bug trên Jira thiếu label module hoặc sai `sev-*` so với quyết định (LQ-39/40/41 major thay vì minor) | Gắn đủ label module + `sev-*` **lúc tạo bug**; trước khi báo cáo, soát label trong file export; sửa trên Jira rồi export lại, không sửa tay file export |
| 17/12 | 6 | Lọc theo label khi được bảo "thêm cột Labels" | **Filter** chọn *dòng nào* hiện; **cột** chọn *thông tin nào* hiện. Báo cáo bug cần toàn bộ bug (lọc theo type), và cột Labels làm bằng chứng |
| 17/12 | 6 | Lưu file export với tên `bug-reports/jira-export_S2.csv`: macOS đổi "/" thành ":" và lưu sai chỗ | Trong hộp lưu, chọn **thư mục** trước, ô tên chỉ gõ tên file |
| 16/12 | 6 | Báo cáo HTML có thể lộ mật khẩu/token trong body hoặc biến env | htmlextra `--reporter-htmlextra-skipSensitiveData` + `--reporter-htmlextra-skipEnvironmentVars`, rồi `grep` file HTML tìm email/`eyJ` trước khi commit |
| 17/12 | 5 | O07 (IDOR) đỏ vì biến `otherOrderId` rỗng nên URL thành `/orders/me/`: tưởng bug, thật ra lỗi dữ liệu test | Thêm script **guard** trước request: thiếu biến thì dừng hẳn. Đỏ chỉ có giá trị khi đúng lý do |
| 17/12 | 5 | Retest LQ-35 chỉ nhìn UI (giỏ trống sau đăng xuất) là "đạt" | Kiểm **đủ các luật** và **nhiều tầng**: UI + Network + DB. Lần retest này lộ ra 3 lỗi bị che (*masked defect*) phía sau LQ-35 |
| 17/12 | 5 | Đăng nhập lại 1 lần thấy giỏ đúng 1 món, tưởng đã sửa xong | Chức năng **đồng bộ** phải test **lặp lại** (F5 ×3, đăng nhập 2 lần) để chứng minh **idempotent**: số lượng trên server tăng 1 → 2 → 4 → 8 chỉ lộ ra ở lần thứ hai |
| 17/12 | 5 | Chỉ test 1 tab | Thử **đa tab** cùng tài khoản (đặt hàng ở tab 1, thêm hàng ở tab 2): tìm ra LQ-66, giỏ server bị xoá sạch |
| 18/12 | 5 | Runner chạy A08–A12 một mạch, A10 dùng `resetToken` cũ nên 400, A11 200 "xanh" nhưng vô nghĩa | Bước cần dữ liệu **chép tay** (token trong email) thì bấm Send **từng bước**. Đọc từ bước đỏ đầu tiên: bước chuẩn bị đỏ thì mọi kết quả sau đều không tính |
| 18/12 | 1 | Thiết kế case AC7 qua Wishlist vì thấy API + trang `/yeu-thich` trong code, nhưng UI không có nút trái tim nào gọi API | **Code có ≠ người dùng làm được**: tìm lối vào trên UI (component nào gọi hàm đó) trước khi viết bước. Không có lối vào thì test ở tầng API (C09) |
| 18/12 | 6 | App PR #1–#3 merge bằng *merge commit* ("Merge pull request #n"), khác quy ước squash của repo QA | Chọn một kiểu merge cho mỗi repo và ghi vào quy ước; với repo QA luôn *Squash and merge* |
| 18/12 | 6 | Đặt tên nhánh `bugFix/…` (chữ hoa giữa) | Tên nhánh chữ thường theo loại việc: `bugfix/LQ-n-mo-ta`, `test/LQ-n-…`, `docs/…` |
| 19/12 | 5 | Định đánh Failed cho case 181 vì có toast sai sau khi đặt hàng | Case chấm theo **Expected của nó**; bất thường ngoài Expected = bug riêng (LQ-72) gắn vào case. Đánh Failed sẽ làm báo cáo tưởng LQ-55 chưa sửa |
| 19/12 | 5 | Kết luận "khoá tài khoản có tác dụng" từ một 401 mà token đã hết hạn | Có **bước đối chứng**: ngay trước khi khoá, thao tác phải thành công (201). Đọc message: "hết hạn" ≠ "bị khoá" |
| 19/12 | 5 | Ghi chú từng bước và Actual trên Qase bằng tiếng Việt, kể cả bước Passed | Bước Passed để trống; Actual Failed viết tiếng Anh. Export cũ dịch bằng `tools/translate-qase-notes.py` + bảng `test-cases/qase-notes-glossary.csv` (D36) |
| 19/12 | 6 | Bug đã sửa (LQ-55, LQ-56, LQ-60) vẫn **Open** ở trang Defects của Qase; vài defect đặt tên theo tiêu đề case và severity khác label Jira | Qase **không tự đóng** defect khi case Passed. Sau Run xác nhận: defect của bug đã sửa → *Resolve*; tên defect = link Jira; severity Qase = label `sev-*` trên Jira |
| 19/12 | 4 | `git status` báo file env Postman đổi, tưởng lộ mật khẩu | Mở `git diff` xem **đổi gì**: lần này chỉ là biến đổi kiểu `secret` → thường (giá trị vẫn rỗng). Đưa về bằng `git restore`; file env **không bao giờ** nằm trong commit |
| 20/12 | 3 | Test data trong case viết tắt ("SQL-PICK", "{order}") rồi dồn thành khối dài trong Preconditions: tester phải kéo lên đọc lại ở mỗi bước | **Data của từng bước nằm trong ô Data của bước đó**, giá trị thật (mã đơn gán sẵn từ DB, sản phẩm/size/SL, voucher, lý do, body API, SQL đầy đủ). Preconditions chỉ 1–3 dòng trạng thái ban đầu. **Bước 1 luôn là Data check** trên đúng các bản ghi đó; lệch → Blocked, báo mentor, không sửa data (CLAUDE.md rule 12) |
| 21/12 | 5 | Bước 2 Failed (thiếu banner) nên dừng, bước 3 (kiểm kho/voucher) để Untested | Kết quả case = bước tệ nhất, nhưng **vẫn chạy tiếp** các bước không bị chặn để không bỏ sót bug nặng hơn; chỉ Blocked khi bước trước làm bước sau không chạy được |
| 21/12 | 5 | Comment mọi bước "UI displays as expected", bước Data check không ghi S → không chứng minh được bước 5 của LINEA-231, phải dựng lại bằng SQL lịch sử | Bước Passed để trống; bước Data check **ghi số thật** (ví dụ `S = 21`, `usedCount 1 → 0`) |
| 20/12 | 3 | Mentor viết Expected "banner đỏ" cho trang khách (chỉ có ở admin) và giới hạn 300 (FE cắt ở 200) | Expected lấy từ **màn hình đang test**, đọc cả FE lẫn BE; lệch FE/BE nhỏ hơn giới hạn thì hỏi PO (D44), không phải bug |
| 21/12 | 4 | Voucher test `QA_*` tạo ngày 18/12 hết hạn 00:00 21/12, đúng ngày cần dùng lại cho Playwright | Dữ liệu có **hạn dùng** (voucher, token, link reset) là dữ liệu theo thời gian: khi tạo, đặt hạn qua hết sprint; tốt hơn nữa là test tự tạo dữ liệu ở bước setup và tắt ở teardown. Bảng readiness có cột "hết hạn khi nào" |
| 21/12 | 6 | Qase tự xoá run sau ~30 ngày (Run #1 còn 14 ngày) | Export run **ngay khi đóng run** vào `qase-export/` rồi bản đã che vào `test-cases/`; export là bằng chứng lâu dài, Qase chỉ là nơi làm việc |
| 21/12 | 5 | Chạy Playwright khi `test-data.ts` còn `FILL_FROM_SQL`: 4 test đỏ cùng một dòng `ProductPage.ts:9` | Nhiều test đỏ ở **cùng dòng code** → tìm 1 nguyên nhân chung. Mở `error-context.md` (cây trang lúc lỗi): trang hiện "Không tìm thấy sản phẩm" → lỗi dữ liệu test, không log bug |
| 21/12 | 5 | Locator đếm link tên sản phẩm ra 2 (ảnh có alt = tên + link chữ); `.or()` khớp cả tiêu đề lẫn ô nhập → *strict mode violation* | Strict mode là bảo vệ: locator phải trỏ đúng 1 phần tử. Làm locator rõ hơn (dòng giỏ theo **SKU**, ô theo `#id`/label), không dùng `.first()` cho qua |
| 21/12 | 4 | Test LQ-30 đổi mật khẩu sẽ giết phiên đã lưu (`.auth/customer.json`) mà luồng 4–5 dùng lại | **Thứ tự chạy cũng là dữ liệu**: test làm hỏng trạng thái chung chạy ở project riêng, `dependencies` để chạy **cuối** (`session-killers`) |
| 21/12 | 5 | Oracle API trả `subtotal = NaN`: API đơn hàng bỏ trường `subtotal` (hàm `serializeOrder`), FE trang đơn hàng in `totalAmount` dưới chữ "Tạm tính" | Đọc kỹ `NaN`/`undefined` trước khi sửa test: lần này tìm ra **nguyên nhân gốc của LQ-51** ở cả 2 tầng. Test tự động cũng là công cụ khám phá |
| 21/12 | 5 | Chạy `--repeat-each=3` để chống flaky nhưng chỉ test LQ-30 chạy 3 lần | Playwright **không lặp project dependency**. Lặp riêng project chính: `--project=chromium --repeat-each=3` (19/19 xanh). Xanh 1 lần chưa phải ổn định |
| 21/12 | 6 | Định commit báo cáo HTML của Playwright làm bằng chứng | Danh sách bước của report ghi lại giá trị đã gõ (`Fill "…"`), kể cả mật khẩu. Bằng chứng = bảng kết quả trong `evidence/LQ-69/README.md`; report HTML để gitignore |
| 21/12 | 5 | Định chạy CI ngay với seed của app: seed **không có** `qa_pw`, không có sản phẩm có biến thể (VTB) → test sẽ đỏ vì thiếu dữ liệu | CI = **máy sạch mỗi lần**: mọi dữ liệu máy mình "có sẵn" phải tạo bằng code (`ci/e2e-fixture.sql`, id cố định `ci_*`) và có **bước kiểm dữ liệu** dừng run nếu sai (rule 12 tự động hoá) |
| 21/12 | 6 | CI lần 1 đỏ ở `npm ci` frontend: `package-lock.json` của app không khớp `package.json` (máy local không lộ vì đã có `node_modules`) | Đỏ ở bước **cài đặt** = lỗi môi trường, không phải bug app hay test sai. Đọc dòng `npm error` đầu tiên có nghĩa (`Missing:`/`Invalid:`). Tạm dùng `npm install` cho frontend, ghi nợ kỹ thuật cho Dev (regenerate lock) |
| 22/12 | 5 | SQL trong Qase báo lỗi `COUNT()`: Qase đọc 2 dấu `*` là chữ nghiêng nên xoá mất | Dùng `COUNT(1)` trong step data. SQL báo lỗi = phép kiểm **chưa chạy**, đừng chọn Passed hay Failed |
| 22/12 | 5 | Case dùng tên `S2` cho "tồn kho sau hoàn tiền", đọc thành số 2 nên suýt chấm sai | Đặt tên nói rõ nghĩa: `Stock before refund`, `Stock after refund` |
| 22/12 | 5 | Test quyền ra 401 và bị chấm Failed | 401 = token sai/hết hạn, app **chưa kiểm quyền**; 403 = biết là ai nhưng không cho. Lấy token mới, chạy lại, chưa tạo bug |
| 22/12 | 5 | Bug thấy buổi chiều, buổi tối chấm Passed dù chưa ai sửa code | Ghi dự đoán trước khi chạy; kết quả khác dự đoán (kể cả Passed) thì đối chiếu số đã ghi và DB trước khi chốt |
| 24/12 | 5 | Nút "Hoàn tiền" ở danh sách đơn báo "thành công" nhưng không gửi lệnh hoàn (LQ-102) | Thông báo xanh chưa phải bằng chứng: mở Network trước khi bấm, rồi kiểm lại bằng F5 hoặc SQL |
| 24/12 | 4 | Bảng test ghi tổng đơn 1.630.000 mà chưa kiểm, thực tế 3.230.000 | Chạy câu SQL kiểm dữ liệu trước, rồi mới viết số mong đợi |
| 25/12 | 5 | Khi thử với server giả đã tắt, k6 vẫn báo p95 đạt (giá trị 0) | Kiểm số có tin được không trước (đủ request, có dữ liệu thật), rồi mới xem đạt hay không |
| 25/12 | 5 | Thử "chỉ dùng bàn phím" nhưng có chạm trackpad | Trackpad cũng là chuột: tải lại trang, bỏ tay khỏi trackpad, làm lại từ đầu |
| 25/12 | 5 | Chỉ nhìn mã 200 và tốc độ thì không thấy API trả về giá vốn (LQ-103) | Đọc cả nội dung response: khách chưa đăng nhập có thấy trường nào không nên thấy không? |
| 25/12 | 5 | 4 phép kiểm "400 is about…" vẫn xanh dù API trả 201: chữ `phone`, `name` có sẵn trong đơn vừa tạo (O02, O03, O04), hoặc không có câu lỗi nào để so (V10) | Kiểm mã status trước rồi mới kiểm nội dung lỗi. Đọc dòng ✓ cạnh mã status: `201 Created` mà ✓ "400 is about…" là xanh giả |
| 25/12 | 5 | Bug LQ-103 chỉ nêu 1 API; sửa đúng chỗ đó thì giá vốn vẫn lộ ở chi tiết sản phẩm, biến thể và đơn hàng | Trước khi sửa, tìm mọi chỗ trả về cùng dữ liệu. Sau khi sửa, test cả nơi phải ẩn lẫn nơi vẫn phải thấy (admin) |
| 25/12 | 5 | Run 9 dùng lại case cũ mà mã đơn trong case vẫn là đơn đã hủy; mã đúng lại nằm ở một file khác, nên người chạy query nhầm đơn (LINEA-222) | Sửa dữ liệu ngay trong case trước khi tạo run. Chạy query kiểm từng case, chốt với nhau, rồi mới bắt đầu |
| 25/12 | 6 | Báo cáo ghi tỷ lệ đạt 69% là của "toàn dự án", trong khi 7/13 module chưa có case (Thong phát hiện) | Viết "69% số case đã viết và đã chạy", kèm danh sách phần chưa test. Đếm từ code, không ước chừng |
| 26/12 | 1 | Case thiếu edge case: chỉ 23/61 bug do case có sẵn tìm ra | Khám phá app trước, lập bản đồ FE / BE / DB, chốt với nhau rồi mới viết case (§2.1, D69) |
| 25/12 | 5 | Tưởng merge ở repo app thì CI của repo QA tự chạy | Hai repo tách riêng: vào Actions → Run workflow. Mỗi lần chạy, CI tải code mới nhất của app |

**Đã chốt 14/12 (D22):** thang severity trong Compass §5.3 giờ trùng với label Jira: S1 Critical (`sev-critical`), S2 Major, S3 Minor, S4 Cosmetic. Định nghĩa ngắn gọn nằm ở Test Plan §1.4.

[Về mục lục](#mục-lục)

---

## 6. Nhật ký cập nhật

| Ngày | Nội dung | PR |
|---|---|---|
| 13/12/2026 | Bản đầu: 6 phase STLC, case study M1/M5/GUI/M6, sổ tay sai lầm | LQ-53 |
| 14/12/2026 | Mục lục có link + thời gian đọc, đánh số §2.1–§2.6, link "Về mục lục" cuối mỗi phần | LQ-53 |
| 14/12/2026 | Phase 3: tách skill (cách làm) và domain reference (kiến thức lĩnh vực); rule 11 mở rộng: bài học quan trọng ghi ngay trong task | LQ-53 |
| 14/12/2026 | §5: Expected = hành vi phải có, không phải hành vi hiện tại (Run 5) | M8 |
| 14/12/2026 | domain-ecommerce #9: tìm kiếm chỉ chạy trên trang đang xem (M8 admin) | M8 |
| 14/12/2026 | §5: test data quyết định kết quả phải nằm trong case (M8) | M8 |
| 14/12/2026 | §5: chốt thang severity trùng label Jira (D22) | M8 |
| 14/12/2026 | §2.5: P1–P4 (bug) và high/medium/low (Qase case) | M8 |
| 14/12/2026 | §2.3: edge case nằm ở story hay ở test case (M8) | M8 |
| 14/12/2026 | §2.5: insight "FE = DB vẫn có thể cùng sai", oracle là lời hứa với khách (M8) | M8 |
| 14/12/2026 | §5: bài học squash title (PR #19), bài học đọc Payload/Response để chia lỗi FE/BE (M8) | M8 |
| 14/12/2026 | §3: case study M8 Voucher (Run #5, bug LQ-55..60) | M8 |
| 15/12/2026 | §5: 5 bài học API test Postman (kiểm lý do, API contract, AI fix, màu status, lỗi dây chuyền) | LQ-42 |
| 16/12/2026 | §2.4 bước 6 + CLAUDE.md rule 12: kiểm tra sẵn sàng dữ liệu trước mỗi lần chạy (đủ × 2 + 1, đúng biến thể, tồn tại, không sửa cho vừa); §5: 4 bài học dữ liệu test | LQ-42 |
| 16/12/2026 | §3: case study API (LQ-42); §4: Security + API thành "Xong"; §5: squash 1 commit, Postman v12 không export, errored ≠ failed, che dữ liệu nhạy cảm trong báo cáo; thêm dòng trống trước bảng (Obsidian) | LQ-42 |
| 17/12/2026 | §2.6: bước 5 ma trận truy vết + bước 6 export Jira có soát label; insight độ phủ AC ≠ đủ; §3: case study Traceability + Sprint Review 2, tổng Sprint 2; §5: 3 bài học (label Jira, filter ≠ cột, tên file macOS) | LQ-43, LQ-44 |
| 18/12/2026 | §5: 5 bài học kiểm thử xác nhận sau khi sửa bug (guard dữ liệu test, masked defect nhiều tầng, test lặp idempotent, đa tab, bước chép tay không chạy Runner) | D26: LQ-61/55/56/35/30, LQ-65, LQ-66 |
| 19/12/2026 | §0/§2.2 link S3-planning; §2.4 request làm đổi dữ liệu + migration/secret; §2.5 bước 6 confirmation vs regression, impact analysis, known failures, bất thường ngoài Expected, control step; §2.6 Go/No-Go; §3 case study D26 + Run #6; §4 unit test + smoke hồi quy; §5: 6 bài học (wishlist, merge commit, tên nhánh, case 181, kiểm khoá, ghi chú tiếng Việt) | LQ-68 |
| 19/12/2026 (tối) | §4: LQ-73 vào tầng Security; §5: 2 bài học (đóng defect Qase sau khi bug được sửa, đọc `git diff` của file env Postman) | LQ-19 |
| 20–21/12/2026 | §3 case study M9; §5: data từng bước + Data check, chạy tiếp sau bước Failed, ghi số thật ở Data check, Expected theo đúng màn hình/giới hạn FE | LQ-19 |
| 21/12/2026 | Mục lục §3 + tiêu đề §1 theo M1 → M9; §1 phase 4 thêm rule 12; §5: 2 bài học (dữ liệu có hạn dùng, Qase tự xoá run) | LQ-69 |
| 21/12/2026 | §4: Playwright xong (LQ-69), CI tách dòng riêng; §5: 6 bài học Playwright (đọc error-context, strict mode, thứ tự chạy, NaN dẫn tới gốc LQ-51, repeat-each không lặp dependency, report HTML lộ giá trị nhập) | LQ-69 |
| 21/12/2026 | §4: CI xong (LQ-70, Playwright only, D45); §5: 2 bài học CI (máy sạch cần fixture + kiểm dữ liệu, lock file lệch) | LQ-70 |
| 21/12/2026 | Sprint Review 3: sprint đóng sớm (D46), số liệu S3 ở `docs/reports/S3-summary.md` | LQ-71 |
| 22/12/2026 | Rà toàn bộ playbook từ 13/12: §3 thêm case study Playwright, CI, Sprint Review 3 và tổng Sprint 3; §4 thêm charter M8/M9, dòng Performance + Accessibility (chưa làm); §2.6 kết quả Go/No-Go Sprint 3; §5 sửa phase của 2 bài học Run #7 (4 → 5) | S4 planning |
| 24/12/2026 | §3 case study M10 (Run #8); §5: 4 bài học (Markdown của Qase, đặt tên số liệu, 401 và 403, Passed bất ngờ) | LQ-82 |
| 24/12/2026 | §5: 2 bài học từ lần sửa LQ-90 và LQ-91 (thông báo xanh, số mong đợi) | LQ-90 |
| 25/12/2026 | §3 case study LQ-85; §4: Performance và Accessibility thành "Xong", Security thêm LQ-103, LQ-107; §5: 3 bài học (số xanh không có dữ liệu, trackpad, đọc nội dung response) | LQ-85 |
| 25/12/2026 | §3 case study LQ-86; §4: Newman vào CI xong; §5: bài học xanh giả trong API test | LQ-86 |
| 25/12/2026 | §3 case study sửa LQ-103, LQ-107; §5: 2 bài học (tìm mọi chỗ cùng lỗi, chạy lại CI sau khi app đổi) | LQ-83 |
| 26/12/2026 | Sprint Review 4: §1 và §2.1 thêm bản đồ chức năng (D69) kèm ví dụ M10; §3 case study Run #9, tổng Sprint 4; §5: 2 bài học (pass rate và phạm vi, thiếu edge case) | LQ-89 |

[Về mục lục](#mục-lục)
