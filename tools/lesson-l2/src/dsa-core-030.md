title: Hai con trỏ nâng cao: mỗi bước bỏ được cả một loạt cặp

# Mục tiêu

Sau bài này, người học làm được:

1. Đưa bài "bộ ba" về bài "bộ đôi" bằng cách cố định một phần tử.
2. Bỏ trùng lặp bằng cách bỏ qua giá trị giống nhau, không cần `set`.
3. Lập luận vì sao dời một con trỏ không làm mất đáp án.
4. Giải 3Sum và Container With Most Water, nêu độ phức tạp.

# Giải thích

Bài 019 đặt hai con trỏ ở hai đầu mảng đã sắp xếp: tổng nhỏ quá thì dời trái, lớn quá thì dời phải. Bài
này mở rộng theo hai hướng.

## Cố định một, tìm hai

Cần ba số có tổng bằng 0? Chọn số thứ nhất, và phần còn lại là tìm **hai** số có tổng bằng số đối của nó.
Mỗi lần chọn tốn O(n) cho hai con trỏ, nên tổng là O(n²) thay vì O(n³). Chi phí sắp xếp O(n log n) nhỏ
hơn nên không đáng kể.

## Lập luận loại trừ

Hai con trỏ chỉ đúng khi mỗi lần dời, ta **chứng minh được** mọi cặp bị bỏ đi không thể là đáp án. Câu hỏi
cần tự trả lời trước khi viết code: "nếu giữ con trỏ này lại và ghép với mọi vị trí còn lại, có thể tốt
hơn không?". Nếu không, bỏ nó đi.

## Bỏ trùng nhờ đã sắp xếp

Sau khi sắp xếp, các giá trị bằng nhau đứng cạnh nhau. So với phần tử liền trước là biết đã xét giá trị
này chưa, không cần lưu các bộ đã gặp.

# Ví dụ

## Ví dụ mẫu (I Do)

### 15. 3Sum

Đề (tóm tắt): tìm mọi bộ ba **khác nhau** có tổng bằng 0. Đề gốc: @@lc 15

@@func solutions.py three_sum

Lý do từng quyết định:

- `first > 0` thì dừng: mảng tăng dần, ba số dương không thể có tổng 0.
- `first == nums[i - 1]` thì bỏ qua: mọi bộ ba bắt đầu bằng giá trị này đã được tìm ở lượt trước.
- Sau khi tìm thấy, `left` nhảy qua các giá trị giống nhau. Không cần làm vậy với `right`: khi `left` đổi
  giá trị thì `right` cũ không còn cho tổng 0, nên nó tự lùi.

Theo dõi với `[-2, 0, 0, 2, 2]`, `first = -2`: cặp `(0, 2)` cho tổng 0, ghi lại. `left` nhảy qua số 0 thứ
hai, tới số 2; tổng thành 2 nên `right` lùi và vòng lặp kết thúc. Chỉ có một bộ ba.

Thời gian O(n²), bộ nhớ O(n) cho bản sao đã sắp xếp.

### 11. Container With Most Water

Đề (tóm tắt): cho độ cao các vách, chọn hai vách để chứa nhiều nước nhất. Lượng nước là khoảng cách nhân
độ cao vách **thấp hơn**. Đề gốc: @@lc 11

@@func solutions.py max_area

Mảng này không được sắp xếp, vậy vì sao hai con trỏ vẫn đúng? Giả sử vách trái thấp hơn. Ghép vách trái với
bất kỳ vách nào ở **giữa** thì khoảng cách ngắn lại, còn độ cao vẫn không vượt quá vách trái. Mọi cặp đó
đều không hơn cặp vừa tính, nên bỏ vách trái là an toàn. Thời gian O(n), bộ nhớ O(1).

## Cùng làm (We Do): tổng ba số gần `target` nhất

Tìm tổng ba số gần `target` nhất. Điền chỗ trống:

```python
def three_sum_closest(nums, target):
    nums = sorted(nums)
    best = sum(nums[:3])
    for i in range(len(nums) - 2):
        left, right = ____, ____
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if ____:
                best = total
            if total < target:
                ____
            else:
                ____
    return best
```

Gợi ý: "gần" đo bằng trị tuyệt đối của hiệu. Hướng dời con trỏ thì giống hệt 3Sum.

Đáp án:

@@func solutions.py three_sum_closest

## Tự làm (You Do)

1. `count_pairs_below(nums, target)`: đếm số cặp có tổng nhỏ hơn `target`, trong O(n log n). Gợi ý: khi
   `nums[left] + nums[right] < target` thì ghép `left` với **những ai** cũng thỏa?
