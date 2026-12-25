# W1 · M1 Auth — Test design (62 test cases)

> **Jira:** LQ-14 · **Input:** `docs/stories/M1-auth.md` v1.2 (v1.1 + O1–O3 ở §6) · `docs/clarifications/M1-auth.md` Q0–Q11
> **Output:** `qase-import/M1-auth_qase-import.csv` (Qase CSV v2, **không commit** — import xong thì Qase là bản chính)
> **Cách làm:** skill `testcase-design-from-ac` · ISTQB 4.2, 4.4, 4.5.3 · bài 03–07
> **Đọc:** ~15 phút. Phần bạn phải làm nằm ở **§7**.

---

## 1. Bối cảnh
Story M1 đã được PO chốt (v1.1). Ở công ty, bước tiếp theo là **Test Design**: biến mỗi AC/BR thành các case kiểm chứng được, có kỹ thuật, có độ ưu tiên, có truy vết. Ở mô hình v4, AI soạn; **tester review và chịu trách nhiệm** về bộ case trước khi chạy.

## 2. Claude đã làm gì (theo đúng 6 bước của skill)
| Bước skill | Áp dụng cho M1 |
|---|---|
| 0. Gate | Story v1.1 đã baseline, 12 câu hỏi đã có trả lời → **đủ điều kiện** thiết kế |
| 1. Liệt kê test condition | 21 AC + 19 BR → mỗi cái 1 condition, ID = tag (`US-M1-02-AC4`, `BR-09`) |
| 2. Chọn kỹ thuật **theo loại condition** | Bảng §3 |
| 3. Viết case | Dương trước → âm/biên → kịch bản; mỗi case 1 mục tiêu |
| 4. Ưu tiên theo rủi ro | P1 = chặn đăng nhập/đăng ký, lộ thông tin, chiếm tài khoản · P2 = sai chức năng có cách đi vòng · P3 = định dạng phụ |
| 5. Cổng chất lượng | §5 |

## 3. Bản đồ coverage: condition → kỹ thuật → case
| Condition | Loại | Kỹ thuật | Case (Ref trong Description) |
|---|---|---|---|
| BR-02 Username 3–30, ký tự cho phép, trùng không phân biệt hoa/thường | Dữ liệu có khoảng | **EP + BVA** (2 giá trị mỗi biên) + Error guessing | R04–R09, R26 |
| BR-03 Email định dạng, ≤ 254, trim, trùng không phân biệt hoa/thường | Dữ liệu | EP + BVA + Error guessing | R10–R14, R27 |
| BR-04 Mật khẩu 6–64, không toàn khoảng trắng | Dữ liệu | EP + BVA | R15–R19, F04 |
| BR-18 Họ/Tên 1–50, SĐT 10 số bắt đầu 0 | Dữ liệu | EP + BVA | R20–R25 |
| AC1, AC4 Đăng ký → xác thực | Luồng | **Use case** (luồng chính) | R01–R03, R36 |
| AC3, AC5 Trạng thái tài khoản / link | Vòng đời | **State transition** (hợp lệ + không hợp lệ) | R28–R33 |
| BR-09, 14, 17, 19 Rate limit | Đếm số lần | **BVA** (lần N được / lần N+1 bị chặn / hết thời gian chờ) | S07–S09, F09, R34, R35 |
| US-M1-02 AC1–AC8, BR-07 | Luồng + trạng thái phiên | Use case + State transition + EP | S01–S15 |
| BR-08, AC3b, BR-12 Không lộ thông tin | Bảo mật | **Error guessing** (dò tài khoản) | S04, S06, F02, S11 |
| US-M1-03 | Luồng + vòng đời link | Use case + State transition | F01–F11 |

**Tổng: 62 case** · Positive 20 · Negative 42 · P1 23 · P2 27 · P3 12.

## 4. Dữ liệu test và chuẩn bị môi trường
**Tài khoản** (tạo trên `linea_test`, email đuôi `@linea.test`, **không dùng email thật**). Trong case, dữ liệu được viết dạng biến `{...}`, để không hard-code dữ liệu phụ thuộc môi trường:

| Biến | Nghĩa | Cách tạo |
|---|---|---|
| `{customer_a}` / `{customer_a_email}` | Customer đã xác thực, đang hoạt động | Đăng ký + xác thực, hoặc dùng tài khoản seed |
| `{unverified_user}` | Đã đăng ký, chưa xác thực | Đăng ký, không bấm link |
| `{disabled_user}` | Bị Admin vô hiệu hoá | Đăng nhập Admin (seed) → khoá tài khoản |
| `{existing_username}` / `{existing_email}` | Đã tồn tại | Dùng `{customer_a}` |
| `{new_username}` / `{new_email}` | Chưa tồn tại | Mỗi lần chạy dùng giá trị mới, ví dụ `lan_0412_01` |
| `{unknown_username}` / `{unknown_email}` | Chắc chắn không tồn tại | `ghost_999`, `ghost@linea.test` |

