# M1 · Auth — Clarification Log (Tester ↔ PO)

> **Story:** `docs/stories/M1-auth.md` v1.0 → **v1.1** · **Jira:** LQ-14 · **Tester:** Thong · **PO:** Mentor · **Ngày:** 03/12/2026
> **Cách làm:** `docs/knowledge/K1b-cheatsheet-cau-hoi-lam-ro.md` (6 câu thần chú + quy trình 5 bước).
> **Bản này là bài mẫu đầy đủ do Mentor làm** (theo yêu cầu của Intern) để học quy trình. Từ M5, Intern tự làm theo đúng khuôn này.
> **Tài liệu đã đối chiếu:** `02-auth.md` (API spec, **nguồn chính thức**) · `ERROR-CODES.md` §2 · `auth-system.md` (tài liệu thiết kế)

## Quy tắc PO dùng để quyết định khi tài liệu mâu thuẫn
1. **API spec (`02-auth.md`) + `ERROR-CODES.md` thắng** tài liệu thiết kế (`auth-system.md`). Tài liệu thiết kế được ghi là **cần cập nhật**.
2. Nếu app chạy khác với quyết định trong file này → tester log **bug**, kèm link tới câu hỏi tương ứng làm bằng chứng.

## Tổng quan
| # | Dòng trong story | Loại | Câu thần chú |
|---|---|---|---|
| Q0 | US-M1-01 BR-04 mật khẩu | Boundary + Omission | Bao nhiêu? · Sai thì sao? |
| Q1 | US-M1-02 BR-09 giới hạn đăng nhập | Contradiction | Bao nhiêu? · Ai nói khác? |
| Q2 | US-M1-03 BR-13 thời hạn link đặt lại | Contradiction + Ambiguity | Nghĩa là gì? · Ai nói khác? |
| Q3 | US-M1-03 BR-14 giới hạn "Quên mật khẩu" | Contradiction | Bao nhiêu? · Ai nói khác? |
| Q4 | US-M1-01 AC2 trùng username/email | Contradiction + Ambiguity | Ai nói khác? · Sai thì sao? |
| Q5 | US-M1-01 AC2 ↔ US-M1-03 BR-12 | Security | Lộ gì không? |
| Q6 | US-M1-02 AC3 tài khoản bị khoá | Contradiction + Security | Ai nói khác? · Lộ gì không? |
| Q7 | US-M1-01 AC3 đăng nhập khi chưa xác thực | Contradiction + Omission | Ai nói khác? · Lần 2 thì sao? |
| Q8 | US-M1-02 BR-10 phiên đăng nhập | State/Flow + Omission | Lần 2 thì sao? |
| Q9 | US-M1-01 BR-02, AC6 định dạng dữ liệu | Omission + Boundary | Bao nhiêu? · Sai thì sao? |
| Q10 | US-M1-02 AC1 "trang trước đó" | Ambiguity | Nghĩa là gì? |
| Q11 | US-M1-01 AC5 gửi lại email xác thực | Omission | Lần 2 thì sao? · Bao nhiêu? |

---

### Q0 · US-M1-01 BR-04 · Boundary + Omission
- **Cách tìm ra:** Gạch chân "tối thiểu **6**" → *Bao nhiêu?*: có min, vậy max? → `grep -i "password"` → không tài liệu nào nói max hay loại ký tự.
- **Ngữ cảnh:** Story ghi "Mật khẩu tối thiểu 6 ký tự". `auth-system.md` §4 ghi `password (6+ chars)`. `02-auth.md` chỉ ghi mật khẩu được hash, **không có** độ dài tối đa hay loại ký tự.
- **Câu hỏi:** Mật khẩu có **độ dài tối đa** và có **bắt buộc loại ký tự** không?
- **Đề xuất:** (A) 6–64 ký tự, không bắt buộc loại ký tự · (B) 8–64 ký tự, bắt buộc ít nhất 1 chữ và 1 số
- **Ảnh hưởng:** Giá trị biên cho BVA (5/6/7 và 63/64/65) và các case âm về loại ký tự.
- **Trả lời PO:** **(A) 6–64 ký tự**, không bắt buộc loại ký tự, **không được toàn khoảng trắng**. Giữ 6 vì API spec và app đã dùng; đổi sang 8 là change request riêng.
- **Cập nhật vào:** BR-04 (v1.1)
- 💡 **Insight:** "Tối thiểu X" mà không có "tối đa" là lỗ hổng **phổ biến nhất** trong spec. Thiếu max thì không làm được BVA, và đôi khi app crash khi nhận chuỗi 10.000 ký tự.

