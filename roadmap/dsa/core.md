# Roadmap: DSA (cấu trúc dữ liệu và giải thuật)

- Track: `dsa/core`
- Học trước: biết viết vòng lặp, list, hàm trong Python (`python/core#009`, `#010`, `#012`)
- Nguồn chính:
  - https://neetcode.io/roadmap (thứ tự dạng bài NeetCode 150)
  - https://github.com/dipjul/NeetCode-150 (bản sao danh sách NeetCode 150; dùng vì neetcode.io không đọc được khi không có JavaScript)
  - https://leetcode.com/problemset/
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/
  - https://cp-algorithms.com/

Track có 60 bài, lý thuyết đi trước LeetCode:

- **Phần A — lý thuyết, không code (000–007, L0):** cấu trúc dữ liệu và thuật toán cơ bản bằng ví dụ đời thường.
- **Phần B — lý thuyết có code (008–017, đầu L1):** tự cài từng cấu trúc và thuật toán bằng Python, rồi so với thư viện chuẩn.
- **Phần C — LeetCode (018–058, cuối L1 tới L4):** mỗi bài học là một **dạng bài (pattern)**, giải qua vài bài LeetCode từ dễ tới khó; cột "Học trước" chỉ tới bài lý thuyết tương ứng.
- **059 — tổng hợp toàn khóa.**

Lý thuyết và lời giải (Phần B và C) dùng Python làm chính, có test. Chỗ Java hoặc
Node.js làm khác (thư viện, hành vi API, bẫy hay gặp) có mục "Khác ở Java và
Node.js" trong bài, kèm đoạn code ngắn. Không chép nguyên văn đề LeetCode:
chỉ đặt link và tóm tắt bằng tiếng Việt.

Ghi chú:
- Cột "Nguồn" là số bài LeetCode, link tới đề.
- "(Premium)" là bài cần LeetCode Premium; NeetCode có bản miễn phí cùng nội dung.
- Sách tham khảo có bản quyền không nêu tên ở đây. Chương sách ứng với từng bài: `docs/specs/2026-12-14-dsa-book-notes.md`.
- Slug LeetCode được viết tay theo danh sách trên, chưa đối chiếu từng link với leetcode.com (trang trả về 403 cho công cụ tự động). Kiểm tra lại link khi viết từng bài.

## L0 — Beginner (Phần A: lý thuyết, không code)
Mục tiêu bậc: hiểu cấu trúc dữ liệu và thuật toán cơ bản.

Bậc này không có code (video `beginner`).

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 000 | `what-is-dsa-and-big-o` — DSA là gì, Big-O | Biết vì sao cần cấu trúc dữ liệu và thuật toán; ước lượng tốc độ bằng Big-O | — | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 001 | `array-vs-linked-list` — Mảng và danh sách liên kết | Hiểu bộ nhớ liền kề và bộ nhớ nối bằng con trỏ; đọc nhanh vs chèn nhanh | 000 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 002 | `stack-and-queue` — Stack và queue | Phân biệt vào sau ra trước (LIFO) và vào trước ra trước (FIFO); call stack | 001 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 003 | `hash-table` — Bảng băm | Hiểu hàm băm, va chạm, load factor, vì sao tra cứu trung bình O(1) | 001 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 004 | `recursion` — Đệ quy | Hiểu trường hợp cơ sở, trường hợp đệ quy và call stack | 002 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 005 | `trees` — Cây | Hiểu cây, cây nhị phân, cây nhị phân tìm kiếm (BST) | 004 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 006 | `graphs` — Đồ thị | Hiểu đỉnh, cạnh, đồ thị có hướng; BFS tìm đường ngắn nhất | 002, 005 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 007 | `searching-and-sorting-ideas` — Ý tưởng tìm kiếm và sắp xếp | Hiểu binary search, selection sort, quicksort và vì sao chúng nhanh/chậm | 000, 004 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |

## L1 — Junior
Mục tiêu bậc: tự cài các cấu trúc cơ bản, rồi giải được bài Easy theo từng dạng bài, có hướng dẫn.

