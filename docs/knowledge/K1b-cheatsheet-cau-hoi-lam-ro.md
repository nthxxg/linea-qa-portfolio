# K1b · Cheat sheet: đặt câu hỏi làm rõ (dán cạnh màn hình)

## Bối cảnh (hình dung trước khi làm)
Bạn đang ngồi trong buổi **Backlog Refinement**. PO vừa đưa story M1. Ngày mai Dev sẽ code **đúng từng chữ** trong story.
👉 Chỗ nào **Dev phải tự đoán** thì Dev sẽ đoán, và đoán sai sẽ thành bug.
👉 Việc của bạn: tìm những chỗ phải đoán đó **trước khi** Dev code.

## 🔑 Phép thử duy nhất cần nhớ
> Đọc một dòng AC/BR rồi tự hỏi: **"Tôi có viết được Expected Result chính xác cho dòng này không?"**
> - Viết được → bỏ qua.
> - Phải đoán → **đó là một câu hỏi.**

## ✋ 6 câu thần chú (mỗi dòng AC/BR hỏi lần lượt)
| # | Hỏi | Tìm gì | Loại |
|---|---|---|---|
| 1 | **Bao nhiêu?** | Có min mà không có max? Đúng bằng con số thì đạt hay không? | Boundary |
| 2 | **Sai thì sao?** | Để trống, nhập sai, sai định dạng: báo lỗi **gì**, ở **đâu**? | Omission |
| 3 | **Ai nói khác?** | Tài liệu khác ghi **con số / mã lỗi khác** không? | Contradiction |
| 4 | **Nghĩa là gì?** | Từ mơ hồ: "hợp lệ", "có thời hạn", "trang trước đó", "một số"… | Ambiguity |
| 5 | **Lần 2 thì sao?** | Làm lại lần 2? Hết hạn? Đang ở trạng thái khác (chưa xác thực, bị khoá)? | State/Flow |
| 6 | **Lộ gì không?** | Thông báo lỗi có làm lộ "email/username này đã tồn tại" không? | Security |

## 🧭 Quy trình 5 bước cho MỖI câu hỏi
1. **Chọn 1 dòng** AC hoặc BR. Không đọc cả file.
2. **Gạch chân** con số · tính từ · chữ "hoặc" · tên field.
3. **Hỏi 6 câu thần chú**, ghi nháp thô (không cần câu đẹp).
4. **Tra đúng chỗ** trong tài liệu gốc bằng **từ khoá**, không đọc từ đầu:
   ```bash
   cd ~/src/linea-accessorize-jewelry/docs
   grep -n -i "TỪ_KHOÁ" api-specification/02-auth.md api-specification/ERROR-CODES.md auth-system.md
   ```
   - Tài liệu trả lời rõ → **bỏ**.
   - Không có / nói khác nhau → **giữ, thành câu hỏi**.
5. **Viết thẻ câu hỏi** theo khuôn ở dưới.

## 📝 Khuôn câu hỏi (điền vào chỗ trống)
```
Q_ · <US-M1-0x BR-xx / ACx> · Loại: <1 trong 6 loại>
Ngữ cảnh: <Story> ghi "<trích>". <Tài liệu gốc §mục> ghi "<trích>" / không nói gì về <điều X>.
Câu hỏi: <câu hỏi đóng, trả lời được bằng 1 dòng>?
Đề xuất: (A) … · (B) …
Ảnh hưởng: <test case nào phụ thuộc vào câu trả lời>
```

## ⚠️ Lỗi hay gặp
- Hỏi chung chung ("Đăng ký cần gì?") → luôn **trỏ vào 1 dòng cụ thể**.
- Gộp 2 vấn đề vào 1 câu → **tách ra**.
- Hỏi điều tài liệu đã ghi rõ → bước 4 (grep) để tránh.
- Không có phương án A/B → PO phải tự nghĩ, chậm.
