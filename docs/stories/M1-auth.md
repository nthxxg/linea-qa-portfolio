# M1 · Auth — User Stories & Acceptance Criteria (v1.2, baselined)

> **Tác giả:** PO Linea (Mentor) · **Jira:** LQ-14 · **Trạng thái:** 🟢 *Baselined, sẵn sàng thiết kế test*
> **Test basis:** `docs/api-specification/02-auth.md` (chính thức) · `ERROR-CODES.md` §2 · `docs/auth-system.md` (thiết kế, đang chờ cập nhật theo quyết định PO)
> **Use case:** UC01 Đăng ký tài khoản · UC02 Đăng nhập (`ENDPOINT-TO-UC.md`)
> **Quyết định của PO:** `docs/clarifications/M1-auth.md` (Q0–Q11) và `docs/walkthroughs/W1-m1-test-design.md` §6 (O1–O3). Mỗi chỗ thay đổi ghi `[Qn]` / `[On]`.

## Lịch sử thay đổi
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| 1.0 | 02/12/2026 | Bản nháp của PO, chờ tester review |
| 1.1 | 03/12/2026 | Áp dụng 12 câu trả lời làm rõ (Q0–Q11): chốt con số rate limit, thời hạn link, mã lỗi, quy tắc từng trường; thêm BR-16 → BR-19, AC3b |
| 1.2 | 03/12/2026 | 3 câu hỏi phát sinh khi thiết kế test (W1 §6, O1–O3): BR-07 không phân biệt hoa/thường, BR-11 chuẩn hoá email, US-M1-02 AC8 form trống |

---

## 0. Bối cảnh nghiệp vụ (PO)
Linea bán trang sức online, giá trị đơn trung bình cao. Tài khoản khách hàng giữ **lịch sử đơn, địa chỉ giao hàng và số điện thoại**, nên mất quyền kiểm soát tài khoản = mất tiền và mất niềm tin. Khách vẫn mua được mà không cần tài khoản (guest checkout, thuộc M6), vì vậy đăng ký phải **nhanh** nhưng **không để lọt tài khoản giả**.

**Ngoài phạm vi M1:** đổi mật khẩu trong trang cá nhân, quản lý user của Admin, cơ chế refresh token chạy ngầm (test ở Sprint 2 bằng Postman).

**Quy tắc chung cho mọi rate limit:** đếm theo IP, đếm **mọi request** (đúng lẫn sai); vượt giới hạn → HTTP **429** `RATE_LIMITED`, nút gửi bị vô hiệu hoá kèm đồng hồ đếm ngược.

---

## US-M1-01 · Đăng ký tài khoản
> **As a** khách vãng lai, **I want** tạo tài khoản bằng email, **so that** tôi theo dõi được đơn hàng và không phải nhập lại thông tin mỗi lần mua.

**Business rules**

| ID | Quy tắc |
|---|---|
| BR-01 | Thông tin đăng ký: họ, tên, username, email, mật khẩu (bắt buộc); số điện thoại (**không bắt buộc**) [Q9] |
| BR-02 | Username 3–30 ký tự; chỉ chữ không dấu, số, `_`; **duy nhất, không phân biệt hoa/thường** [Q9] |
| BR-03 | Email định dạng `ten@ten-mien.duoi`, tối đa 254 ký tự; **duy nhất, không phân biệt hoa/thường**; tự bỏ khoảng trắng đầu/cuối [Q9] |
| BR-04 | Mật khẩu 6–64 ký tự, không được toàn khoảng trắng, không bắt buộc loại ký tự [Q0] |
| BR-05 | Tài khoản mới có vai trò CUSTOMER |
| BR-06 | Sau khi đăng ký, gửi email chứa link xác thực, hiệu lực **24 giờ**. Gửi link mới thì link cũ hết hiệu lực [Q11] |
| BR-17 | Đăng ký giới hạn **5 lần/giờ/IP** (giảm rủi ro dò email, xem Q5) [Q5] |
| BR-18 | Họ, Tên: 1–50 ký tự mỗi trường, cho phép chữ có dấu và khoảng trắng; tự bỏ khoảng trắng đầu/cuối. Số điện thoại (nếu nhập): 10 chữ số, bắt đầu bằng `0` [Q9] |
| BR-19 | Gửi lại email xác thực tối đa **3 lần/15 phút/IP** (áp dụng cho cả khi đã và chưa đăng nhập) [Q11] |

**Acceptance Criteria**
- **AC1 · Đăng ký thành công**
  *Given* tôi ở trang Đăng ký và nhập đủ thông tin hợp lệ
  *When* tôi bấm "Đăng ký"
  *Then* tài khoản được tạo (chưa kích hoạt), tôi **không** được đăng nhập tự động, tôi thấy thông báo yêu cầu kiểm tra email, và một email xác thực được gửi tới địa chỉ đã nhập.
