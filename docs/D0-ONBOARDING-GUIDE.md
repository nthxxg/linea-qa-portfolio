# D0 — Onboarding: hướng dẫn từng bước (Thứ Ba 01/12/2026)

> **Mục tiêu hôm nay:** dựng xong "bàn làm việc" của một tester: Git/GitHub · repo QA · Jira · Qase · app chạy được trên **database test riêng**.
> **Thời lượng dự kiến:** khoảng 3,5 giờ. Làm **đúng thứ tự** A → F, vì phần sau dùng kết quả của phần trước.
> **Quy tắc:** xong bước nào tick `[x]` bước đó. Kẹt quá 45 phút ở một bước thì chụp lỗi và hỏi Manager.

Ký hiệu: (Terminal) = gõ lệnh trong Terminal · (Web) = thao tác trên web · **Vì sao** = lý do làm vậy (insight)

---

## PHẦN A — Đọc định hướng (20 phút)

- [ ] **A1.** (Web) Mở `docs/testing/TESTING-COMPASS.md`, đọc **§0 (cách làm việc), §1 (Product Brief), §8 (Definition of Done)**.
- [ ] **A2.** Mở `docs/testing/PROJECT-PLAN.md`, xem biểu đồ Gantt để thấy toàn cảnh 30 ngày.
- [ ] **A3.** Ghi ra giấy 3 điều chưa hiểu, để hỏi Manager trong Daily Report.

> **Vì sao:** Ở công ty, ngày đầu tiên intern **không viết test**. Bạn đọc tài liệu sản phẩm, dựng môi trường và hiểu quy trình. Hỏi sớm thì rẻ, hiểu sai rồi làm cả tuần thì đắt.

---

## PHẦN B — Cấu hình Git và GitHub (30 phút) · *Git Thực Chiến Ch2, Ch13*

- [ ] **B1.** (Terminal) Kiểm tra Git, rồi cấu hình một lần cho cả máy:
```bash
git --version
git config --global user.name  "Thong Nguyen"            # tên hiện trên commit
git config --global user.email "<email tài khoản GitHub>"
git config --global init.defaultBranch main
git config --global core.autocrlf input                   # macOS
git config --global pull.rebase true
git config --global alias.lg "log --oneline --graph --all"
git config --global --list                                # xem lại
```
> **Vì sao:** Email phải **trùng với email GitHub**. Nếu khác, commit sẽ không gắn với tài khoản của bạn, và biểu đồ đóng góp (ô xanh trên profile, thứ nhà tuyển dụng nhìn thấy) sẽ trống.

- [ ] **B2.** (Terminal) Tạo SSH key và thêm vào GitHub:
```bash
ssh-keygen -t ed25519 -C "<email GitHub>"     # Enter 3 lần
pbcopy < ~/.ssh/id_ed25519.pub                # copy public key
```
(Web) GitHub → Settings → **SSH and GPG keys** → New SSH key → dán vào → Save.
```bash
ssh -T git@github.com                         # thấy "Hi <username>!" là thành công
```
> **Vì sao:** File `id_ed25519` (không có đuôi `.pub`) là **khoá bí mật**, tuyệt đối không gửi cho ai. File `.pub` là khoá công khai, được phép dán lên GitHub.

- [ ] **B3.** (Terminal) Cài GitHub CLI:
```bash
brew install gh
gh auth login          # chọn: GitHub.com → SSH → chọn key vừa tạo → Login with a web browser
gh auth status
```

---

## PHẦN C — Tạo repo QA `linea-qa-portfolio` (40 phút) · *Ch3, Ch5, Ch12, Ch13*

- [ ] **C1.** (Terminal) Tạo repo trên GitHub và clone về **cạnh** repo app:
```bash
cd ~/src
gh repo create linea-qa-portfolio --public --clone \
  --description "QA portfolio: end-to-end testing of Linea Jewelry e-commerce (manual, API, SQL, E2E, CI)"
cd linea-qa-portfolio
```
Kết quả mong đợi:
```
~/src/
├── linea-accessorize-jewelry/   ← repo app (code sản phẩm)
└── linea-qa-portfolio/          ← repo QA (công việc của bạn)
```

- [ ] **C2.** (Terminal) Tạo khung thư mục:
```bash
mkdir -p docs/references test-cases bug-reports exploratory evidence api e2e sql perf .github/workflows
touch test-cases/.gitkeep bug-reports/.gitkeep exploratory/.gitkeep evidence/.gitkeep \
      api/.gitkeep e2e/.gitkeep sql/.gitkeep perf/.gitkeep .github/workflows/.gitkeep
```
> **Vì sao:** Git **không lưu thư mục rỗng**. File `.gitkeep` là quy ước để giữ thư mục lại trong repo.

