# Template → tài liệu dự án Linea (living documents)

> **Nguồn:** 5 template trong Project "Software Testing" (`Template/` + `Test Plan Template.docx`).
> **File gốc không đưa lên repo public**, vì chứa dữ liệu mẫu có tên người thật và tên dự án của nhóm khác.
> **Rule của repo (`CLAUDE.md` → *File formats*):**
> - Dữ liệu dạng bảng chỉ lưu bằng **`.csv`**.
> - **Qase** là bản chính của test case và test run. **Jira** là bản chính của bug.
> - Repo chỉ lưu **file CSV export** từ 2 tool đó, không duy trì bản CSV viết tay song song.
> - Tài liệu văn bản (`.md`, `.docx`) không thuộc rule này.

## 1. Bản đồ: template → nơi làm việc → thứ lưu vào repo

| Template gốc | Làm việc ở đâu (bản chính) | Lưu vào repo | Khi nào |
|---|---|---|---|
| **Test Plan Template.docx** | `docs/01-test-plan.md` | `.md` + `.docx` | Mỗi Sprint Review |
| **Test Cases template-v1.1.xlsx** | **Qase**, suite theo module | `test-cases/<module>_qase-export.csv` + `test-cases/<module>_traceability.csv` (sinh từ export) | Xong mỗi module |
| **Test Report template-v1.1.xlsx** (Bug report) | **Jira**, issue type Bug | `bug-reports/jira-export_S<n>.csv` + `bug-reports/BUG-xxx.md` (bug nổi bật) | Sprint Review |
| *(kết quả chạy test)* | **Qase**, Test Run | `evidence/S<n>/qase-run-<n>.csv` | Sprint Review |
| **Test Summary Report template.xlsx** | Điền trực tiếp từ số liệu Qase + Jira | `docs/reports/S<n>_test-summary.csv` + `S<n>_defect-severity.csv` | Sprint Review |
| **Web GUI Checklist template.xlsx** | Điền trực tiếp (không có tool) | `test-cases/gui-checklist.csv` | D9 |

> 💡 **Vì sao không giữ thêm bản CSV viết tay?** Hai nơi cùng chứa một dữ liệu thì chắc chắn sẽ lệch nhau. Đây cũng là lý do PROJECT-PLAN §1 chọn Jira làm Kanban thay vì vẽ thêm Mermaid. **Một nguồn sự thật, nhiều bản export.**

## 2. Mang các cột của template vào Qase và Jira

### 2.1 Test case trên Qase (thay cho Test Cases template)

| Cột trong template (đã mở rộng) | Field trên Qase | Ghi chú |
|---|---|---|
| Feature ID | **Suite** `M1 Auth` → sub-suite theo story (`US-M1-01 Register`…) | |
| Test case ID | ID tự sinh của Qase (`LINEA-12`) | Không tự đặt ID `TC-M1-xxx` nữa |
| Test Description | **Title** | `<action> <condition>`, tiếng Anh |
| Pre-condition | **Pre-conditions** | |
| Test Steps / Test Data / Expected Result | **Steps**: Action · Input data · Expected result | Mỗi bước 1 dòng |
| Priority (P1–P4) | **Priority**: High = P1 · Medium = P2 · Low = P3/P4 | Qase chỉ có 3 mức. "Case P1" = case có Priority **High**: chạy trước |
| *(mức ảnh hưởng nếu case fail)* | **Severity**: critical · major · minor · trivial | Cùng nghĩa với thang S1–S4 của bug (Compass §5.3) |
| *(loại test)* | **Type**: functional · regression · … ; **Layer**: e2e · api · unit | Linea dùng `functional` + `e2e` cho case chạy trên UI |
| *(case âm / dương)* | **Behavior**: Positive · Negative · Destructive | Giúp đếm tỉ lệ case âm |
| Technique | **Tag** `tech-ep`, `tech-bva`, `tech-dt`, `tech-st`, `tech-uc`, `tech-pairwise`, `tech-error-guessing` | Gói Free của Qase không có custom field |
| AC Ref | **Tag** `US-M1-02-AC2` (M1) · từ M5: `LQ-<story>-AC<n>`, ví dụ `LQ-54-AC1` | Dùng để sinh file traceability |
| Edge case | **Tag** `edge-input`, `edge-stale`, `edge-time`, `edge-consistency`, … | Case sinh ra từ bước edge-case sweep của skill (playbook §2.3) |
| Actual Result · Status · Tester · Tested Date | Nằm trong **Test Run**, không nằm trong case | Một case chạy nhiều lần qua nhiều run |
| Remark | **Description** | |

**Xuất CSV:** Repository → chọn suite → **Export** → CSV → lưu thành `test-cases/<module>_qase-export.csv`. Mỗi lần xuất lại thì **ghi đè** file cũ; Git tự giữ lịch sử thay đổi. Ngay sau khi xuất, chạy `python3 tools/normalize-qase-csv.py test-cases/<module>_qase-export.csv`: Qase ghi các dòng suite thiếu 2 cột cuối (`parameters,is_muted`), khiến GitHub không hiển thị được bảng. Script chỉ thêm `,,` vào cuối các dòng đó (bước cố định của quy trình export, không tính là sửa tay). File run export không cần chạy.