### Q1 · US-M1-02 BR-09 · Contradiction
- **Cách tìm ra:** BR-09 ghi "giới hạn… **theo `02-auth.md`**" → *Bao nhiêu?*: story không có số → `grep -i "rate\|attempts"` → 2 tài liệu ra 2 con số khác nhau.
- **Ngữ cảnh:** `02-auth.md` (signin): "Rate-limited **5 lần/phút/IP**". `auth-system.md` §3.1 và §5: "**10/15min**", "max 10 attempts per 15 minutes per IP".
- **Câu hỏi:** Giới hạn đăng nhập đúng là **5 lần/1 phút** hay **10 lần/15 phút** cho mỗi IP? Đếm **mọi lần thử** hay chỉ **lần sai**?
- **Đề xuất:** (A) 5 lần/1 phút, đếm mọi lần thử · (B) 10 lần/15 phút, đếm mọi lần thử
- **Ảnh hưởng:** Case biên của AC4: lần thứ 5 vẫn được, lần thứ 6 bị chặn (hoặc 10/11). Thời gian chờ để test "hết bị chặn".
- **Trả lời PO:** **(A) 5 lần/1 phút/IP, đếm mọi request** (cả đúng lẫn sai), theo API spec. Lần thứ 6 trong cùng 1 phút → 429 `RATE_LIMITED`; sau 1 phút được thử lại. `auth-system.md` cần cập nhật.
- **Cập nhật vào:** BR-09, AC4 (v1.1)
- 💡 **Insight:** Câu "theo tài liệu X" trong story là tín hiệu **phải mở tài liệu X ra kiểm**. Mâu thuẫn số giữa 2 tài liệu rất hay gặp khi một bên được cập nhật còn bên kia thì không.

### Q2 · US-M1-03 BR-13 · Contradiction + Ambiguity
- **Cách tìm ra:** "Link **có thời hạn**" → *Nghĩa là gì?*: bao lâu? → `grep -i "hiệu lực\|ttl"` → 1h vs 15 phút.
- **Ngữ cảnh:** `02-auth.md` (forgot-password): "token có hiệu lực **1h**". `auth-system.md` §8: "PasswordResetToken (**15-minute TTL**)". Story chỉ ghi "có thời hạn và chỉ dùng được một lần".
- **Câu hỏi:** Link đặt lại mật khẩu hết hạn sau **1 giờ** hay **15 phút**? Khi người dùng yêu cầu link mới, **link cũ** còn dùng được không?
- **Đề xuất:** (A) 1 giờ; link mới vô hiệu hoá link cũ · (B) 15 phút; link cũ vẫn dùng được tới khi hết hạn
- **Ảnh hưởng:** Case "link hết hạn" (AC4) cần biết mốc thời gian; thêm case "dùng link cũ sau khi đã xin link mới".
- **Trả lời PO:** **(A) 1 giờ** (theo API spec). Yêu cầu link mới thì **mọi link cũ chưa dùng bị vô hiệu hoá**. Link chỉ dùng **1 lần**.
- **Cập nhật vào:** BR-13, AC4 (v1.1)
- 💡 **Insight:** Tester **không chờ** 1 giờ thật để test hết hạn. Khi tới bước chạy test, có 2 cách: nhờ Dev giảm TTL trên môi trường test, hoặc sửa `expiresAt` trong DB `linea_test` (Sprint 2: SQL).

### Q3 · US-M1-03 BR-14 · Contradiction
- **Cách tìm ra:** BR-14 "giới hạn số lần yêu cầu" → *Bao nhiêu?* → cùng lệnh `grep "rate"` ở Q1 → thấy thêm forgot-password: 3/giờ vs 3/15 phút.
- **Ngữ cảnh:** `02-auth.md`: "Rate-limited **3 lần/giờ/IP**". `auth-system.md` §3.1 và §8: "**3/15min**".
- **Câu hỏi:** Giới hạn "Quên mật khẩu" là **3 lần/1 giờ** hay **3 lần/15 phút** cho mỗi IP?
- **Đề xuất:** (A) 3 lần/1 giờ · (B) 3 lần/15 phút
- **Ảnh hưởng:** Case biên AC5: lần 3 được, lần 4 bị chặn; thời gian chờ để thử lại.
- **Trả lời PO:** **(A) 3 lần/1 giờ/IP** (theo API spec). Lần 4 trong 1 giờ → 429.
- **Cập nhật vào:** BR-14, AC5 (v1.1)
- 💡 **Insight:** Tìm được 1 mâu thuẫn thì **tìm tiếp cùng loại** ở chỗ khác. Một lệnh `grep` cho ra 2 câu hỏi (Q1 và Q3).