- [ ] **C3.** (Terminal) Tạo `.gitignore` **trước khi** commit bất cứ thứ gì:
```bash
cat > .gitignore <<'EOF'
# Sách tham khảo có bản quyền, chỉ để trên máy
docs/references/

# Secret, môi trường
.env
.env.*
*.local
*postman_environment*.json

# Node / Playwright / báo cáo sinh tự động
node_modules/
test-results/
playwright-report/
newman/
.DS_Store
EOF
```
> **Vì sao:** `.gitignore` chỉ chặn được file **chưa từng được commit**. Lỡ commit `.env` rồi mới thêm vào `.gitignore` thì secret vẫn nằm trong lịch sử git (Ch2). Vì vậy bước này luôn đi trước commit đầu tiên.

- [ ] **C4.** (Terminal) Copy tài liệu từ repo app sang. Bản trong repo QA là **bản chính thức** từ nay về sau:
```bash
cp ../linea-accessorize-jewelry/docs/testing/TESTING-COMPASS.md   docs/
cp ../linea-accessorize-jewelry/docs/testing/PROJECT-PLAN.md      docs/
cp ../linea-accessorize-jewelry/docs/testing/D0-ONBOARDING-GUIDE.md docs/
cp ../linea-accessorize-jewelry/docs/testing/MENTOR-HANDOFF.md    docs/
```
Rồi chép thủ công 3 file `.md` tài liệu (ISTQB, Full Stack Testing, Git) vào `docs/references/`.

- [ ] **C5.** (Terminal) Tạo PR template, README và learning log:
```bash
cat > .github/pull_request_template.md <<'EOF'
## Mục đích
D<x> – <tên task> · Jira: LQ-<số>

## Thay đổi
-

## Bằng chứng
- [ ] Ảnh / report / link Qase run

## Checklist
- [ ] Đạt Definition of Done (TESTING-COMPASS §8)
- [ ] Commit đúng Conventional Commits, có Jira key
- [ ] Không có secret (mật khẩu, token, email thật)
- [ ] CI xanh
EOF

cat > README.md <<'EOF'
# Linea Jewelry — QA Portfolio

End-to-end testing project for the [Linea Jewelry](https://github.com/nthxxg/linea-accessorize-jewelry) e-commerce web app.

In progress — Sprint 0 (01/12/2026). See [the plan](docs/PROJECT-PLAN.md).
EOF

echo "# Learning Log" > docs/learning-log.md
```

- [ ] **C6.** (Terminal) Commit đầu tiên và push:
```bash
git status                         # đọc kỹ: docs/references/ KHÔNG được xuất hiện ở đây
git add .
git commit -m "chore: init qa portfolio repo"
git push -u origin main
git lg
```
> **Vì sao:** Nếu `git status` hiện `docs/references/` thì `.gitignore` đang sai. **Dừng lại, sửa xong rồi mới commit.** Thói quen *"đọc `git status` trước khi add"* sẽ cứu bạn nhiều lần.

- [ ] **C7.** (Web) Bật **branch protection**: repo → Settings → Branches → Add branch ruleset (hoặc *Add rule*) cho `main`:
  - Require a pull request before merging (Required approvals: **0**, vì bạn làm một mình)
  - Block force pushes
  - Require linear history
  - **Do not allow bypassing the above settings** (bản *classic*) hoặc để trống **Bypass list** (bản *ruleset*). Thiếu bước này thì bạn, với quyền admin, vẫn push thẳng được.
  - Chưa bật: Require status checks: **để đến D24**, khi đã có CI

> **Vì sao:** Từ giờ chính bạn cũng **không push thẳng vào `main`** được. Mọi thay đổi đều đi qua PR, giống công ty thật, và lịch sử PR là bằng chứng quy trình làm việc trên portfolio.

- [ ] **C8.** (Terminal) Kiểm tra protection hoạt động. Lệnh push dưới đây **phải bị từ chối**:
```bash
echo "test" >> README.md && git commit -am "test: protection" && git push
# Trường hợp 1: thấy "protected branch" / rejected → ĐÚNG. Commit thử chưa lên remote nên hoàn tác an toàn:
git reset --hard HEAD~1
# Trường hợp 2: push THÀNH CÔNG → bạn vừa tìm ra "bug cấu hình" đầu tiên!
#   Commit đã lên remote nên KHÔNG dùng reset (Ch11). Dùng revert:
#   git revert HEAD --no-edit && git push
#   rồi quay lại C7 bật chặn bypass và chạy lại C8.
```
> **Vì sao:** Đây là **test đầu tiên của bạn**: bạn kiểm chứng một cấu hình hoạt động đúng thay vì tin rằng nó đúng. `reset --hard` ở đây an toàn vì commit đó **chưa lên remote** (Ch11).

