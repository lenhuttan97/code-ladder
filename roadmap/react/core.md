# Roadmap: react/core

- Track: `react/core`
- Học trước: L0 phần HTML/CSS không cần; phần DOM cần `nodejs/javascript` L1; từ L1 cần `nodejs/javascript` L2 (`nodejs/javascript#020–038`)
- Nhóm: `react` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `react/core`)
- Nguồn chính:
  - https://react.dev/learn
  - https://react.dev/reference/react
  - https://react.dev/reference/react/useState
  - https://react.dev/reference/react/useEffect
  - https://react.dev/reference/react/useContext
  - https://react.dev/reference/react/useReducer
  - https://react.dev/reference/react/useMemo
  - https://react.dev/reference/react/useCallback
  - https://react.dev/reference/react/useRef
  - https://react.dev/reference/react/useSyncExternalStore
  - https://react.dev/reference/react-dom/components
  - https://react.dev/learn/thinking-in-react
  - https://react.dev/learn/managing-state
  - https://testing-library.com/docs/react-testing-library/intro/
  - https://reactrouter.com/home
  - https://tanstack.com/query/latest/docs/framework/react/overview

Track `react/nextjs` là track framework; nó **không dạy lại** nội dung `react/core`: nó trỏ sang bài lõi trong cột "Học trước" (ví dụ `react/core#010` useState, `react/core#018` routing). Các bài Next.js (App Router, Server Component, data fetching, caching, auth, triển khai) nằm ở track `react/nextjs`, không nằm ở đây.

Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

Cài đặt: phần cài Vite ngắn nên gộp trong bài `#008`, kèm một video ngắn riêng.