### Q4 · US-M1-01 AC2 · Contradiction + Ambiguity
- **Cách tìm ra:** AC2 "thông báo lỗi cho biết thông tin đã được sử dụng" → *Sai thì sao?*: báo **chung** hay báo **từng trường**? → `grep "409\|400"` → mã lỗi khác nhau.
- **Ngữ cảnh:** `02-auth.md`: `409` "Email hoặc username đã được sử dụng". `auth-system.md` §4: `400` "Email đã được đăng ký" / `400` "Tên đăng nhập đã tồn tại" (2 thông báo riêng).
- **Câu hỏi:** Trùng dữ liệu trả mã **409 hay 400**? Thông báo **gộp chung** hay **riêng cho từng trường**?
- **Đề xuất:** (A) 409, thông báo riêng từng trường, hiện ngay dưới ô bị trùng · (B) 400, một thông báo chung
- **Ảnh hưởng:** Expected result của case trùng email, trùng username, trùng cả hai; assertion status code ở Sprint 2 (Postman).
- **Trả lời PO:** **(A) 409** (theo API spec + quy ước 409 = xung đột dữ liệu trong `ERROR-CODES.md` §3). Thông báo **riêng**: "Email đã được sử dụng" / "Tên đăng nhập đã tồn tại", hiển thị dưới đúng ô. Trùng cả hai → báo cả hai. *(Xem Q5 về rủi ro bảo mật.)*
- **Cập nhật vào:** AC2 (v1.1)
- 💡 **Insight:** Cùng một lỗi mà 2 tài liệu ghi 2 status code khác nhau là chuyện thường. Hỏi ngay từ bây giờ để Sprint 2 viết assertion Postman không phải đoán.

### Q5 · US-M1-01 AC2 ↔ US-M1-03 BR-12 · Security
- **Cách tìm ra:** *Lộ gì không?*: BR-12 cố tình **giấu** email có tồn tại hay không, còn AC2 lại **báo** "email đã được sử dụng" → hai chính sách ngược nhau. Không cần `grep`, chỉ cần đặt 2 dòng cạnh nhau.
- **Ngữ cảnh:** BR-12 (+ `02-auth.md`: "luôn trả 200 để tránh user enumeration"). Nhưng AC2 của Đăng ký cho người lạ kiểm tra được email nào đã có tài khoản.
- **Câu hỏi:** Chấp nhận việc trang Đăng ký để lộ "email đã có tài khoản" không, khi trang Quên mật khẩu đã cố giấu điều đó?
- **Đề xuất:** (A) Chấp nhận (ưu tiên trải nghiệm), giảm rủi ro bằng rate limit cho Đăng ký · (B) Đăng ký luôn báo "Kiểm tra email để tiếp tục", người đã có tài khoản nhận email thông báo
- **Ảnh hưởng:** Expected result của AC2; thêm 1 rủi ro vào Test Plan §12.
- **Trả lời PO:** **(A) Chấp nhận có điều kiện.** Lý do: khách mua trang sức cần biết ngay vì sao không đăng ký được; phương án B làm tăng tỉ lệ bỏ đăng ký. Ghi thành **rủi ro đã chấp nhận** (Test Plan §12). Bổ sung **BR-17: Đăng ký giới hạn 5 lần/giờ/IP** để chống dò hàng loạt.
- **Cập nhật vào:** AC2, BR-17 mới (v1.1) · Test Plan §12 (Sprint Review 1)
- 💡 **Insight:** Không phải câu hỏi bảo mật nào cũng kết thúc bằng "sửa cho an toàn tuyệt đối". PO cân **bảo mật và kinh doanh**. Việc của tester là **làm lộ ra rủi ro để có người quyết định**, rồi ghi lại quyết định đó.

