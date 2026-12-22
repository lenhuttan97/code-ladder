# Quiz: Back-pressure

Trả lời mà không mở lại bài.

1. `write()` trả `false`. Dữ liệu vừa ghi có bị mất không? Bạn nên làm gì?
2. `highWaterMark` là giới hạn cứng hay lời đề nghị? Hậu quả khi vượt?
3. Viết vòng lặp ghi 1000 khúc tôn trọng back-pressure, dùng `once(stream, 'drain')`.
4. `pipeline` làm được hai việc nào mà `.pipe()` không lo đủ?
5. Vì sao dòng cuối của mỗi khúc phải giữ lại, chưa được xử lý?
6. `chunk.toString()` trên từng khúc làm hỏng tiếng Việt khi nào?
7. `source.on('data', async (x) => await save(x))` có xử lý lần lượt không?
8. 5000 người cùng tải một file 1 GB từ server của bạn. Bộ nhớ cần khoảng bao nhiêu nếu dùng `pipeline`, và nếu đọc cả file cho mỗi người?

<details><summary>Đáp án gợi ý</summary>

1. Không mất, vẫn vào bộ đệm. Ngừng ghi tới khi có `drain`.
2. Lời đề nghị. Bộ đệm cứ lớn tới khi hết bộ nhớ.
3. `if (!stream.write(chunk)) await once(stream, 'drain');`
4. Đóng mọi stream khi một stream lỗi, và báo lỗi về một chỗ (Promise).
5. Khúc có thể cắt giữa dòng; phần còn lại nằm ở khúc sau.
6. Khi một chữ nhiều byte bị cắt giữa hai khúc.
7. Không. `on('data')` không chờ Promise.
8. Khoảng 5000 × vài chục tới hơn trăm KiB, tức vài trăm MB. Đọc cả file: 5000 GB.

</details>
