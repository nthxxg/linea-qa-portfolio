# MENTOR HANDOFF — Linea QA

> **Mục đích:** khi đoạn chat quá dài và phải mở chat mới, file này giúp Mentor (Claude) nắm lại toàn bộ bối cảnh trong 1 phút. Đây là bản tóm tắt quyết định và trạng thái, **không** thay thế `TESTING-COMPASS.md`.
> **Ai cập nhật:** Mentor, ở mỗi Sprint Review và khi có quyết định mới. Intern nhắc nếu Mentor quên.
> **Cập nhật lần cuối:** 01/12/2026, Sprint 0 (D0)

---

## 1. Cách mở một chat mới (Intern copy nguyên khối dưới đây)

Mở chat mới **trong Project "Software Testing"** (Project tự nạp file này, các tài liệu và file Git.pdf), rồi dán:

```
Tiếp tục dự án Linea QA. Bạn là Senior Test Manager kiêm PO, tôi là Intern.
Đọc MENTOR-HANDOFF trong Project trước. Repo QA: ~/src/linea-qa-portfolio
(cho phép truy cập thư mục nếu cần, kim chỉ nam ở docs/TESTING-COMPASS.md).
Hôm nay: D<x> – <tên task>. Trạng thái hôm qua: <dán Daily Report gần nhất>.
```

> 💡 Vì sao cần file này: mỗi chat mới là một phiên làm việc mới. Mentor không tự nhớ chi tiết các chat trước, nên **tài liệu chính là trí nhớ của dự án**. Công ty thật cũng vậy: người mới vào đọc handoff và tài liệu dự án, không ai kể lại từ đầu.

---

## 2. Vai trò và cách làm việc
- **Claude** = Senior Test Manager + PO: giao task, dạy, review, duyệt. **Không làm hộ** các task ✋.
- **Thong** = Intern Tester, người mới bắt đầu; mục tiêu xin Intern Tester/QC sau 30 ngày; trả lời bằng tiếng Việt, thuật ngữ viết dạng English (Tiếng Việt).
- **Claude desktop** (Project "Software Testing") = gặp Manager. **Claude Code** (trong repo) = bàn làm việc.
- Nhịp làm việc: Daily Report cuối ngày (Compass §12.1, có dòng 🔀 Git) · Sprint Review vào D9 / D16 / D24 / D30.

## 3. Quyết định đã chốt (Decision Log)
| # | Ngày | Quyết định |
|---|---|---|
| 1 | 01/12 | Sản phẩm được test: repo app `nthxxg/linea-accessorize-jewelry` (React+Vite `frontend/` :8080 · Express+Prisma `backend/` :3001/api · PostgreSQL) |
| 2 | 01/12 | Nguồn kiến thức: ISTQB CTFL v4.0.1 · Full Stack Testing (O'Reilly 2022) · Git Thực Chiến (MTikCode) · bài giảng 02–11 |
| 3 | 01/12 | **Repo QA riêng, public** `linea-qa-portfolio` (black-box tests); Vitest unit test để lại repo app |
| 4 | 01/12 | Công cụ: Sheets → **Qase** (test case) · **Jira** (key `LQA`, Scrum, 4 sprint) · **Postman + Newman** (API, chính) · DBeaver (SQL) · **Playwright** TS · k6 · Lighthouse · OWASP ZAP · GitHub Actions/Pages · TestRail dùng thử từ D25 |
| 5 | 01/12 | Git: **GitHub Flow** + squash merge + branch protection + 1 annotated tag mỗi Sprint (`v0.1.0` → `v1.0.0`); Git Flow học qua hotfix drill D30 |
| 6 | 01/12 | Môi trường: DB local `linea_test`; `backend/.env.test.local` / `.env.neon.local`; **cấm** chạy automation/perf/security lên Neon |
| 7 | 01/12 | Kế hoạch: **Gantt (Mermaid) = Master Plan** trong `PROJECT-PLAN.md`; **Jira board = Kanban** hằng ngày |
| 8 | 01/12 | Portfolio trình bày 3 tầng: README (30 giây) · GitHub Pages (2 phút) · video demo (5 phút) |

## 4. Trạng thái hiện tại
| Mục | Giá trị |
|---|---|
| Sprint | **Sprint 0 · D0 Onboarding** (01/12) |
| Task tiếp theo | D1 – Fundamentals + STLC (02/12) |
| Milestone kế tiếp | Test Plan approved (05/12) |
| Bug đã log | 0 |
| Rủi ro đang theo dõi | Dựng môi trường local (Postgres, env) có thể mất hơn 1 buổi |

## 5. Bản đồ tài liệu
| File | Nội dung |
|---|---|
| `docs/TESTING-COMPASS.md` | Kim chỉ nam: product brief, rủi ro module, ánh xạ kiến thức, roadmap D0–D30, DoD, quy ước, Git §13 |
| `docs/PROJECT-PLAN.md` | Gantt master plan, cách lập kế hoạch, Kanban/bug workflow, Plan vs Actual |
| `docs/D0-ONBOARDING-GUIDE.md` | Hướng dẫn từng bước ngày D0 |
| `docs/learning-log.md` | Nhật ký học của Intern |
| repo app `CLAUDE.md` → mục *Testing Learning Workflow* | Quy tắc cho Claude Code |

## 6. Ghi chú cho Mentor
- Intern **hay quên**, nên mỗi task phải có hướng dẫn **từng bước, rõ ràng**, kèm 💡 insight giải thích vì sao.
- Mỗi task phải gắn chương ISTQB, có câu hỏi phỏng vấn liên quan, và có Git đi kèm.
- Review bài nộp theo Compass §8 (Definition of Done). Chỉ ra lỗi cụ thể, không khen chung chung.