---

## PHẦN D — Jira và Qase (40 phút)

### Jira: quản lý công việc và bug
- [ ] **D1.** (Web) Vào atlassian.com → *Get it free* → Jira → tạo site (ví dụ `thong-qa.atlassian.net`).
- [ ] **D2.** Tạo project: template **Scrum** · tên `Linea QA` · key **`LQ`**.
- [ ] **D3.** Board settings → Columns: `To Do` → `In Progress` → **`In Review`** (thêm cột này) → `Done`.
- [ ] **D4.** Tạo **4 Epic**: `Sprint 1 – Manual Foundation` · `Sprint 2 – API & Data` · `Sprint 3 – Automation & CI` · `Sprint 4 – Release & Portfolio`.
- [ ] **D5.** Backlog → tạo Task `D0 – Onboarding` (dùng số của nó cho PR ở F2) → tạo tiếp Task cho D1 → D9 (tiêu đề: `D1 – Testing principles + STLC`…), gắn vào Epic Sprint 1.
- [ ] **D6.** *Create sprint* → `Sprint 1` · 02/12 → 10/12 · Sprint Goal: *"Test Plan approved; test cases cho M1/M5/M6/M8/M9/M10 trên Qase; bug đầu tiên trên Jira"* → kéo 9 task vào → **Start sprint**.

> **Vì sao:** Jira sẽ tự đánh số (`LQ-1`, `LQ-2`…). **Dùng đúng số Jira cấp** trong tên branch và commit. Đó là sợi dây truy vết **task ↔ branch ↔ PR ↔ commit**.
> **Vì sao:** Cột `In Review` ứng với lúc PR đang chờ Manager review. Bảng Jira và GitHub sẽ khớp nhau.

### Qase: quản lý test case
- [ ] **D7.** (Web) Đăng ký qase.io (gói Free) → Create project: tên `Linea`, code **`LINEA`**, chế độ Private.
- [ ] **D8.** Tạo **suite** cho các module ưu tiên: `M1 Auth`, `M5 Cart`, `M6 Checkout`, `M7 Payment`, `M8 Voucher`, `M9 Order Admin`, `M10 Return`. Các module khác tạo sau khi cần.

> **Vì sao:** Chưa viết test case hôm nay. Suite là "kệ sách": dựng kệ trước, sách (test case) xếp vào từ D5.

---

## PHẦN E — Chạy app trên database TEST riêng (60 phút)

> **Quan trọng nhất hôm nay.** `backend/.env` hiện trỏ tới **Neon (database thật)**. Lệnh `prisma migrate reset` sẽ **xoá sạch** database mà nó trỏ tới. Làm đúng từng bước.

- [ ] **E1.** (Terminal) Cài PostgreSQL trên máy:
```bash
brew install postgresql@16
echo 'export PATH="/opt/homebrew/opt/postgresql@16/bin:$PATH"' >> ~/.zshrc && source ~/.zshrc
brew services start postgresql@16
createdb linea_test
psql -l | grep linea_test           # thấy dòng linea_test là OK
```

- [ ] **E2.** (Terminal) **Sao lưu** file env đang trỏ tới Neon:
```bash
cd ~/src/linea-accessorize-jewelry/backend
cp .env .env.neon.local             # bản sao lưu (đã bị gitignore bởi pattern .env.*.local)
```

- [ ] **E3.** (Terminal) Tạo file env cho môi trường test (thay `mista` bằng username máy bạn nếu khác; kiểm tra bằng `whoami`):
```bash
cat > .env.test.local <<'EOF'
DATABASE_URL="postgresql://mista@localhost:5432/linea_test"
DIRECT_URL="postgresql://mista@localhost:5432/linea_test"
JWT_SECRET="test-jwt-secret-local"
JWT_REFRESH_SECRET="test-refresh-secret-local"
JWT_EXPIRES_IN="15m"
JWT_REFRESH_EXPIRES_IN="7d"
PORT=3001
CORS_ORIGIN="http://localhost:8080"
FRONTEND_URL="http://localhost:8080"
NODE_ENV="development"
ENABLE_CRON=false
RATE_LIMIT_ENABLED=false
EOF
```
Sau đó copy thêm các dòng `CLOUDINARY_*`, `SMTP_*`, `VNPAY_*` từ `.env.neon.local` sang (upload ảnh, gửi mail và VNPay sandbox cần chúng). `JWT_EXPIRES_IN` và `JWT_REFRESH_EXPIRES_IN` ở trên chỉ là giá trị gợi ý: nếu `.env.neon.local` có sẵn hai dòng này thì dùng giá trị trong đó.
> **Vì sao:** `DIRECT_URL` là bắt buộc vì `schema.prisma` khai báo `directUrl = env("DIRECT_URL")`. Thiếu dòng này thì Prisma báo lỗi.

