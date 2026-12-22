# Quiz: Ngày giờ và múi giờ

1. `date`, `datetime`, `timedelta` mỗi cái đại diện cho gì? Mốc trừ mốc cho ra
   loại nào?
2. Giờ naive khác giờ aware ở đâu? Vì sao Python không cho so chúng?
3. Điền mẫu để đọc `"08:05 ngày 01-12-2026"`:
   `datetime.strptime(text, "____")`.
4. **Đoán output.**
   ```python
   from datetime import date, timedelta

   day = date(2026, 12, 30) + timedelta(days=3)
   print(day)
   print(day > date(2026, 12, 31))
   ```
5. **Đoán output.** 15 giờ UTC là mấy giờ, ngày nào ở Việt Nam và ở Tokyo?
   ```python
   from datetime import UTC, datetime
   from zoneinfo import ZoneInfo

   moment = datetime(2026, 6, 1, 15, 0, tzinfo=UTC)
   for zone in ["Asia/Ho_Chi_Minh", "Asia/Tokyo"]:
       print(moment.astimezone(ZoneInfo(zone)).strftime("%d/%m %H:%M"))
   ```
6. `replace(tzinfo=...)` và `astimezone(...)` khác nhau thế nào?
7. **Tìm lỗi.** Một bạn in `now.strftime("%H:%m")` lúc 9 giờ 45 ngày 2 tháng 3 và
   thấy `09:03`. Sai ở đâu?
8. Vì sao nên lưu thời điểm theo UTC, dạng ISO?
9. `datetime.utcnow()` có vấn đề gì? Viết cách thay thế.
10. Viết hàm `is_expired(expires_at, now)` cho hai `datetime` có múi giờ. Vì sao
    nên nhận `now` làm tham số thay vì gọi `datetime.now()` bên trong?

<details>
<summary>Đáp án gợi ý</summary>

1. Một ngày; ngày kèm giờ; một khoảng thời gian. Mốc trừ mốc ra `timedelta`.
2. Aware có múi giờ nên chỉ đúng một thời điểm; naive thì không biết giờ ở đâu,
   nên không xác định được cái nào sớm hơn.
3. `"%H:%M ngày %d-%m-%Y"`.
4. `2027-01-02` rồi `True`.
5. `01/06 22:00` và `02/06 00:00`. Tokyo đã sang ngày mới.
6. `replace` đổi nhãn múi giờ, giữ con số nên thành thời điểm khác; `astimezone`
   giữ thời điểm, đổi con số.
7. `%m` là tháng (03). Phút là `%M`.
8. Mọi máy ở mọi múi giờ hiểu cùng một thời điểm, chuỗi không nhầm ngày với
   tháng, và cùng là UTC thì sắp xếp dễ.
9. Trả về giờ naive nên dễ bị hiểu là giờ địa phương; lỗi thời từ Python 3.12.
   Dùng `datetime.now(UTC)`.
10. ```python
    def is_expired(expires_at, now):
        return now >= expires_at
    ```
    Nhận `now` thì kiểm tra được với giờ cố định, kết quả không phụ thuộc lúc
    chạy.

</details>