### Q6 · US-M1-02 AC3 · Contradiction + Security
- **Cách tìm ra:** AC3 ghi mã `ACCOUNT_DISABLED` → `grep -i "disabled\|isActive\|vô hiệu"` → ERROR-CODES ghi 403, `auth-system.md` ghi 401. Đọc tiếp §5: hệ thống **kiểm tra khoá trước, kiểm tra mật khẩu sau** → *Lộ gì không?*
- **Ngữ cảnh:** `ERROR-CODES.md` §2: `ACCOUNT_DISABLED` = **403**. `auth-system.md` §5: bước c "Check user.isActive → **401** 'Tài khoản đã bị vô hiệu hóa'" diễn ra **trước** bước d so mật khẩu. Story AC3 chỉ nói trường hợp "đăng nhập **đúng** thông tin".
- **Câu hỏi:** (1) Tài khoản bị khoá trả **403 hay 401**? (2) Nếu nhập **sai** mật khẩu cho tài khoản bị khoá, có báo "bị khoá" không?
- **Đề xuất:** (A) 403; chỉ báo "bị khoá" khi mật khẩu **đúng**, sai mật khẩu thì báo `INVALID_CREDENTIALS` · (B) 401; báo "bị khoá" bất kể mật khẩu
- **Ảnh hưởng:** Thêm case "tài khoản khoá + sai mật khẩu"; assertion status code.
- **Trả lời PO:** **(A).** 403 theo `ERROR-CODES.md`. Mật khẩu sai → luôn "Thông tin đăng nhập không chính xác", để kẻ đoán mật khẩu không biết tài khoản nào đang bị khoá.
- **Cập nhật vào:** AC3 + AC3b mới (v1.1)
- 💡 **Insight:** Đọc **thứ tự các bước** trong tài liệu thiết kế cũng tìm ra lỗi. Kiểm tra trạng thái trước khi kiểm tra mật khẩu là một kiểu rò rỉ thông tin hay gặp.

### Q7 · US-M1-01 AC3 · Contradiction + Omission
- **Cách tìm ra:** AC3 "đăng nhập khi chưa xác thực" → *Ai nói khác?* → `grep -i "verif"` → `auth-system.md` §7 "Auto-Resend on Login Attempt … Returns **403**". *Lần 2 thì sao?*: hệ thống tự gửi lại email, story không nhắc.
- **Ngữ cảnh:** `ERROR-CODES.md`: `EMAIL_NOT_VERIFIED` = **401**, frontend chuyển tới `/verify-email`. `auth-system.md` §7: trả **403** và **tự gửi email xác thực mới** nếu không còn token hợp lệ.
- **Câu hỏi:** (1) Mã lỗi là **401 hay 403**? (2) Hành vi "tự gửi lại email khi đăng nhập" có phải yêu cầu chính thức không? Nếu có, người dùng có được báo là email mới đã được gửi không?
- **Đề xuất:** (A) 401; có tự gửi lại (chỉ khi link cũ đã hết hạn), màn hình báo "Đã gửi email xác thực mới" · (B) 403; không tự gửi, người dùng tự bấm "Gửi lại"
- **Ảnh hưởng:** Expected result AC3; thêm case "đăng nhập khi link cũ còn hạn" và "khi link cũ đã hết hạn".
- **Trả lời PO:** **(A).** 401 `EMAIL_NOT_VERIFIED` theo `ERROR-CODES.md`. Tự gửi lại **chỉ khi không còn link hợp lệ**, và trang `/verify-email` phải báo rõ "Email xác thực mới đã được gửi tới m\*\*\*@…" (che bớt email).
- **Cập nhật vào:** AC3 (v1.1)
- 💡 **Insight:** Tài liệu thiết kế hay chứa **hành vi ẩn** mà PO chưa từng duyệt. Khi thấy thì hỏi luôn "đây có phải yêu cầu không?". Nếu không, Dev đã làm thừa và tester sẽ không biết đâu là đúng.

