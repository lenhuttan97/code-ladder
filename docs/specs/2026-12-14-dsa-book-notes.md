# DSA Book Notes — Source verification for dsa track

Sources consulted (read-only, local PDFs):
- Grokking Algorithms, 1st ed. (2016), Aditya Y. Bhargava, Manning. Local PDF:
  /home/tan-le/Documents/myBooks/Grokking Algorithms.pdf (258 pages).
- Introduction to Algorithms, 3rd ed. (CLRS), Cormen/Leiserson/Rivest/Stein, MIT Press.
  Local PDF: /home/tan-le/Documents/myBooks/Introduction to algorithms.pdf (1313 pages).

All book text below is paraphrased (no verbatim sentence beyond a short phrase). Citations give book, edition, chapter/section, printed page.

---

## 1. Grokking Algorithms (1st ed., 2016)

### Chapter 1 — Introduction to algorithms (printed pp. 1–20)

**Big O notation (pp. 10–19):**
- Running time is about how the number of operations grows as input size grows, not seconds (p. 10–11).
- Simple search checks each element: up to n guesses for n items = linear time. Binary search halves the list each step: at most 7 guesses for 100 items, at most 32 for 4 billion = logarithmic time (p. 10).
- Big O notation is written O(n), O(log n), etc.; it counts operations and describes worst-case growth (p. 10–11, 15).
- Example run times from fastest to slowest: O(log n) binary search; O(n) simple search; O(n log n) quicksort (ch. 4); O(n²) selection sort (ch. 2); O(n!) traveling salesperson (p. 15).
- Big O establishes a worst-case run time (simple search still O(n) even if the target is the first entry); average vs worst case is discussed in chapter 4 (p. 15, note).
- O(log n) is faster than O(n), and the gap grows as the list grows (p. 14, 19 recap).
- Recap (p. 19): binary search much faster than simple search; algorithm speed measured in growth of operations, written in Big O.

### Chapter 2 — Selection sort (printed pp. 21–36)

**Arrays and linked lists (pp. 24–31):**
- Array: items stored contiguously (right next to each other) in memory (p. 24).
- Adding to an array may require moving everything to a new, bigger chunk of memory if there is no room next door (movie-seat analogy, p. 24–25). Workaround: "hold seats" / overallocate, but wastes memory or you may still have to move (p. 25).
- Linked list: items can be anywhere in memory; each item stores the address of the next item; adding never requires moving items and does not need contiguous space (treasure-hunt analogy, p. 25–26).
- Arrays give random access: you know the address of every item, so looking up the i-th element is instant by simple math (p. 26–27). Linked lists need sequential access: start at item #1 and follow links (p. 26–27).
- Array element numbering starts at index 0 (p. 27–28).
- Inserting into the middle of an array requires shifting all later elements (and possibly copying to a new location if full); a linked list just re-points the previous element (p. 29).
- Deletion from an array shifts everything up; from a list just re-points. Insertions can fail when memory is full; deletions always work (p. 30).
- Insertions/deletions are O(1) only if you can instantly reach the element (p. 30). Arrays are used a lot because they allow random access / faster reads (p. 30–31).

### Chapter 5 — Hash tables (printed pp. 73–93)

**Concept and analogy (pp. 73–78):**
- Hash table maps keys to values; "the first data structure with extra logic behind it" — uses a hash function to decide where to store elements (p. 78–79).
- Grocery-store analogy: an unalphabetized price book needs simple search O(n); an alphabetized one allows binary search O(log n); a hash table is like a buddy "Maggie" who tells you any price in O(1) no matter how big the book (p. 73–75).
- Hash function maps a string to a number; requirements: consistent (same input -> same output) and spreads different inputs to different numbers (p. 76).
- Combine a hash function with an array -> hash table. Python example uses dict (p. 77–79).

**Use cases (pp. 79–85):**
- Lookups: phone book name -> phone number; DNS resolution (web address -> IP address) (p. 79–81).
- Preventing duplicate entries: voting booth — check whether a name already voted (p. 81–85).
- Caching: memorize a page/answer instead of recomputing (p. 83–85).
- Recap (p. 86): good for modeling one-to-one relationships, filtering duplicates, caching.

**Collisions (pp. 86–88):**
- It is almost impossible to write a hash function that always maps different keys to different slots (white lie) (p. 86–87).
- Collision: two keys assigned the same slot; storing over the old value loses data (apples/avocados example) (p. 87–88).
- Simplest fix: start a linked list at the slot (chaining). If lists get long the table slows down, approaching a plain linked list (p. 88).
- Lessons: the hash function matters (map keys evenly); long linked lists slow the table a lot, but not with a good hash function (p. 88).