**Ba thao tác chuẩn bị đặc biệt:**
1. **Lấy link trong email:** xem hộp thư mà backend đang gửi tới (kiểm tra cấu hình email trong `backend/.env`). Nếu môi trường test không gửi email được thì lấy token trong bảng token xác thực / đặt lại mật khẩu bằng DBeaver, rồi ghép thành URL `…/verify-email?token=…` hoặc `…/reset-password?token=…`.
2. **Giả lập link hết hạn** (R29, R30, F06): đừng chờ 24 giờ hay 1 giờ. Trong DBeaver, sửa `expiresAt` của token đó thành thời điểm trong quá khứ.
   Dùng DB để *chuẩn bị dữ liệu* vẫn là black-box testing, vì ta không đọc code để suy ra hành vi.
3. **Rate limit** (R34, R35, S07–S09, F09): bật `RATE_LIMIT_ENABLED=true` trong `backend/.env` rồi khởi động lại backend. Chạy xong nhớ tắt (Compass §6.5).

## 5. Cổng chất lượng (kết quả)
| Kiểm tra | Kết quả |
|---|---|
| Mọi AC/BR có ≥ 1 case | Đạt: 21/21 AC, 19/19 BR. Lần chạy đầu **thiếu BR-05** (vai trò CUSTOMER), đã thêm R36 |
| Dữ liệu có phân vùng + biên; vòng đời có chuyển trạng thái không hợp lệ | Đạt |
| Có đủ dương / âm / biên / kịch bản | Đạt: 20 / 42 / 22 case BVA / 6 case use case |
| Không trùng | Đạt: R26 (trùng username, đúng chữ) và R09 (trùng khác hoa/thường) kiểm 2 đặc điểm khác nhau |
| Đủ precondition, data, expected cụ thể, priority, tag | Đạt |
| Không hard-code dữ liệu môi trường; case độc lập | Đạt: Dùng biến `{...}`, mỗi case tự chuẩn bị trạng thái |
| Không vượt phạm vi story | Đạt: Ý ngoài phạm vi → §6 |

## 6. Câu hỏi còn mở (PO trả lời luôn) và ý ngoài phạm vi
| # | Phát hiện khi thiết kế | Quyết định của PO | Việc tiếp |
|---|---|---|---|
| O1 | BR-02 ghi username **không phân biệt hoa/thường khi kiểm trùng**, nhưng **khi đăng nhập** thì sao? (`LAN_TRAN` đăng nhập được không?) | **Có**, đăng nhập không phân biệt hoa/thường | Story v1.2 BR-07 · case **S14** |
| O2 | Trang Quên mật khẩu có trim và không phân biệt hoa/thường email như BR-03 không? | **Có**, áp dụng như BR-03 | Story v1.2 BR-11 · case **F11** |
| O3 | Form Đăng nhập bỏ trống username/mật khẩu: story chưa có AC | Báo lỗi tại ô, **không gửi request** (không tính vào rate limit) | Story v1.2 AC8 · case **S15** |

> **Insight:** thiết kế test case là **lần review thứ hai** của spec. Viết tới case biên mới lộ ra những chỗ mà lúc đọc story không thấy (O1–O3). Ở công ty, mấy câu này được gửi lại cho PO ngay trong sprint, không để tới lúc chạy test.

**Ngoài phạm vi M1 (ghi lại, không đưa vào suite):** đổi mật khẩu trong trang cá nhân · admin khoá/mở khoá tài khoản (M2) · refresh token, API trực tiếp (Sprint 2) · XSS/SQL injection trong form (security demo S3).

## 7. Việc của bạn (theo thứ tự)

### 7.1 Review bộ case (45 phút): ghi ít nhất 3 phát hiện
Mở file CSV bằng **Edit CSV** trong VS Code. Chọn **10 case**: tất cả case P1 của US-M1-02 (S01–S06, S10) và 3 case bất kỳ khác. Với mỗi case, hỏi 5 câu:
1. Tiêu đề đọc lên có biết ngay case kiểm cái gì và khác case bên cạnh ở đâu không?
2. Một người mới có làm theo các bước được không?
3. Expected result có **kiểm chứng được** không (thông báo, mã lỗi, trang cụ thể)?
4. Tag có trỏ đúng AC/BR không? Mở story ra đối chiếu.
5. Priority có hợp lý với rủi ro không?

Ghi phát hiện vào bảng ở §9 cuối file này. Phát hiện có thể là: case sai, case thiếu, priority chưa hợp lý, hoặc case không chạy được trên môi trường của bạn.