### 2.2 Bug trên Jira (thay cho sheet Bug report)

Template gốc chỉ có Title, Description và Severity High/Low. Một bug trên Jira của dự án phải có đủ các mục sau:

| Mục | Field trên Jira |
|---|---|
| Title `[Module][FE/BE] <hành vi sai>` (tiếng Anh) | **Summary** |
| Phân loại | **Label** module chứa lỗi (`M8-voucher`) + 1 label `sev-*`. **Không đặt Parent** (D14) |
| Environment + Build (app commit hash) | **Environment**, hoặc dòng đầu của Description |
| Pre-condition · Steps to Reproduce · Expected · Actual | **Description**, dùng 4 tiêu đề cố định |
| Severity S1–S4 | **Label** `sev-critical` (S1) · `sev-major` (S2) · `sev-minor` (S3) · `sev-cosmetic` (S4) |
| Priority P1–P4 | Space Linea QA **không có field Priority** (team-managed) → dòng đầu Description: `Found in: <phiên test> · Priority: P1` |
| Evidence | **Attachment** (ảnh/video). Không đưa ảnh có secret |
| Linked TC | Link Qase case ID trong Description |

**Xuất CSV:** Filters → `project = LQ AND type = Bug` → **Export** → CSV (current fields) → `bug-reports/jira-export_S<n>.csv`.

### 2.3 Traceability (sinh ra, không viết tay)
Từ `<module>_qase-export.csv`, đếm số case theo từng tag AC → `test-cases/<module>_traceability.csv` với cột `AC Ref, Acceptance criterion, Test case IDs, Covered (Yes/No)`. Bạn có thể nhờ Claude Code sinh file này. **AC coverage = số AC có Yes / tổng số AC**.

### 2.4 Test summary — `S<n>_test-summary.csv` + `S<n>_defect-severity.csv`
Số liệu lấy từ Qase run và Jira, tính theo quy tắc:
- **Tested = Passed + Failed.** Template gốc cộng cả Blocked; Test Manager quyết định Blocked là *chưa thực thi được*.
- **Total = Tested + Blocked + Skipped + Not yet tested** · **Test Coverage = Tested / Total** · **Successful Coverage = Passed / Total**.
- **Sửa lỗi template:** sheet Defect gốc có cột *Fatal* = `SUM(Serious:Cosmetic)` nên Total bị đếm đôi. Ở đây Fatal là số nhập tay và **Total = Fatal + Serious + Medium + Cosmetic** (Fatal = S1 · Serious = S2 · Medium = S3 · Cosmetic = S4).
- 💡 **Bài học:** template cũng là một *work product*, nên phải review (static testing) trước khi dùng.

### 2.5 GUI checklist — `gui-checklist.csv`
Một dòng = 1 checkpoint (tiếng Anh), 4 cột: **01 Home · 02 Category · 03 Product detail · 04 Sign-in + Register forms (M1)** (cột 04 chỉ điền dòng form, còn lại N/A; theo Test Plan §5.2.4). Câu hỏi dạng "… allowed?" thì `No` là mô tả sự thật, ghi "Observed fact" ở Remarks. Điền `Yes`, `No` hoặc `N/A`. Mỗi `No` phải có bug trên Jira hoặc lý do ở Remarks. Checkpoint lỗi thời ghi `N/A` kèm lý do, **không xoá**.

## 3. Lịch cập nhật

| Khi nào | Việc | Ai |
|---|---|---|
| Bắt đầu module | Story v1.0 → v1.1 sau khi trả lời câu hỏi làm rõ | PO |
| Trong module | Viết case trên **Qase**, gắn tag kỹ thuật + AC | Tester |
| Xong module | Export Qase → `<module>_qase-export.csv` → sinh `<module>_traceability.csv` → commit trong PR của module | Tester |
| Khi có bug | Tạo bug trên **Jira** theo §2.2 | Tester |
| Sprint Review (10/12 · 17/12 · 25/12) | Export Qase run + Jira bug · điền `S<n>_*.csv` · cập nhật Test Plan | Tester điền, Test Manager duyệt và cập nhật Test Plan |

## 4. Sửa CSV trong VS Code
Chỉ cần dùng cho các file **không có tool phía sau** (GUI checklist, summary). File export từ Qase/Jira thì chỉ xem, không sửa.
- **Edit CSV** (`janisdd.vscode-edit-csv`): mở `.csv` → **Edit as csv** → sửa dạng bảng → **Apply and save**.
- **Rainbow CSV** (`mechatroner.rainbow-csv`): tô màu cột, **Align**, **CSVLint**, truy vấn **RBQL**.