**Performance (pp. 88–93):**
- Average case: hash tables take O(1) for everything = constant time, flat regardless of table size (p. 88–89).
- Worst case: O(n) — linear time — for everything, really slow (p. 90).
- Average case as fast as arrays at searching and as fast as linked lists at inserts/deletes — best of both worlds; worst case slow at all of those (p. 90).
- To avoid worst case, avoid collisions: need (a) low load factor, (b) good hash function (p. 90).
- Load factor = occupied slots / total slots (examples 2/5 = 0.4; 1/3; 1; 2 means more items than slots) (p. 90–91).
- Resizing: when load factor grows, create a bigger array (rule of thumb: twice the size) and re-insert; resize when load factor > 0.7; resizing is expensive but averaged out hash tables still take O(1) (p. 91–92).
- A good hash function distributes values evenly across the array (p. 92).
- Recap (p. 93): you almost never implement a hash table yourself; the language provides one; assume average-case constant time.

---

## 2. CLRS, 3rd ed. — Chapter 11 Hash Tables (printed pp. 253–279)

### 11.1 Direct-address tables (pp. 254–255)
- Direct addressing works when the universe U of keys is small: U = {0, 1, ..., m-1}; array T[0..m-1], one slot per key; DIRECT-ADDRESS-SEARCH/INSERT/DELETE each O(1) (p. 254).

### 11.2 Hash tables (pp. 256–262)
- When stored keys K are much smaller than universe U, hash table needs storage Θ(|K|) but average-case search is O(1); this bound is average-case, unlike direct addressing's worst-case (p. 256).
- Hash function h maps U to slots {0, ..., m-1}; element with key k stored in slot h(k) (p. 256–257).
- Collision: two keys hash to the same slot. Avoiding collisions altogether is impossible because |U| > m; a good hash function minimizes but cannot eliminate them (p. 257).
- Chaining: all elements hashing to the same slot go into the same linked list; slot holds head pointer or NIL (p. 257, Figure 11.3).
- CHAINED-HASH-INSERT/SEARCH/DELETE. Worst-case insert O(1); delete O(1) if lists doubly linked; search worst-case proportional to list length (p. 258).
- Load factor α = n/m = average number of elements stored in a chain; α can be <, =, or > 1 (p. 258).
- Worst case: all n keys hash to same slot -> list of length n -> search Θ(n), no better than one linked list; hash tables are not used for worst-case performance (p. 258).
- Simple uniform hashing assumption: each element equally likely to hash to any slot, independently (p. 258–259).
- Theorem 11.1: unsuccessful search average-case Θ(1 + α). Theorem 11.2: successful search average-case Θ(1 + α) (p. 259).

### 11.3 Hash functions (pp. 262–268)
- Good hash function approximates simple uniform hashing (p. 262–263).
- Division method: h(k) = k mod m; avoid m a power of 2; a prime not too close to a power of 2 is often good. Example: n = 2000 strings, table size m = 701 to average 3 elements examined in unsuccessful search (p. 263).
- Multiplication method and universal hashing also covered (pp. 264–268); universal hashing thwarts adversarial inputs that force Θ(n) average retrieval under any fixed hash function (p. 265).