### Q8 · US-M1-02 BR-10 · State/Flow + Omission
- **Cách tìm ra:** BR-10 "không phải đăng nhập lại trong 7 ngày" → *Lần 2 thì sao?*: đăng nhập trên **thiết bị thứ 2** thì thiết bị 1 thế nào? → `grep -i "session"` → `auth-system.md` §9: chỉ một phiên tại một thời điểm.
- **Ngữ cảnh:** `auth-system.md` §9: "**only one active session at a time per user**. Each new login invalidates all previous sessions." Story không nói gì về nhiều thiết bị.
- **Câu hỏi:** Khách đăng nhập trên điện thoại thì phiên trên laptop có bị **đăng xuất** không?
- **Đề xuất:** (A) Có, chỉ 1 phiên; thiết bị cũ bị đăng xuất ở lần gọi tiếp theo · (B) Không, cho phép nhiều phiên song song (tối đa 5 thiết bị)
- **Ảnh hưởng:** Thêm case 2 trình duyệt; ảnh hưởng tới giỏ hàng/checkout đang dở trên thiết bị cũ.
- **Trả lời PO:** **(A) Chỉ 1 phiên.** Lý do bảo mật: tài khoản có địa chỉ và lịch sử đơn giá trị cao. Thiết bị cũ bị chuyển về trang đăng nhập ở lần thao tác tiếp theo; giỏ hàng **vẫn giữ** vì gắn với tài khoản.
- **Cập nhật vào:** BR-10, BR-16 mới (v1.1)
- 💡 **Insight:** Câu thần chú *Lần 2 thì sao?* gồm cả **lần 2 trên chỗ khác**: tab khác, trình duyệt khác, thiết bị khác. Đây là nguồn bug "khó tái hiện" hàng đầu của e-commerce.

### Q9 · US-M1-01 BR-02, AC6 · Omission + Boundary
- **Cách tìm ra:** AC6 "nhập **sai định dạng**" → *Nghĩa là gì?*: định dạng nào đúng? → `grep -i "phone\|username (3"` → chỉ có `username (3+ chars)`, không có quy tắc email/phone.
- **Ngữ cảnh:** BR-01 liệt kê 6 trường. Chỉ có username (min 3) và password là có quy tắc. Không tài liệu nào định nghĩa: username tối đa bao nhiêu, ký tự nào được phép, có phân biệt hoa/thường không; định dạng email; số điện thoại có bắt buộc không, định dạng gì; họ/tên có giới hạn độ dài không.
- **Câu hỏi:** Quy tắc hợp lệ của **từng trường** trên form Đăng ký là gì?
- **Đề xuất:** (A) Bảng quy tắc như phần trả lời bên dưới · (B) PO gửi bảng quy tắc riêng
- **Ảnh hưởng:** Toàn bộ case EP/BVA của form Đăng ký (đây là phần lớn nhất của M1).
- **Trả lời PO:** **(A)**, chốt như sau:
  | Trường | Bắt buộc | Quy tắc |
  |---|---|---|
  | Họ, Tên | Có | 1–50 ký tự mỗi trường, cho phép chữ có dấu và khoảng trắng; tự bỏ khoảng trắng đầu/cuối |
  | Username | Có | 3–30 ký tự; chỉ chữ không dấu, số, `_`; **không phân biệt hoa/thường** (`Long1` trùng `long1`) |
  | Email | Có | Định dạng `ten@ten-mien.duoi`, tối đa 254 ký tự, không phân biệt hoa/thường, tự bỏ khoảng trắng đầu/cuối |
  | Mật khẩu | Có | 6–64 ký tự, không toàn khoảng trắng (Q0) |
  | Số điện thoại | **Không** | Nếu nhập: 10 chữ số, bắt đầu bằng `0` |
- **Cập nhật vào:** BR-02, BR-03, BR-04, BR-18 mới, AC6 (v1.1)
- 💡 **Insight:** "Sai định dạng" là từ mơ hồ kinh điển. Một câu hỏi tốt ở đây đổi lại được **cả một bảng quy tắc**, và bảng đó chính là đầu vào cho kỹ thuật EP/BVA ở bước tiếp theo.