- **AC2 · Trùng username hoặc email** [Q4, Q5]
  *Given* username **hoặc** email đã được dùng (không phân biệt hoa/thường)
  *When* tôi bấm "Đăng ký"
  *Then* tài khoản không được tạo (HTTP **409**), và dưới đúng ô bị trùng hiện "Email đã được sử dụng" / "Tên đăng nhập đã tồn tại". Trùng cả hai → hiện cả hai.
  *Ghi chú:* việc báo "email đã được sử dụng" là **rủi ro đã chấp nhận** (dò email), được giảm bằng BR-17.
- **AC3 · Chưa xác thực thì chưa đăng nhập được** [Q7]
  *Given* tôi đã đăng ký nhưng chưa bấm link xác thực
  *When* tôi đăng nhập đúng username và mật khẩu
  *Then* tôi bị từ chối (HTTP **401** `EMAIL_NOT_VERIFIED`) và được chuyển tới trang xác thực email.
  Nếu **không còn link xác thực hợp lệ**, hệ thống tự gửi link mới và trang hiển thị "Email xác thực mới đã được gửi tới m\*\*\*@…" (email được che bớt).
- **AC4 · Xác thực email**
  *Given* tôi mở link xác thực còn hiệu lực
  *When* trang xác thực xử lý xong
  *Then* tài khoản được kích hoạt và tôi đăng nhập được.
- **AC5 · Link xác thực hết hạn, đã dùng hoặc không hợp lệ** [Q11]
  *Given* link đã quá 24 giờ, đã được dùng, đã bị thay bằng link mới, hoặc bị sửa
  *When* tôi mở link
  *Then* tôi thấy thông báo link không hợp lệ và có nút **gửi lại email xác thực** (giới hạn theo BR-19).
- **AC6 · Dữ liệu không hợp lệ** [Q9]
  *Given* tôi bỏ trống trường bắt buộc hoặc nhập vi phạm BR-02, BR-03, BR-04, BR-18
  *When* tôi bấm "Đăng ký"
  *Then* form hiển thị lỗi ngay tại trường sai và không gửi yêu cầu tạo tài khoản.

---

## US-M1-02 · Đăng nhập / Đăng xuất
> **As a** khách hàng đã có tài khoản, **I want** đăng nhập an toàn, **so that** tôi xem được đơn hàng và thanh toán nhanh hơn.

**Business rules**

| ID | Quy tắc |
|---|---|
| BR-07 | Đăng nhập bằng username + mật khẩu; username **không phân biệt hoa/thường** [O1] |
| BR-08 | Sai username hay sai mật khẩu đều trả về **cùng một** thông báo, không tiết lộ username có tồn tại hay không |
| BR-09 | Giới hạn đăng nhập **5 lần/1 phút/IP** [Q1] |
| BR-10 | Phiên đăng nhập: access token 15 phút, refresh token 7 ngày; hệ thống tự gia hạn, người dùng không phải đăng nhập lại trong 7 ngày nếu vẫn hoạt động **trên cùng thiết bị** [Q8] |
| BR-16 | **Mỗi tài khoản chỉ có 1 phiên hoạt động.** Đăng nhập ở thiết bị/trình duyệt mới → phiên cũ bị đăng xuất ở lần thao tác tiếp theo. Giỏ hàng vẫn giữ vì gắn với tài khoản [Q8] |

**Acceptance Criteria**
- **AC1 · Đăng nhập thành công** [Q10]
  *Given* tài khoản đã xác thực email và đang hoạt động
  *When* tôi nhập đúng username và mật khẩu
  *Then* tôi được đăng nhập, header hiển thị tên của tôi, và tôi được đưa về **trang đã yêu cầu tôi đăng nhập** (ví dụ trang Thanh toán). Nếu tôi tự mở trang Đăng nhập → về **Trang chủ**.
- **AC2 · Sai thông tin**
  *Given* tôi nhập sai username hoặc sai mật khẩu
  *When* tôi bấm "Đăng nhập"
  *Then* tôi thấy lỗi inline "Thông tin đăng nhập không chính xác" và vẫn ở trang đăng nhập (HTTP 401 `INVALID_CREDENTIALS`).
- **AC3 · Tài khoản bị khoá, mật khẩu đúng** [Q6]
  *Given* tài khoản đã bị Admin vô hiệu hoá
  *When* tôi đăng nhập **đúng** username và mật khẩu
  *Then* tôi thấy hộp thoại "Tài khoản bị khoá, liên hệ admin" (HTTP **403** `ACCOUNT_DISABLED`).
- **AC3b · Tài khoản bị khoá, mật khẩu sai** [Q6]
  *Given* tài khoản đã bị Admin vô hiệu hoá
  *When* tôi đăng nhập với mật khẩu **sai**
  *Then* tôi thấy đúng thông báo của AC2 (không tiết lộ tài khoản đang bị khoá).