## L0 — Beginner
Mục tiêu bậc: làm được trang web tĩnh và cho nó phản hồi thao tác. Phần HTML và CSS học được ngay, không cần biết lập trình.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `html-basics` — HTML | Viết trang bằng thẻ có nghĩa: tiêu đề, đoạn, danh sách, ảnh, link, form có nhãn | — | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content |
| 002 | `css-basics` — CSS | Dùng selector, màu, chữ, box model; hiểu quy tắc nào thắng khi trùng | 001 | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics |
| 003 | `css-layout` — Bố cục và responsive | Xếp bố cục bằng Flexbox và Grid; đổi bố cục theo cỡ màn hình | 002 | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout |
| 004 | `mini-project-profile-page` — Mini-project: trang giới thiệu bản thân | Làm một trang tĩnh có form, xem tốt trên điện thoại và máy tính | 001, 002, 003 | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout |
| 005 | `dom-basics` — DOM | Tìm, tạo, sửa và xóa phần tử trên trang bằng JavaScript | 004, nodejs/javascript#015 | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting |
| 006 | `dom-events` — Sự kiện trong trình duyệt | Bắt sự kiện click, nhập liệu và gửi form; chặn hành vi mặc định | 005 | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events |
| 007 | `mini-project-dom-todo` — Mini-project: Todo bằng DOM | Làm Todo không dùng thư viện; chỉ ra phần giữ dữ liệu và giao diện khớp nhau khó ở đâu (lý do cần React) | 005, 006 | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 008 | `jsx-and-components` — JSX và component | Tạo project bằng Vite; viết JSX, tách và kết hợp component | 007, nodejs/javascript#020–038 | https://react.dev/learn; https://react.dev/learn/build-a-react-app-from-scratch |
| 009 | `props` — Props | Truyền và dùng props, props đọc-only | 008 | https://react.dev/learn |
| 010 | `useState` — State với useState | Dùng useState để lưu và cập nhật trạng thái | 009 | https://react.dev/reference/react/useState |
| 011 | `events` — Sự kiện | Xử lý sự kiện trên component và phần tử DOM | 010 | https://react.dev/learn |
| 012 | `conditional-and-list` — Render có điều kiện và danh sách | Render có điều kiện, hiển thị danh sách bằng `map` | 010 | https://react.dev/learn |
| 013 | `forms` — Form | Xử lý form, input điều khiển, gửi form | 011, 012 | https://react.dev/learn |
| 014 | `mini-project-todo-list` — Mini-project: Todo list | Dùng JSX, props, state, sự kiện, render danh sách, form để xây Todo list | 008, 009, 010, 011, 012, 013 | https://react.dev/learn |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 015 | `useEffect` — useEffect và khi nào không cần nó | Dùng useEffect để đồng bộ với hệ thống bên ngoài, tránh dùng khi không cần | 010 | https://react.dev/reference/react/useEffect |
| 016 | `custom-hook` — Custom hook | Tách logic dùng lại thành custom hook | 010, 015 | https://react.dev/learn |
| 017 | `context` — Context | Chia sẻ trạng thái toàn cục bằng Context | 010 | https://react.dev/reference/react/useContext |
| 018 | `routing` — Routing (React Router) | Thiết lập route, navigation, tham số route | 008 | https://reactrouter.com/home |
| 019 | `data-fetching` — Data fetching và trạng thái loading/lỗi | Gọi API từ component, xử lý loading và lỗi | 015, 018 | https://react.dev/learn |
| 020 | `testing` — Test với Testing Library | Viết test component bằng React Testing Library | 012, 019 | https://testing-library.com/docs/react-testing-library/intro/ |
| 021 | `mini-project-data-app` — Mini-project: ứng dụng đọc dữ liệu từ server | Dùng data fetching, routing, test để xây ứng dụng đọc dữ liệu từ server | 015, 016, 017, 018, 019, 020 | https://react.dev/learn |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 022 | `react-typescript` — React với TypeScript | Khai báo kiểu cho props, state, sự kiện và custom hook | 016, nodejs/javascript#040 | https://react.dev/learn/typescript |
| 023 | `state-management` — Quản lý state lớn (reducer, thư viện store) | Dùng useReducer và thư viện store để quản lý state lớn | 010, 017 | https://react.dev/reference/react/useReducer |
| 024 | `tanstack-query` — Server state (TanStack Query) | Quản lý trạng thái server, cache, refetch bằng TanStack Query | 019 | https://tanstack.com/query/latest/docs/framework/react/overview |
| 025 | `performance` — Hiệu năng (React Compiler, memo, chia bundle) | Đo trước khi tối ưu; bật React Compiler để tự memo; biết khi nào vẫn cần `useMemo`, `useCallback`; tách bundle | 010, 016 | https://react.dev/learn/react-compiler/introduction; https://react.dev/reference/react/useMemo |
| 026 | `accessibility` — Accessibility | Viết component truy cập được, aria, điều hướng bằng bàn phím | 008 | https://react.dev/learn |
| 027 | `feature-folder-structure` — Kiến trúc thư mục theo feature | Tổ chức code theo feature, tách component/hook/utils | 023, 024 | https://react.dev/learn/managing-state |
| 028 | `mini-project-dashboard` — Mini-project: dashboard với state lớn + server state + hiệu năng | Dùng reducer/store, TanStack Query, tối ưu hiệu năng để xây dashboard | 023, 024, 025, 026 | https://react.dev/learn |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 029 | `reconciliation-and-fiber` — Reconciliation và Fiber | Giải thích reconciliation, Fiber tree và vòng đời render | 015 | https://react.dev/learn (UNVERIFIED — internals) |
| 030 | `concurrent-rendering` — Concurrent rendering | Giải thích concurrent rendering, Suspense, transitions | 029 | https://react.dev/learn (UNVERIFIED — internals) |
| 031 | `react-vs-frameworks` — React và các framework khác | So sánh React với Vue, Angular, Svelte bằng trade-off thật | 029 | https://react.dev/learn (UNVERIFIED — không có trang so sánh chính thức) |
| 032 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một khái niệm React cho người mới | 029, 031 | https://react.dev/learn |

## Đối chiếu từ roadmap/react/core.md (khung cũ)

| Khung cũ | Chủ đề | → react/core# | Ghi chú |
|---|---|---|---|
| L1 | JSX và component; props; state với useState; sự kiện; render có điều kiện và danh sách; form | 008–013 | Đánh số, thêm mini-project 014 |
| L1 mini-project | (chưa có) | 014 | Mới |
| L2 | useEffect và khi nào không cần nó; custom hook; context; routing; data fetching; test | 015–020 | Đánh số, thêm mini-project 021 |
| L2 mini-project | (chưa có) | 021 | Mới |
| L3 | quản lý state lớn; server state; hiệu năng; accessibility; kiến trúc thư mục | 023–027 | Đánh số, thêm mini-project 028 |
| L3 mini-project | (chưa có) | 028 | Mới |
| L4 | reconciliation và Fiber; concurrent rendering; React và các framework khác; dạy lại | 029–032 | Đánh số, thêm capstone 032 |

Bài mới (không có trong khung cũ): tất cả mini-project (014, 021, 028) và capstone 032. Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3, `docs/specs/2026-12-18-youtube-curriculum-research.md` mục 3.1 (consensus JavaScript trước → React).

Cập nhật 2026-12-22 (rà cho người mới): thêm bậc L0 về HTML, CSS, DOM (001–007) và `react-typescript` (022).