### Q10 · US-M1-02 AC1 · Ambiguity
- **Cách tìm ra:** AC1 "đưa về **trang trước đó** (hoặc trang chủ)" → *Nghĩa là gì?*: "trước đó" là trang nào? Khi nào thì về trang chủ?
- **Ngữ cảnh:** Story không định nghĩa "trang trước đó". Ví dụ: khách bấm "Thanh toán" → bị bắt đăng nhập → sau khi đăng nhập thì về đâu? Còn nếu khách tự mở `/sign-in`?
- **Câu hỏi:** "Trang trước đó" nghĩa là **trang đã bắt người dùng đăng nhập**, hay **trang ngay trước trong lịch sử trình duyệt**?
- **Đề xuất:** (A) Trang đã bắt đăng nhập; nếu tự mở trang Đăng nhập thì về Trang chủ · (B) Luôn về Trang chủ
- **Ảnh hưởng:** Expected result của AC1 và AC6 (US-M1-02); luồng checkout M6.
- **Trả lời PO:** **(A).** Khách đang thanh toán phải quay lại đúng trang thanh toán, nếu không sẽ mất đơn. Tự mở trang Đăng nhập → về Trang chủ.
- **Cập nhật vào:** AC1 (v1.1)
- 💡 **Insight:** Những cụm như "trang trước đó", "phù hợp", "nhanh" nghe thì hiểu, nhưng **không viết Expected Result được**. Dùng phép thử duy nhất của K1b để bắt chúng.

### Q11 · US-M1-01 AC5 · Omission
- **Cách tìm ra:** AC5 "có cách gửi lại email xác thực" → *Lần 2 thì sao?*: bấm gửi lại nhiều lần? link cũ? → `grep -i "resend"` → `02-auth.md` chỉ ghi "Rate-limited" (không số); `auth-system.md` ghi 3/15min.
- **Ngữ cảnh:** `02-auth.md` (resend-verification-by-email): "Rate-limited", **không có con số**. `auth-system.md` §7: "3 attempts per 15 minutes", tạo token mới 24 giờ. Story không nói gì.
- **Câu hỏi:** Được gửi lại email xác thực **tối đa bao nhiêu lần**? Link cũ còn dùng được sau khi gửi link mới không?
- **Đề xuất:** (A) 3 lần/15 phút; link mới vô hiệu hoá link cũ · (B) Không giới hạn; mọi link còn hạn đều dùng được
- **Ảnh hưởng:** Case biên lần 3/lần 4; case "dùng link cũ sau khi gửi lại".
- **Trả lời PO:** **(A) 3 lần/15 phút/IP**, áp dụng cho cả 2 endpoint gửi lại. Gửi link mới thì link cũ hết hiệu lực. `02-auth.md` cần bổ sung con số.
- **Cập nhật vào:** BR-06, AC5, BR-19 mới (v1.1)
- 💡 **Insight:** API spec ghi "Rate-limited" mà không có số cũng là lỗi tài liệu (Omission). Khi API spec thiếu, tài liệu thiết kế là **gợi ý**, nhưng vẫn phải được PO xác nhận.

---

## Tổng kết review
- **Số câu:** 12 (Q0–Q11) · Contradiction 7 · Omission 5 · Ambiguity 3 · Boundary 2 · Security 2 · State/Flow 1 *(một câu có thể thuộc nhiều loại)*
- **Câu thần chú hiệu quả nhất:** **Ai nói khác?** (7 câu). Hai tài liệu viết ở hai thời điểm khác nhau nên lệch số liệu.
- **Lệnh dùng nhiều nhất:** `grep -n -i "<từ khoá>" 02-auth.md ERROR-CODES.md auth-system.md`
- **Việc phát sinh cho Dev/PO (ngoài phạm vi tester):** cập nhật `auth-system.md` theo các quyết định Q1–Q4, Q6, Q7; bổ sung con số rate limit vào `02-auth.md` (Q11).

## 📌 Ghi nhớ (chép vào learning log)
1. **Phép thử duy nhất:** không viết được Expected Result → đó là câu hỏi.
2. **Không đọc cả tài liệu.** Lấy từ khoá trong story → `grep` → so sánh.
3. **Con số và mã lỗi** là nơi mâu thuẫn hay nằm nhất: `grep` mọi con số.
4. Tìm được 1 mâu thuẫn → **tìm tiếp cùng loại** ở chỗ khác.
5. Đặt **2 dòng story cạnh nhau** để tìm chính sách ngược nhau (Q5).
6. Đọc **thứ tự các bước** trong tài liệu thiết kế (Q6).
7. Tài liệu thiết kế hay có **hành vi ẩn** chưa được duyệt (Q7).
8. *Lần 2 thì sao?* gồm cả **thiết bị khác, tab khác** (Q8).
9. Tester **làm lộ ra rủi ro**; PO **quyết định**; tester **ghi lại quyết định** (Q5).
