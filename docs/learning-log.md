# Learning Log

## 📅 D0 – Onboarding (01–02/12/2026) · Jira LQ-9
- ✅ **Đã xong:** Git/SSH/gh · repo `linea-qa-portfolio` (Public + ruleset `protect-main`) · Jira (4 epic, 4 sprint, 10 task) · Qase (LINEA, 7 suite) · app chạy trên DB test `linea_test`
- 📦 **Sản phẩm:** github.com/nthxxg/linea-qa-portfolio · Jira `LQ` · Qase `LINEA`
- 🧪 **Test đã chạy:** C8 push thẳng lên `main` → bị chặn (GH013) ✅ PASS · Smoke test E7 (trang chủ, login admin, thêm giỏ hàng) ✅ PASS
- 🐞 **Bug mới:** 0 (1 lỗi cấu hình: ruleset không có hiệu lực khi repo Private)
- 🧠 **Học được:**
  - "Ruleset created" ≠ "đang hoạt động" → kiểm chứng hành vi (verify behavior, not status)
  - Epic ≠ Sprint ≠ Task; thêm thẻ vào sprint đang chạy = scope change
  - Test Environment: `linea_test` (TEST, được phá, reset tuỳ ý) ≠ Neon (giữ sạch để demo). Lý do: test có tính phá huỷ, cần lặp lại được (repeatable), cần cô lập (isolation)
  - Smoke test = kiểm tra build đủ ổn định trước khi test sâu
- 🔀 **Git:** `git init` vs `clone` · `.gitignore` trước commit đầu · `git status -uall` · `git check-ignore -v` · `git stash` / `git reset --hard origin/main` (`--hard` xoá cả thay đổi chưa commit → luôn `git status` trước lệnh phá huỷ)
- 🚧 **Vướng mắc:** `pbcopy` thiếu `<` · repo bị tạo Private · gõ nhầm `git status pop` (đúng: `git stash pop`)
- 🔧 **Đổi môi trường** (trong `backend/`):
  ```bash
  cp .env.test.local .env      # làm việc QA (mặc định từ nay)
  cp .env.neon.local .env      # chỉ khi thật sự cần database Neon
  ```
- ➡️ **Tiếp theo:** D1 (LQ-13): 7 nguyên tắc kiểm thử + STLC