### 11.4 Open addressing (pp. 269–276)
- Open addressing: all elements occupy the table itself; each slot holds an element or NIL. Table can "fill up," so load factor α can never exceed 1 (p. 269–270).
- Probe sequence h(k,0), h(k,1), ..., h(k,m-1) must be a permutation of 0..m-1. HASH-INSERT / HASH-SEARCH pseudocode (p. 270–271).
- Deletion is difficult: mark slot DELETED instead of NIL; with DELETED, search times no longer depend on load factor; chaining more commonly chosen when keys must be deleted (p. 270–271).
- Uniform hashing assumption for analysis (idealized; hard to implement; double hashing is a good approximation) (p. 271).
- Three techniques: linear probing h(k,i) = (h'(k)+i) mod m (only m probe sequences, suffers primary clustering); quadratic probing (secondary clustering); double hashing h(k,i) = (h1(k) + i·h2(k)) mod m (many probe sequences, ≈ uniform hashing) (pp. 271–274). h2(k) must be relatively prime to m (p. 273).
- Theorem 11.6: open addressing, uniform hashing, load factor α = n/m < 1: expected probes in unsuccessful search ≤ 1/(1−α). Half full → ≤ 2 probes; 90% full → ≤ 10 probes; constant α -> O(1) (pp. 274–275).
- Corollary 11.7: insert ≤ 1/(1−α) probes average (p. 275).
- Theorem 11.8: successful search ≤ (1/α)·ln(1/(1−α)) probes average (p. 276).

### 11.5 Perfect hashing (pp. 277–279)
- Static key set: perfect hashing gives O(1) worst-case search via two-level hashing; secondary table size m_j = n_j² (pp. 277–279).

---

## 3. Claim check — tracks/dsa/L1-junior/018-arrays-and-hashing/lesson.md

Lesson file: tracks/dsa/L1-junior/018-arrays-and-hashing/lesson.md (status: verified).
Sources cited in lesson header: Grokking 1st ed. ch. 5 hash tables (Manning link); LeetCode 217/242/1; NeetCode; Java HashMap docs; Python dict docs.

### Claims supported by the books

| Lesson claim | Location in lesson | Supported by | Book basis |
|---|---|---|---|
| Hash-table lookup average O(1) | §Giải thích, line 35–38; §Lỗi hay gặp line 172–173 | Yes | Grokking ch.5 p.88–89 ("average case O(1) for everything"); CLRS ch.11 p.258–259 Theorems 11.1/11.2 (Θ(1+α) average) |
| Hash table not always O(1); average only; worst case (many collisions) slower | §Lỗi hay gặp line 172–174 | Yes | Grokking ch.5 p.90 ("worst case O(n)… for everything"); CLRS ch.11 p.258 (all n keys to one slot -> Θ(n)) |
| Brute force = nested loops, about n² steps for n elements | §Giải thích line 32–33 | Partially (general) | O(n²) appears for selection sort (Grokking ch.1 p.15; ch.2), but these books do not analyze contains-duplicate/two-sum brute force specifically |
| Hash-table approach O(n) time, O(n) memory; "bộ nhớ lấy thời gian" trade-off | §Giải thích line 40–41 | Yes | Storage Θ(|K|) (CLRS ch.11 p.256); memory-for-speed trade-off is the standard framing (Grokking ch.5 p.88–89) |
| Sorted-then-scan O(n log n) | §217 line 61 | Partially | O(n log n) = quicksort (Grokking ch.1 p.15); not a contains-duplicate analysis in these books |
| Use hash table to block duplicate entries (Grokking ch.5) | §Giải thích line 36 (source pointer) | Yes | Grokking ch.5 "Preventing duplicate entries" pp.81–85 (voting booth) |

### Claims NOT directly supported by these two books (not necessarily wrong)

| Lesson claim | Location | Assessment |
|---|---|---|
| Java `HashSet`/`HashMap`, Python `set`/`dict` give average O(1) | §Giải thích line 35 | Books support hash-table average O(1) conceptually (Grokking ch.5 p.88–89; CLRS ch.11 p.258–259), but neither book covers Java HashMap internals. Grokking shows Python `dict` syntax only (pp.77–79, 83–84). Language-specific O(1) claims come from the language docs cited in the header, not from these books. |
| Valid Anagram O(1) memory because alphabet has only 26 letters | §242 line 93 | Reasonable (fixed-size array = O(1) space), but these books do not analyze this specific problem or bounded-alphabet space. |
| Brute force / sorted complexity for each LeetCode problem (Contains Duplicate O(n²), etc.) | §217, §242, §1 | General algorithm facts; not derived from or analyzed in these books. |
| "Ask before write" ordering in Two Sum to avoid self-pairing ([3,3], target=6) | §1 line 158–160, §Lỗi hay gặp line 164–167 | LeetCode-specific implementation detail; not in these books. Not contradicted by them. |

### Wrong claims
None found. Every lesson statement about hash-table complexity (average O(1), worst case O(n) with collisions, memory–time trade-off) is consistent with Grokking Algorithms ch. 5 and CLRS ch. 11.

### Summary for the L0 lessons (000 big-o, 001 arrays-and-strings, 002 hash-table)
Useful Grokking anchors:
- Big O: worst-case growth in operations, O(log n)/O(n)/O(n log n)/O(n²)/O(n!) — ch.1 pp.10–15.
- Arrays vs linked lists: contiguous vs linked memory; random access O(1) read for arrays; O(1) insert/delete only at known position; shifting/copying costs — ch.2 pp.24–31.
- Hash tables: average O(1), worst O(n), collisions via chaining, load factor α = n/m, resize above ~0.7 — ch.5 pp.73–93.

Useful CLRS anchors:
- Load factor α = n/m; chaining average Θ(1+α), worst Θ(n) — ch.11 pp.258–259.
- Open addressing: α ≤ 1, unsuccessful search ≤ 1/(1−α) probes — ch.11 pp.269–275.
- Collision resolution: chaining vs open addressing (linear/quadratic/double hashing) — ch.11 pp.256–276.

Notes path: docs/specs/2026-12-14-dsa-book-notes.md

Erratum: the chapter 5 recap in Grokking Algorithms 1st ed. prints the resize threshold as ".07"; the body text (p. 91–92) says 0.7. Use 0.7.