### Phần B: lý thuyết có code

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 008 | `dynamic-array` — Mảng động | Tự cài mảng động; phân tích khấu hao khi tăng gấp đôi; so với ArrayList/list | 001 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 009 | `linked-list-impl` — Cài danh sách liên kết | Tự cài list đơn và list đôi: thêm, xóa, duyệt | 001 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 010 | `stack-queue-deque-impl` — Cài stack, queue, deque | Cài bằng mảng và bằng list; so với ArrayDeque/collections.deque | 002, 009 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 011 | `hash-map-impl` — Cài bảng băm | Tự cài hash map dùng chaining, load factor, resize; so với HashMap/dict | 003, 009 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 012 | `binary-search-impl` — Cài binary search | Viết binary search đúng biên, bản lặp và bản đệ quy | 007 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 013 | `basic-sorts` — Các thuật toán sắp xếp cơ bản | Cài selection, insertion, merge, quick sort; so sánh độ phức tạp và tính ổn định | 007, 008 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 014 | `recursion-and-divide-conquer` — Đệ quy và chia để trị | Viết đệ quy, nhận ra chia để trị, đọc cây đệ quy | 004, 013 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 015 | `binary-tree-and-bst-impl` — Cài cây nhị phân và BST | Duyệt preorder/inorder/postorder; tìm, thêm, xóa trong BST | 005, 014 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 016 | `heap-impl` — Cài heap | Cài binary heap, heapify, priority queue; so với PriorityQueue/heapq | 015 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 017 | `graph-representation-bfs-dfs` — Biểu diễn đồ thị, BFS và DFS | Danh sách kề vs ma trận kề; cài BFS và DFS | 006, 010 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |

### Phần C: LeetCode Easy

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 018 | `arrays-and-hashing` — Mảng và băm | Dùng set/map để đổi O(n²) thành O(n) | 011 | [217](https://leetcode.com/problems/contains-duplicate/), [242](https://leetcode.com/problems/valid-anagram/), [1](https://leetcode.com/problems/two-sum/) |
| 019 | `two-pointers` — Hai con trỏ | Duyệt từ hai đầu trên mảng/chuỗi đã sắp hoặc đối xứng | 008, 018 | [125](https://leetcode.com/problems/valid-palindrome/), [167](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) |
| 020 | `stack` — Ngăn xếp | Dùng stack cho cặp mở/đóng và biểu thức | 010, 018 | [20](https://leetcode.com/problems/valid-parentheses/), [155](https://leetcode.com/problems/min-stack/), [150](https://leetcode.com/problems/evaluate-reverse-polish-notation/) |
| 021 | `binary-search` — Tìm kiếm nhị phân | Chia đôi không gian tìm kiếm, viết đúng điều kiện dừng | 012, 019 | [704](https://leetcode.com/problems/binary-search/), [74](https://leetcode.com/problems/search-a-2d-matrix/) |
| 022 | `sliding-window` — Cửa sổ trượt | Giữ một cửa sổ hợp lệ thay vì xét mọi đoạn con | 019 | [121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/), [3](https://leetcode.com/problems/longest-substring-without-repeating-characters/) |
| 023 | `linked-list` — Danh sách liên kết | Đảo, nối và phát hiện vòng bằng con trỏ nhanh/chậm | 009 | [206](https://leetcode.com/problems/reverse-linked-list/), [21](https://leetcode.com/problems/merge-two-sorted-lists/), [141](https://leetcode.com/problems/linked-list-cycle/) |
| 024 | `trees-dfs` — Cây nhị phân và DFS | Viết đệ quy trên cây: chiều sâu, đối xứng, cân bằng | 015 | [226](https://leetcode.com/problems/invert-binary-tree/), [104](https://leetcode.com/problems/maximum-depth-of-binary-tree/), [543](https://leetcode.com/problems/diameter-of-binary-tree/), [110](https://leetcode.com/problems/balanced-binary-tree/), [100](https://leetcode.com/problems/same-tree/), [572](https://leetcode.com/problems/subtree-of-another-tree/) |
| 025 | `heap` — Heap / hàng đợi ưu tiên | Dùng heap để lấy phần tử lớn/nhỏ nhất liên tục | 016, 024 | [703](https://leetcode.com/problems/kth-largest-element-in-a-stream/), [1046](https://leetcode.com/problems/last-stone-weight/) |
| 026 | `dp-intro` — Nhập môn quy hoạch động | Nhận ra bài con lặp lại, từ đệ quy sang bảng | 014 | [70](https://leetcode.com/problems/climbing-stairs/), [746](https://leetcode.com/problems/min-cost-climbing-stairs/) |
| 027 | `bit-manipulation` — Thao tác bit | Dùng XOR, AND, dịch bit để giải bài số học | 018 | [136](https://leetcode.com/problems/single-number/), [191](https://leetcode.com/problems/number-of-1-bits/), [338](https://leetcode.com/problems/counting-bits/), [190](https://leetcode.com/problems/reverse-bits/), [268](https://leetcode.com/problems/missing-number/) |
| 028 | `math-basics` — Toán cơ bản | Mô phỏng phép tính và phát hiện chu trình | 018 | [202](https://leetcode.com/problems/happy-number/), [66](https://leetcode.com/problems/plus-one/) |

## L2 — Mid
Mục tiêu bậc: tự giải bài Medium và viết test cho lời giải.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 029 | `arrays-and-hashing-ii` — Mảng và băm nâng cao | Nhóm, đếm tần suất, prefix/suffix, mã hóa chuỗi | 018 | [49](https://leetcode.com/problems/group-anagrams/), [347](https://leetcode.com/problems/top-k-frequent-elements/), [238](https://leetcode.com/problems/product-of-array-except-self/), [36](https://leetcode.com/problems/valid-sudoku/), [271](https://leetcode.com/problems/encode-and-decode-strings/) (Premium), [128](https://leetcode.com/problems/longest-consecutive-sequence/) |
| 030 | `two-pointers-ii` — Hai con trỏ nâng cao | Sắp xếp rồi thu hẹp, bỏ trùng, tối ưu diện tích | 019 | [15](https://leetcode.com/problems/3sum/), [11](https://leetcode.com/problems/container-with-most-water/) |
| 031 | `sliding-window-ii` — Cửa sổ trượt nâng cao | Cửa sổ có bộ đếm tần suất | 022 | [424](https://leetcode.com/problems/longest-repeating-character-replacement/), [567](https://leetcode.com/problems/permutation-in-string/) |
| 032 | `monotonic-stack` — Stack đơn điệu | Tìm phần tử lớn hơn kế tiếp trong O(n) | 020 | [739](https://leetcode.com/problems/daily-temperatures/), [853](https://leetcode.com/problems/car-fleet/), [22](https://leetcode.com/problems/generate-parentheses/) |
| 033 | `binary-search-ii` — Tìm kiếm nhị phân trên đáp án | Tìm nhị phân trên mảng xoay và trên miền đáp án | 021 | [875](https://leetcode.com/problems/koko-eating-bananas/), [33](https://leetcode.com/problems/search-in-rotated-sorted-array/), [153](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/), [981](https://leetcode.com/problems/time-based-key-value-store/) |
| 034 | `linked-list-ii` — Danh sách liên kết nâng cao | Kết hợp list với map, thiết kế LRU | 023 | [143](https://leetcode.com/problems/reorder-list/), [19](https://leetcode.com/problems/remove-nth-node-from-end-of-list/), [138](https://leetcode.com/problems/copy-list-with-random-pointer/), [2](https://leetcode.com/problems/add-two-numbers/), [287](https://leetcode.com/problems/find-the-duplicate-number/), [146](https://leetcode.com/problems/lru-cache/) |
| 035 | `trees-bfs-and-bst` — BFS và cây nhị phân tìm kiếm | Duyệt theo tầng, tính chất BST, dựng cây | 024 | [235](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/), [102](https://leetcode.com/problems/binary-tree-level-order-traversal/), [199](https://leetcode.com/problems/binary-tree-right-side-view/), [1448](https://leetcode.com/problems/count-good-nodes-in-binary-tree/), [98](https://leetcode.com/problems/validate-binary-search-tree/), [230](https://leetcode.com/problems/kth-smallest-element-in-a-bst/), [105](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) |
| 036 | `tries` — Trie (cây tiền tố) | Cài trie để tìm theo tiền tố và ký tự đại diện | 024 | [208](https://leetcode.com/problems/implement-trie-prefix-tree/), [211](https://leetcode.com/problems/design-add-and-search-words-data-structure/) |
| 037 | `heap-ii` — Heap nâng cao | Top-k, lập lịch, trộn luồng dữ liệu | 025 | [973](https://leetcode.com/problems/k-closest-points-to-origin/), [215](https://leetcode.com/problems/kth-largest-element-in-an-array/), [621](https://leetcode.com/problems/task-scheduler/), [355](https://leetcode.com/problems/design-twitter/) |
| 038 | `backtracking` — Quay lui | Sinh tổ hợp, hoán vị, cắt nhánh khi không hợp lệ | 024 | [78](https://leetcode.com/problems/subsets/), [39](https://leetcode.com/problems/combination-sum/), [46](https://leetcode.com/problems/permutations/), [90](https://leetcode.com/problems/subsets-ii/), [40](https://leetcode.com/problems/combination-sum-ii/), [79](https://leetcode.com/problems/word-search/), [131](https://leetcode.com/problems/palindrome-partitioning/), [17](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) |
| 039 | `graphs-traversal` — Đồ thị: DFS và BFS | Duyệt lưới và đồ thị, BFS nhiều nguồn | 017, 035, 038 | [200](https://leetcode.com/problems/number-of-islands/), [133](https://leetcode.com/problems/clone-graph/), [695](https://leetcode.com/problems/max-area-of-island/), [417](https://leetcode.com/problems/pacific-atlantic-water-flow/), [130](https://leetcode.com/problems/surrounded-regions/), [994](https://leetcode.com/problems/rotting-oranges/), [286](https://leetcode.com/problems/walls-and-gates/) (Premium) |
| 040 | `graphs-topo-union-find` — Sắp xếp topo và Union-Find | Phát hiện chu trình, thứ tự phụ thuộc, thành phần liên thông | 039 | [207](https://leetcode.com/problems/course-schedule/), [210](https://leetcode.com/problems/course-schedule-ii/), [684](https://leetcode.com/problems/redundant-connection/), [323](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) (Premium), [261](https://leetcode.com/problems/graph-valid-tree/) (Premium) |
| 041 | `dp-1d` — Quy hoạch động 1 chiều | Định nghĩa trạng thái và công thức truy hồi 1 chiều | 026 | [198](https://leetcode.com/problems/house-robber/), [213](https://leetcode.com/problems/house-robber-ii/), [5](https://leetcode.com/problems/longest-palindromic-substring/), [647](https://leetcode.com/problems/palindromic-substrings/), [91](https://leetcode.com/problems/decode-ways/), [322](https://leetcode.com/problems/coin-change/), [152](https://leetcode.com/problems/maximum-product-subarray/), [139](https://leetcode.com/problems/word-break/), [300](https://leetcode.com/problems/longest-increasing-subsequence/), [416](https://leetcode.com/problems/partition-equal-subset-sum/) |
| 042 | `greedy` — Tham lam | Chọn tối ưu cục bộ và biết khi nào nó đúng | 041 | [53](https://leetcode.com/problems/maximum-subarray/), [55](https://leetcode.com/problems/jump-game/), [45](https://leetcode.com/problems/jump-game-ii/), [134](https://leetcode.com/problems/gas-station/), [846](https://leetcode.com/problems/hand-of-straights/), [1899](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/), [763](https://leetcode.com/problems/partition-labels/), [678](https://leetcode.com/problems/valid-parenthesis-string/) |
| 043 | `intervals` — Khoảng (intervals) | Sắp theo điểm đầu rồi gộp, chèn, đếm chồng lấn | 042 | [57](https://leetcode.com/problems/insert-interval/), [56](https://leetcode.com/problems/merge-intervals/), [435](https://leetcode.com/problems/non-overlapping-intervals/), [252](https://leetcode.com/problems/meeting-rooms/) (Premium), [253](https://leetcode.com/problems/meeting-rooms-ii/) (Premium) |
| 044 | `math-and-matrix` — Toán và ma trận | Xoay, xoắn ốc, lũy thừa nhanh, nhân chuỗi số | 028 | [48](https://leetcode.com/problems/rotate-image/), [54](https://leetcode.com/problems/spiral-matrix/), [73](https://leetcode.com/problems/set-matrix-zeroes/), [50](https://leetcode.com/problems/powx-n/), [43](https://leetcode.com/problems/multiply-strings/), [2013](https://leetcode.com/problems/detect-squares/) |
| 045 | `bit-manipulation-ii` — Thao tác bit nâng cao | Cộng không dùng dấu +, xử lý tràn số | 027 | [371](https://leetcode.com/problems/sum-of-two-integers/), [7](https://leetcode.com/problems/reverse-integer/) |

## L3 — Senior
Mục tiêu bậc: giải bài Hard, đồ thị nâng cao và quy hoạch động 2 chiều; review lời giải của người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 046 | `hard-two-pointers-and-window` — Hai con trỏ và cửa sổ (Hard) | Kết hợp cửa sổ, deque đơn điệu, hai con trỏ | 030, 031 | [42](https://leetcode.com/problems/trapping-rain-water/), [76](https://leetcode.com/problems/minimum-window-substring/), [239](https://leetcode.com/problems/sliding-window-maximum/) |
| 047 | `hard-stack-and-binary-search` — Stack và tìm nhị phân (Hard) | Stack đơn điệu cho diện tích, tìm nhị phân trên phân hoạch | 032, 033 | [84](https://leetcode.com/problems/largest-rectangle-in-histogram/), [4](https://leetcode.com/problems/median-of-two-sorted-arrays/) |
| 048 | `hard-lists-and-heaps` — List và heap (Hard) | Trộn k danh sách, đảo theo nhóm, median luồng | 034, 037 | [23](https://leetcode.com/problems/merge-k-sorted-lists/), [25](https://leetcode.com/problems/reverse-nodes-in-k-group/), [295](https://leetcode.com/problems/find-median-from-data-stream/) |
| 049 | `hard-trees-and-tries` — Cây và trie (Hard) | Đường đi lớn nhất, tuần tự hóa cây, trie + quay lui | 035, 036 | [124](https://leetcode.com/problems/binary-tree-maximum-path-sum/), [297](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/), [212](https://leetcode.com/problems/word-search-ii/) |
| 050 | `hard-backtracking` — Quay lui (Hard) | Cắt nhánh hiệu quả trên bàn cờ | 038 | [51](https://leetcode.com/problems/n-queens/) |
| 051 | `advanced-graphs` — Đồ thị nâng cao | Dijkstra, Prim/Kruskal, Bellman-Ford, Euler, topo trên ký tự | 040 | [332](https://leetcode.com/problems/reconstruct-itinerary/), [1584](https://leetcode.com/problems/min-cost-to-connect-all-points/), [743](https://leetcode.com/problems/network-delay-time/), [778](https://leetcode.com/problems/swim-in-rising-water/), [269](https://leetcode.com/problems/alien-dictionary/) (Premium), [787](https://leetcode.com/problems/cheapest-flights-within-k-stops/), [127](https://leetcode.com/problems/word-ladder/) |
| 052 | `dp-2d` — Quy hoạch động 2 chiều | Trạng thái 2 chiều trên lưới và trên hai chuỗi | 041 | [62](https://leetcode.com/problems/unique-paths/), [1143](https://leetcode.com/problems/longest-common-subsequence/), [309](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/), [518](https://leetcode.com/problems/coin-change-ii/), [494](https://leetcode.com/problems/target-sum/), [97](https://leetcode.com/problems/interleaving-string/), [329](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/), [115](https://leetcode.com/problems/distinct-subsequences/), [72](https://leetcode.com/problems/edit-distance/) |
| 053 | `hard-dp` — Quy hoạch động (Hard) | DP trên khoảng và khớp mẫu | 052 | [312](https://leetcode.com/problems/burst-balloons/), [10](https://leetcode.com/problems/regular-expression-matching/) |
| 054 | `hard-intervals` — Khoảng (Hard) | Kết hợp sắp xếp, heap và truy vấn offline | 043, 037 | [1851](https://leetcode.com/problems/minimum-interval-to-include-each-query/) |

## L4 — Master
Mục tiêu bậc: giải thích đánh đổi, chứng minh tính đúng, và dạy lại. Bài 059 tổng hợp toàn khóa.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 055 | `amortized-analysis` — Phân tích khấu hao | Giải thích chi phí khấu hao (mảng động, union-find) và định lý thợ | 054 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 056 | `correctness-proofs` — Chứng minh tính đúng | Dùng bất biến vòng lặp và lập luận hoán đổi cho thuật toán tham lam | 042, 051 | https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ |
| 057 | `dp-design-trade-offs` — Thiết kế quy hoạch động | Chọn top-down hay bottom-up, nén trạng thái, đánh đổi bộ nhớ | 053 | https://cp-algorithms.com/ |
| 058 | `pattern-recognition` — Nhận diện dạng bài | Từ đề bài chọn đúng pattern, ôn trộn các dạng bài LeetCode | 055, 056, 057 | https://neetcode.io/roadmap |
| 059 | `course-review` — Tổng hợp toàn khóa | Ôn lại toàn bộ cấu trúc dữ liệu, thuật toán và dạng bài; bảng tra nhanh; dạy lại cho người khác | 058 | Toàn bộ nguồn của track |

