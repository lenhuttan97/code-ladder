# Roadmap: react/core

- Track: `react/core`
- Học trước: `nodejs/javascript` L2 (#020–037)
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

Track `react/nextjs` là track framework; nó **không dạy lại** nội dung `react/core`: nó trỏ sang bài lõi trong cột "Học trước" (ví dụ `react/core#003` useState, `react/core#011` routing). Các bài Next.js (App Router, Server Component, data fetching, caching, auth, triển khai) nằm ở track `react/nextjs`, không nằm ở đây.

Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `jsx-and-components` — JSX và component | Viết JSX, tách component, kết hợp component | nodejs/javascript#020–037 | https://react.dev/learn |
| 002 | `props` — Props | Truyền và dùng props, props đọc-only | 001 | https://react.dev/learn |
| 003 | `useState` — State với useState | Dùng useState để lưu và cập nhật trạng thái | 002 | https://react.dev/reference/react/useState |
| 004 | `events` — Sự kiện | Xử lý sự kiện trên component và phần tử DOM | 003 | https://react.dev/learn |
| 005 | `conditional-and-list` — Render có điều kiện và danh sách | Render có điều kiện, hiển thị danh sách bằng `map` | 003 | https://react.dev/learn |
| 006 | `forms` — Form | Xử lý form, input điều khiển, gửi form | 004, 005 | https://react.dev/learn |
| 007 | `mini-project-todo-list` — Mini-project: Todo list | Dùng JSX, props, state, sự kiện, render danh sách, form để xây Todo list | 001, 002, 003, 004, 005, 006 | https://react.dev/learn |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 008 | `useEffect` — useEffect và khi nào không cần nó | Dùng useEffect để đồng bộ với hệ thống bên ngoài, tránh dùng khi không cần | 003 | https://react.dev/reference/react/useEffect |
| 009 | `custom-hook` — Custom hook | Tách logic dùng lại thành custom hook | 003, 008 | https://react.dev/learn |
| 010 | `context` — Context | Chia sẻ trạng thái toàn cục bằng Context | 003 | https://react.dev/reference/react/useContext |
| 011 | `routing` — Routing (React Router) | Thiết lập route, navigation, tham số route | 001 | https://reactrouter.com/home |
| 012 | `data-fetching` — Data fetching và trạng thái loading/lỗi | Gọi API từ component, xử lý loading và lỗi | 008, 011 | https://react.dev/learn |
| 013 | `testing` — Test với Testing Library | Viết test component bằng React Testing Library | 005, 012 | https://testing-library.com/docs/react-testing-library/intro/ |
| 014 | `mini-project-data-app` — Mini-project: ứng dụng đọc dữ liệu từ server | Dùng data fetching, routing, test để xây ứng dụng đọc dữ liệu từ server | 008, 009, 010, 011, 012, 013 | https://react.dev/learn |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 015 | `state-management` — Quản lý state lớn (reducer, thư viện store) | Dùng useReducer và thư viện store để quản lý state lớn | 003, 010 | https://react.dev/reference/react/useReducer |
| 016 | `tanstack-query` — Server state (TanStack Query) | Quản lý trạng thái server, cache, refetch bằng TanStack Query | 012 | https://tanstack.com/query/latest/docs/framework/react/overview |
| 017 | `performance` — Hiệu năng (memo, useMemo, useCallback, chia bundle) | Dùng React.memo, useMemo, useCallback, tách bundle | 003, 009 | https://react.dev/reference/react/useMemo |
| 018 | `accessibility` — Accessibility | Viết component truy cập được, aria, điều hướng bằng bàn phím | 001 | https://react.dev/learn |
| 019 | `feature-folder-structure` — Kiến trúc thư mục theo feature | Tổ chức code theo feature, tách component/hook/utils | 015, 016 | https://react.dev/learn/managing-state |
| 020 | `mini-project-dashboard` — Mini-project: dashboard với state lớn + server state + hiệu năng | Dùng reducer/store, TanStack Query, tối ưu hiệu năng để xây dashboard | 015, 016, 017, 018 | https://react.dev/learn |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 021 | `reconciliation-and-fiber` — Reconciliation và Fiber | Giải thích reconciliation, Fiber tree và vòng đời render | 008 | https://react.dev/learn (UNVERIFIED — internals) |
| 022 | `concurrent-rendering` — Concurrent rendering | Giải thích concurrent rendering, Suspense, transitions | 021 | https://react.dev/learn (UNVERIFIED — internals) |
| 023 | `react-vs-frameworks` — React và các framework khác | So sánh React với Vue, Angular, Svelte bằng trade-off thật | 021 | https://react.dev/learn (UNVERIFIED — không có trang so sánh chính thức) |
| 024 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một khái niệm React cho người mới | 021, 023 | https://react.dev/learn |

## Đối chiếu từ roadmap/react/core.md (khung cũ)

| Khung cũ | Chủ đề | → react/core# | Ghi chú |
|---|---|---|---|
| L1 | JSX và component; props; state với useState; sự kiện; render có điều kiện và danh sách; form | 001–006 | Đánh số, thêm mini-project 007 |
| L1 mini-project | (chưa có) | 007 | Mới |
| L2 | useEffect và khi nào không cần nó; custom hook; context; routing; data fetching; test | 008–013 | Đánh số, thêm mini-project 014 |
| L2 mini-project | (chưa có) | 014 | Mới |
| L3 | quản lý state lớn; server state; hiệu năng; accessibility; kiến trúc thư mục | 015–019 | Đánh số, thêm mini-project 020 |
| L3 mini-project | (chưa có) | 020 | Mới |
| L4 | reconciliation và Fiber; concurrent rendering; React và các framework khác; dạy lại | 021–024 | Đánh số, thêm capstone 024 |

Bài mới (không có trong khung cũ): tất cả mini-project (007, 014, 020) và capstone 024. Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3, `docs/specs/2026-12-18-youtube-curriculum-research.md` mục 3.1 (consensus JavaScript trước → React).