**5 case nên soi kỹ nhất**, vì chúng phụ thuộc cách hiểu:
- **R12** email có khoảng trắng *được chấp nhận*, trong khi R10 email sai định dạng *bị từ chối*. Có mâu thuẫn không?
- **S07** lần thứ 5 *vẫn được*: có đúng với "5 lần/phút" ở BR-09 không?
- **S12** giỏ hàng *còn* sau khi bị đá ra: kiểm cả M5, có nên tách case không?
- **R29** phải có **đúng 1** email mới: kiểm được bằng cách nào?
- **R36** `/admin` có phải URL thật của trang quản trị không? Mở app ra kiểm.

### 7.2 Import vào Qase (10 phút)
1. Qase → project **LINEA** → Repository. **Xoá suite `M1 Auth` đang trống**: file import sẽ tự tạo suite `M1 Auth` kèm 3 suite con.
2. Mở menu import (**Import** / **Import data**) → nguồn **Qase.io** → chọn CSV → upload `qase-import/M1-auth_qase-import.csv`.
3. Kết quả mong đợi: suite `M1 Auth` có 3 suite con, tổng **62 case**. Mở F03: thấy 4 bước, 3 kết quả mong đợi.
4. Nếu import báo lỗi cột: tạo 1 case nháp bằng tay trong Qase → **Export CSV** → gửi tôi dòng header. Tôi sẽ sửa file cho khớp đúng phiên bản Qase của bạn.
   Skill có quy tắc "không bao giờ tự bịa header của tool". File này dựng theo tài liệu CSV v2 của Qase, nhưng tài khoản của bạn mới là thứ kiểm chứng cuối cùng.

### 7.3 Chạy test: để buổi sau
Tạo Test Run **"Run #1 – M1 Auth"**, ghi commit hash của repo app vào mô tả. Chạy theo thứ tự **P1 → P2 → P3**. Gặp lỗi thì ghi nhanh vào chat: tên case, thấy gì, ảnh. Tôi nháp bug, bạn xác nhận rồi log Jira.

## 8. Insight dự án thật
- **62 case cho 3 story là bình thường.** Form đăng ký có 6 trường, mỗi trường 4–6 case biên/âm. Ở công ty, bộ case form thường được viết **1 lần**, dùng lại mãi cho regression, nên đáng đầu tư.
- **42/62 là case âm.** Bug thật nằm ở đường âm và biên nhiều hơn đường "happy".
- **Gắn tag là để đo.** Sau này lọc `tech-bva` thì biết đã phủ bao nhiêu biên; lọc `US-M1-02-AC4` thì biết AC đó có bao nhiêu case. Đây là traceability theo Test Plan §13.5.
- **P1 đều được đặt `to-be-automated`.** 23 case P1 sẽ là ứng viên cho Playwright và Postman ở Sprint 2–3.
- **Đoán bug trước khi chạy:** các case rate limit (S07–S09, F09) và thời hạn link (F06) dễ **fail** nhất, vì tài liệu thiết kế ghi con số khác với API spec (Q1–Q3).

## 9. Phát hiện review của Thong (điền ở đây)
> 04/12: Mentor chỉ ra, Thong đọc và xác nhận. Đã sửa trong file CSV import.

| # | Case (Ref) | Phát hiện | Đề xuất sửa |
|---|---|---|---|
| 1 | R04–R26 (23 case đăng ký) | Step 1 điền sẵn giá trị hợp lệ cho chính trường đang test, step 2 lại nhập giá trị cần test → tester dễ quên xoá, chạy sai dữ liệu | Step 1 để trống trường đang test: `(leave empty, filled in step 2)` |
| 2 | 15 case có `HTTP 4xx` trong Expected (S03, S05…) | Tester chạy trên giao diện không thấy mã HTTP → không chấm Pass/Fail được phần đó | Thêm precondition: mở DevTools > Network |
| 3 | Tất cả 62 case | Cột description ghi story **v1.1**, story đã lên **v1.2** → truy vết sai phiên bản | Đổi thành v1.2 |
| 4 | R12 | Title hứa "stored trimmed" nhưng Expected chỉ kiểm email gửi tới; data `'  ' + {new_email}` là cú pháp lập trình | Thêm step 4 đăng ký lại cùng email không khoảng trắng → mong đợi 409; data viết thành "2 spaces + {new_email} + 2 spaces" |
| Đã xem | S07 / S08 | Đã kiểm: BR-09 "5 lần/phút" → lần 5 được xử lý, lần 6 bị chặn (429). **Đúng**, không sửa | — |

**Câu phỏng vấn:** *"Bộ 62 case do AI viết, bạn review trong 45 phút. Bạn ưu tiên soi những case nào trước, vì sao?"*
Gợi ý: P1, case phụ thuộc cách hiểu spec, và case khó chạy trên môi trường.
