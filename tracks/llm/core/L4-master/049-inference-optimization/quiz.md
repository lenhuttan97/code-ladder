# Quiz: tối ưu suy luận

Trả lời mà không mở lại bài.

1. KV cache lưu cái gì, và vì sao lưu được?
2. Prefill và decode khác nhau thế nào?
3. Prompt 10 token, sinh 3 token. Có cache thì tổng cộng mấy token đi qua các khối?
4. 16 lớp, `d_model` 2048, số 2 byte. Cache của một token là bao nhiêu byte?
5. Thêm cache xong, chữ sinh ra khác bản cũ. Nêu hai chỗ bạn kiểm tra trước.
6. Vì sao `is_causal=True` sai ở bước decode?
7. Batch 4 chỗ, độ dài `[2, 2, 2, 50]`. Batching tĩnh lãng phí ở đâu?
8. Có cache rồi, sao context 100 nghìn token vẫn tốn kém?

<details><summary>Đáp án gợi ý</summary>

1. Key và value của token cũ ở mỗi lớp; chúng không đổi vì không nhìn token đến sau.
2. Prefill đọc cả prompt một lượt; decode sinh từng token.
3. `10 + 2 = 12` (token thứ ba được chọn từ lượt trước, chưa cần đưa vào). Sai thường gặp: 13.
4. `16 × 2 × 2048 × 2 = 131072` byte, tức 128 KiB.
5. Vị trí của token mới, và mask.
6. Nó coi query là các vị trí đầu của chuỗi, nên token mới chỉ thấy token đầu.
7. Ba yêu cầu xong sau 2 bước nhưng chỗ của chúng ngồi không 48 bước.
8. Mỗi token mới vẫn so với 100 nghìn key, và cache chiếm bộ nhớ lớn.

</details>