- [ ] **E4.** (Terminal) Chuyển sang môi trường test, rồi **kiểm tra trước khi xoá**:
```bash
cp .env.test.local .env
grep -E "^(DATABASE_URL|DIRECT_URL)" .env     # BẮT BUỘC thấy "localhost" ở cả 2 dòng
```
> Thấy chữ `neon` thì **DỪNG LẠI**, không chạy bước E5.

- [ ] **E5.** (Terminal) Dựng database từ đầu và nạp dữ liệu mẫu:
```bash
npm install
npx prisma migrate reset             # gõ y để xác nhận; lệnh tự chạy seed.ts
npm run seed:email-templates
npm run dev                          # để terminal này chạy, backend ở :3001
```
> **Vì sao:** `migrate reset` = xoá database → chạy lại toàn bộ migration → seed. Nhờ đó **mỗi lần test đều bắt đầu từ cùng một trạng thái**, kết quả lặp lại được. Đây chính là *Test Environment Hygiene* (FST Ch2, Compass §6).

- [ ] **E6.** (Terminal) Mở terminal **thứ hai** để chạy frontend:
```bash
cd ~/src/linea-accessorize-jewelry/frontend
cp -n .env.example .env              # -n: không ghi đè nếu .env đã có
grep VITE_API_URL .env               # phải là http://localhost:3001/api
npm install
npm run dev                          # frontend ở :8080
```

- [ ] **E7.** (Web) **Smoke test**: kiểm tra nhanh xem môi trường đã "sống" chưa:
  - Mở `http://localhost:8080` → trang chủ hiện sản phẩm
  - Đăng nhập bằng tài khoản admin trong `backend/prisma/seed.ts` → vào được trang Admin
  - Thêm 1 sản phẩm vào giỏ hàng

> **Vì sao:** **Smoke test** là bài test sơ bộ, chạy trước mọi đợt test để xác nhận bản build đủ ổn định để test tiếp. App không qua được smoke test thì test sâu hơn cũng vô ích. Bạn vừa thực hiện test level đầu tiên của dự án.

- [ ] **E8.** Ghi nhớ cách đổi môi trường (dán vào learning log):
```bash
cp .env.test.local .env      # làm việc QA (mặc định từ nay)
cp .env.neon.local .env      # chỉ khi thật sự cần database Neon
```

---

## PHẦN F — Đóng ngày (15 phút)

- [ ] **F1.** Ghi `docs/learning-log.md` trong repo QA (3 dòng: học gì · áp vào Linea thế nào · khó ở đâu).
- [ ] **F2.** Commit learning log theo **đúng quy trình**, vì branch protection đã bật:
```bash
cd ~/src/linea-qa-portfolio
git switch -c docs/LQ-<số của task D0>-learning-log-d0
git add docs/learning-log.md
git commit -m "docs: add d0 learning log"
git push -u origin HEAD
gh pr create --fill
gh pr merge --squash --delete-branch
git switch main && git pull
```
> **Vì sao:** Đây là **PR đầu tiên** của bạn: một vòng GitHub Flow trọn vẹn gồm branch → commit → push → PR → merge → dọn dẹp (§13.3).

- [ ] **F3.** Gửi **Daily Report** cho Manager trong chat (mẫu ở Compass §12.1, thêm dòng Git).

---

## Kết quả cuối ngày (Definition of Done của D0)
| # | Kiểm tra | Bằng chứng |
|---|---|---|
| 1 | `ssh -T git@github.com` chào đúng tên | ảnh chụp terminal |
| 2 | Repo `linea-qa-portfolio` public, đủ khung thư mục, `main` được bảo vệ | link repo |
| 3 | Push thẳng vào `main` bị từ chối (C8) | ảnh chụp lỗi |
| 4 | 1 PR đã merge (F2) | link PR |
| 5 | Jira: Sprint 1 đã Start với 9 task | ảnh chụp board |
| 6 | Qase: project `LINEA` có 7 suite | ảnh chụp |
| 7 | App chạy trên `linea_test` (localhost), đăng nhập admin được | ảnh chụp trang Admin |

Lưu các ảnh chụp vào `evidence/d0/` (commit cùng PR ngày mai). Đó là **bằng chứng**, nguyên tắc số 3 của nghề.