- **AC4 · Vượt giới hạn số lần thử** [Q1]
  *Given* tôi đã gửi 5 lần đăng nhập trong vòng 1 phút từ cùng IP
  *When* tôi thử lần thứ 6 trong cùng phút đó
  *Then* yêu cầu bị chặn (HTTP 429), nút "Đăng nhập" bị vô hiệu hoá kèm đồng hồ đếm ngược; sau 1 phút tôi thử lại được.
- **AC5 · Đăng xuất**
  *Given* tôi đang đăng nhập
  *When* tôi bấm "Đăng xuất"
  *Then* tôi trở về trạng thái khách vãng lai và không còn truy cập được trang cần đăng nhập (ví dụ: Đơn hàng của tôi).
- **AC6 · Chặn trang cần đăng nhập**
  *Given* tôi chưa đăng nhập
  *When* tôi mở trực tiếp URL của trang cần đăng nhập
  *Then* tôi được chuyển tới trang đăng nhập, và sau khi đăng nhập thành công thì quay lại đúng trang đó (AC1).
- **AC7 · Đăng nhập ở thiết bị thứ hai** [Q8]
  *Given* tôi đang đăng nhập ở trình duyệt A
  *When* tôi đăng nhập cùng tài khoản ở trình duyệt B, rồi quay lại trình duyệt A và thao tác
  *Then* trình duyệt A bị đưa về trang đăng nhập; giỏ hàng vẫn còn sau khi đăng nhập lại.
- **AC8 · Bỏ trống thông tin đăng nhập** [O3]
  *Given* tôi ở trang Đăng nhập
  *When* tôi để trống username và/hoặc mật khẩu rồi bấm "Đăng nhập"
  *Then* lỗi "bắt buộc" hiện tại ô trống, **không gửi request** (không tính vào giới hạn BR-09).

---

## US-M1-03 · Quên mật khẩu / Đặt lại mật khẩu
> **As a** khách hàng quên mật khẩu, **I want** đặt lại mật khẩu qua email, **so that** tôi lấy lại được tài khoản mà không cần liên hệ cửa hàng.

**Business rules**

| ID | Quy tắc |
|---|---|
| BR-11 | Người dùng nhập email để yêu cầu đặt lại mật khẩu; email được xử lý như BR-03 (bỏ khoảng trắng đầu/cuối, không phân biệt hoa/thường) [O2] |
| BR-12 | Hệ thống **luôn** báo "đã gửi email" dù email có tồn tại hay không (chống dò email) |
| BR-13 | Link đặt lại có hiệu lực **1 giờ** và chỉ dùng được **1 lần**. Yêu cầu link mới → **mọi link cũ chưa dùng hết hiệu lực** [Q2] |
| BR-14 | Giới hạn yêu cầu đặt lại **3 lần/1 giờ/IP** [Q3] |
| BR-15 | Sau khi đặt lại mật khẩu thành công, mọi phiên đăng nhập trên mọi thiết bị bị đăng xuất |

**Acceptance Criteria**
- **AC1 · Yêu cầu đặt lại**
  *Given* tôi ở trang "Quên mật khẩu"
  *When* tôi nhập email và bấm "Gửi"
  *Then* tôi thấy thông báo đã gửi email; nếu email có trong hệ thống thì một email chứa link đặt lại được gửi đi.
- **AC2 · Email không tồn tại**
  *Given* email không thuộc tài khoản nào
  *When* tôi bấm "Gửi"
  *Then* tôi thấy **cùng thông báo** như AC1 (HTTP 200) và không có email nào được gửi.
- **AC3 · Đặt mật khẩu mới**
  *Given* tôi mở link còn hiệu lực
  *When* tôi nhập mật khẩu mới (theo BR-04), xác nhận lại trùng khớp và bấm "Lưu"
  *Then* mật khẩu được đổi, tôi được chuyển tới trang Đăng nhập, đăng nhập được bằng mật khẩu mới và **không** đăng nhập được bằng mật khẩu cũ.
- **AC4 · Link hết hạn, đã dùng hoặc đã bị thay** [Q2]
  *Given* link đã quá 1 giờ, đã được dùng, hoặc tôi đã yêu cầu link mới hơn
  *When* tôi mở link hoặc bấm "Lưu"
  *Then* tôi thấy thông báo link không hợp lệ và có nút yêu cầu link mới.
- **AC5 · Vượt giới hạn yêu cầu** [Q3]
  *Given* tôi đã yêu cầu 3 lần trong vòng 1 giờ
  *When* tôi bấm "Gửi" lần thứ 4
  *Then* yêu cầu bị chặn (HTTP 429) và tôi thấy thông báo thử lại sau.

---

## Ghi chú cho tester
- Story đã **baseline v1.1**. Mọi hành vi của app khác với file này → log **bug** trên Jira, kèm link tới câu hỏi `Qn` tương ứng làm bằng chứng.
- Bước tiếp theo: knowledge doc **K2 (EP, BVA, Error guessing)** → thiết kế test case trên Qase, suite `M1 Auth`.
