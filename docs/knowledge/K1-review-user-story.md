# K1 · Review user story và đặt câu hỏi làm rõ (Static testing)

> **Đọc:** khoảng 12 phút · **Dùng cho:** bước 2 của mọi module (ROADMAP §3) · **Nguồn:** ISTQB CTFL v4.0.1 §3.1, §3.2, §4.5 · Bài giảng 11 *Static testing*

---

## 1. Ba ý cần nhớ

1. **Static testing = tìm lỗi mà không chạy phần mềm.** Đối tượng là tài liệu: SRS, user story, API spec, test case… (ISTQB §3.1.1). Lỗi tìm được ở giai đoạn này **rẻ nhất** để sửa (nguyên tắc *Early testing*).
2. **Tester trong team Agile không chờ có app mới test.** Tester ngồi cùng PO và Dev trong buổi **backlog refinement**, đặt câu hỏi để story đủ rõ trước khi Dev code. ISTQB gọi đó là việc tester dùng câu hỏi để *khám phá, thách thức và cải thiện* user story (§3.1).
3. **Đầu ra của bước này là danh sách câu hỏi**, chưa phải test case. Mỗi câu trả lời của PO trở thành **1 quyết định nghiệp vụ** và sau đó trở thành **expected result** trong test case.

## 2. User story và Acceptance Criteria (AC)

**Mẫu user story:** *As a* [vai trò], *I want* [mục tiêu], *so that* [giá trị] (ISTQB §4.5.1).

**3C:** **Card** (thẻ Jira) · **Conversation** (trao đổi làm rõ, chính là việc bạn sắp làm) · **Confirmation** (AC).

**AC có 2 dạng hay gặp** (ISTQB §4.5.2):

| Dạng | Ví dụ trên Linea |
|---|---|
| **Scenario** (Given/When/Then) | *Given* tài khoản chưa xác thực email · *When* đăng nhập đúng mật khẩu · *Then* bị từ chối và được chuyển tới trang xác thực email |
| **Rule** (gạch đầu dòng) | Username tối thiểu 3 ký tự |

**Story tốt theo INVEST:** Independent · Negotiable · Valuable · Estimable · Small · **Testable**.
👉 Với tester, chữ **T** là quan trọng nhất. Nếu bạn không viết được expected result cho một AC, AC đó chưa đủ rõ.

## 3. Bảy loại lỗi cần săn trong tài liệu

ISTQB §3.1.3 liệt kê các lỗi yêu cầu điển hình. Bảng dưới đây dùng chúng làm checklist, đọc từng AC và hỏi lần lượt 7 câu:

| # | Loại lỗi | Câu tự hỏi khi đọc |
|---|---|---|
| 1 | **Omission** (thiếu) | AC nói điều kiện đúng, còn khi **sai/rỗng/quá dài** thì sao? Thiếu thông báo lỗi? |
| 2 | **Ambiguity** (mơ hồ) | Có từ nào hiểu được 2 cách không? Ví dụ: "hợp lệ", "nhanh", "một số", "có thời hạn" |
| 3 | **Contradiction / Inconsistency** (mâu thuẫn) | Hai tài liệu (story, API spec, tài liệu thiết kế) có ghi **con số khác nhau** không? |
| 4 | **Inaccuracy** (không chính xác) | Ví dụ mẫu trong tài liệu có tự vi phạm quy tắc không? |
| 5 | **Boundary chưa định nghĩa** | Có min mà không có max? "tối thiểu 6" là ≥ 6 hay > 6? |
| 6 | **Trạng thái / luồng phụ** | Đang ở trạng thái X (chưa xác thực, bị khoá, token hết hạn) thì hành vi là gì? Làm 2 lần thì sao? |
| 7 | **Non-functional & bảo mật** | Thông báo lỗi có làm lộ thông tin không? Giới hạn số lần thử? Hết hạn sau bao lâu? |

> 💡 **Mẹo đọc nhanh:** gạch chân mọi **con số**, mọi **tính từ** và mọi **"hoặc"**. Lỗi tài liệu thường nằm ở đúng ba chỗ đó.

## 4. Một câu hỏi làm rõ tốt trông thế nào

Câu hỏi tốt có **4 phần**: Ngữ cảnh (dẫn nguồn) → Câu hỏi đóng → Phương án đề xuất → Ảnh hưởng tới test.

❌ **Câu hỏi kém:** *"Đăng ký thì cần những gì ạ?"* (mở, không dẫn nguồn, PO phải trả lời cả trang)

✅ **Câu hỏi tốt (ví dụ mẫu duy nhất):**
> **Q1 · US-M1-01 AC3 · Loại: Contradiction**
> **Ngữ cảnh:** AC3 ghi tài khoản chỉ đăng nhập được sau khi xác thực email. `docs/auth-system.md` §4 *Registration Flow* lại ghi API đăng ký trả về access token + refresh token ngay.
> **Câu hỏi:** Ngay sau khi đăng ký (chưa xác thực), người dùng có được coi là **đang đăng nhập** không?
> **Đề xuất:** (A) Không, chuyển sang trang "Kiểm tra email" · (B) Có, nhưng bị chặn các chức năng mua hàng.
> **Ảnh hưởng:** quyết định expected result của 3–4 test case sau khi đăng ký.

> 💡 **Kinh nghiệm nghề:**
> - **Một câu = một vấn đề.** PO trả lời được bằng 1 dòng thì càng tốt.
> - **Luôn dẫn nguồn** (file + mục). Không có nguồn thì câu hỏi dễ bị gạt đi như ý kiến cá nhân.
> - **Đưa phương án.** PO bận, chọn A hay B nhanh hơn nhiều so với tự nghĩ.
> - **Đừng hỏi điều đã ghi rõ.** Hỏi lại thứ có sẵn trong tài liệu cho thấy bạn đọc chưa kỹ.
> - Ở công ty, câu trả lời phải **ghi lại** (comment Jira hoặc file log). Lời nói miệng sẽ bị quên, và khi có tranh cãi "bug hay không bug", file log là bằng chứng của bạn.

## 5. Từ câu trả lời đến test case

```
Câu hỏi ──► PO quyết định ──► cập nhật AC ──► expected result ──► test case
   Q1            (A)           AC3 rõ hơn     "chuyển /verify-email"   LINEA-xx
```
Nếu sau này app chạy **khác** với quyết định của PO, đó là **bug**, và bạn có sẵn bằng chứng để log.

## 6. Tự kiểm tra (2 phút)

1. Static testing khác dynamic testing ở điểm nào? Cho 1 ví dụ trên Linea.
2. Vì sao câu "Mật khẩu phải đủ mạnh" là AC kém? Viết lại cho tốt hơn.
3. Bạn tìm thấy 2 tài liệu ghi 2 con số khác nhau. Bạn tự chọn con số hợp lý hơn để viết test, hay hỏi PO? Vì sao?