2. Chạy tay `three_sum([0, 0, 0, 0])`. Kết quả có mấy bộ? Dòng nào ngăn bộ thứ hai?
3. Mở rộng 3Sum thành 4Sum. Độ phức tạp là bao nhiêu?

Lời giải bài 1:

@@func solutions.py count_pairs_below

Bài 2: đúng một bộ. Vòng `while` nhảy qua số 0 trùng chặn bộ thứ hai trong lượt `i = 0`, và điều kiện
`first == nums[i - 1]` chặn các lượt sau. Bài 3: cố định hai số rồi dùng hai con trỏ, O(n³).

# Khác ở Java và Node.js

**Java**: `Arrays.sort(nums)` sắp tại chỗ, làm đổi mảng của nơi gọi; cần giữ nguyên thì `clone()` trước.
Tổng ba số `int` có thể tràn khi giá trị lớn, nên dùng `long total = (long) a + b + c`.

**Node.js**: phải viết `nums.sort((a, b) => a - b)`. Không có hàm so sánh thì `[-1, -2, 10]` được sắp theo
chuỗi, và hai con trỏ cho kết quả sai mà không báo lỗi. `toSorted` trả về bản sao.

# Lỗi hay gặp

@@out misconceptions.py

1. **Không bỏ qua giá trị trùng** (`three_sum_without_skip` trong `misconceptions.py`): bộ `[-1, 0, 1]`
   xuất hiện nhiều lần. Bỏ vào `set` cũng ra kết quả đúng, nhưng tốn thêm bộ nhớ và che mất ý chính.
2. **Dời vách cao hơn** (`max_area_moves_taller`): bỏ mất đáp án 12. Lượng nước bị giới hạn bởi vách thấp,
   nên giữ vách thấp lại thì không có cách nào tốt lên.
3. **Bỏ trùng bằng `nums[i] == nums[i + 1]`**: so với phần tử **sau** sẽ bỏ luôn bộ `[-1, -1, 2]`, vì số
   `-1` đầu tiên bị bỏ trước khi được dùng. Phải so với phần tử **trước**.

# Tóm tắt

- Bộ ba: cố định một, dùng hai con trỏ cho hai số còn lại, O(n²).
- Trước khi dời con trỏ, phải nói được vì sao các cặp bị bỏ không thể tốt hơn.
- Mảng đã sắp thì bỏ trùng bằng cách so với phần tử liền trước.
- Hai con trỏ không bắt buộc mảng phải được sắp, miễn là lập luận loại trừ còn đúng.

Bài tiếp theo: `031-sliding-window-ii`, hai con trỏ đi cùng chiều và mang theo một bộ đếm.
=====QUIZ
# Quiz: Hai con trỏ nâng cao

Trả lời mà không mở lại bài.

1. Vì sao 3Sum giảm được từ O(n³) xuống O(n²)?
2. Trong bài Container, vách trái cao 3, vách phải cao 8. Dời bên nào? Chứng minh bằng một hai câu.
3. Trong 3Sum, thay `nums[i] == nums[i - 1]` bằng `nums[i] == nums[i + 1]` thì mất bộ nào với
   `[-1, -1, 2]`?
4. Khi đếm cặp có tổng nhỏ hơn `target`, vì sao cộng `right - left` chứ không phải 1?
5. Hai con trỏ đối đầu có dùng được cho "tìm hai số có tổng bằng target" trên mảng **chưa** sắp không? Vì
   sao bài Container thì được?
6. Đoán kết quả của `three_sum([-1, 0, 1, 2, -1, -4])`.
7. Bạn cần trả về **chỉ số** ban đầu của ba số. Sắp xếp gây ra vấn đề gì? Nêu một cách xử lý.
8. Vì sao có thể dừng ngay khi `first > 0`?

<details><summary>Đáp án gợi ý</summary>

1. Cố định một số (n cách), tìm hai số còn lại bằng hai con trỏ trong O(n).
2. Dời trái. Giữ vách 3 thì mọi cặp còn lại đều hẹp hơn và cao tối đa 3, nên không thể hơn.
3. Mất `[-1, -1, 2]`: số -1 đầu tiên bị bỏ qua trước khi ghép.
4. `left` ghép với mọi vị trí từ `left + 1` tới `right` đều có tổng nhỏ hơn hoặc bằng tổng đang xét.
5. Không: tổng nhỏ quá thì không biết dời bên nào. Bài Container có lập luận riêng dựa trên khoảng cách.
6. `[[-1, -1, 2], [-1, 0, 1]]`.
7. Mất vị trí gốc. Sắp danh sách các cặp `(giá trị, chỉ số)`.
8. Các số sau đều lớn hơn hoặc bằng `first`, nên tổng chắc chắn dương.

</details>
