# Roadmap: react/nextjs

- Track: `react/nextjs`
- Học trước: `react/core` L2 (`react/core#015–021`)
- Nhóm: `react` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `react/nextjs`)
- Nguồn chính:
  - https://nextjs.org/docs
  - https://nextjs.org/docs/app
  - https://nextjs.org/docs/app/building-your-application/routing
  - https://nextjs.org/docs/app/building-your-application/data-fetching
  - https://nextjs.org/docs/app/building-your-application/authentication
  - https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents
  - https://nextjs.org/docs/app/building-your-application/deploying
  - https://nextjs.org/docs/app/building-your-application/optimizing
  - https://nextjs.org/docs/app/api-reference/functions/generate-metadata
  - https://react.dev/reference/react (UNVERIFIED — dùng cho Server/Client Component)
  - https://react.dev/reference/rsc/use-server (UNVERIFIED)

Track `react/nextjs` là track framework; nó **không dạy lại** nội dung `react/core`: nó trỏ sang bài lõi trong cột "Học trước" (ví dụ `react/core#015` useEffect, `react/core#018` routing). Các bài React lõi (JSX, component, state, hook) nằm ở track `react/core`, không nằm ở đây.

Phiên bản: dạy theo Next.js 16.

Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `app-router-layout-page` — App Router, layout và page | Thiết lập App Router, layout, page, route | react/core#015–021 | https://nextjs.org/docs/app/building-your-application/routing |
| 002 | `server-client-component` — Server component và client component | Phân biệt và dùng Server/Client Component ('use client') | 001 | https://react.dev/reference/react (UNVERIFIED) |
| 003 | `data-fetching` — Data fetching | Lấy dữ liệu trong Server Component | 002 | https://nextjs.org/docs/app/building-your-application/data-fetching |
| 004 | `route-handler` — Route handler | Viết route handler (GET/POST) trong App Router | 003 | https://nextjs.org/docs/app/building-your-application/routing |
| 005 | `server-action-form` — Form với server action | Xử lý form bằng Server Action | 003, 004 | https://nextjs.org/docs/app/building-your-application/data-fetching |
| 006 | `mini-project-server-page` — Mini-project: trang đọc dữ liệu từ server + layout + route handler | Dùng App Router, Server Component, data fetching, route handler để xây trang đọc dữ liệu từ server | 001, 002, 003, 004, 005 | https://nextjs.org/docs/app/building-your-application/routing |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `caching-revalidate` — Cache Components và revalidate | Bật `cacheComponents`, dùng `use cache`, `cacheLife`, `cacheTag`; làm mới bằng `revalidateTag`; đọc được kiểu cache cũ | 003 | https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents; https://nextjs.org/docs/app/api-reference/directives/use-cache |
| 008 | `auth` — Auth | Xác thực trong App Router bằng session; dùng `proxy` (tên mới của middleware từ Next.js 16); kiểm tra quyền ở nơi đọc dữ liệu | 004 | https://nextjs.org/docs/app/guides/authentication; https://nextjs.org/docs/app/api-reference/file-conventions/proxy |
| 009 | `server-component-db` — Database từ server component | Truy vấn CSDL từ Server Component | 003 | https://nextjs.org/docs/app/building-your-application/data-fetching |
| 010 | `seo-metadata` — SEO và metadata | Dùng generateMetadata và Metadata API | 001 | https://nextjs.org/docs/app/api-reference/functions/generate-metadata |
| 011 | `deploy` — Triển khai | Triển khai ứng dụng Next.js | 010 | https://nextjs.org/docs/app/building-your-application/deploying |
| 012 | `mini-project-fullstack-app` — Mini-project: ứng dụng fullstack với auth + caching + triển khai | Dùng caching, auth, database từ server component, SEO, triển khai để xây ứng dụng fullstack | 007, 008, 009, 010, 011 | https://nextjs.org/docs/app/guides/authentication |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `rendering-model` — Rendering model (SSR, SSG, streaming) và trade-off | Giải thích SSR, SSG, streaming, ISR và đánh giá trade-off | 003, 007 | https://nextjs.org/docs/app/getting-started; https://nextjs.org/docs/app/getting-started/fetching-data |
| 014 | `nextjs-vs-spa` — Next.js và SPA thuần | So sánh Next.js với SPA thuần bằng trade-off thật | 013 | https://nextjs.org/docs (UNVERIFIED — không có trang so sánh chính thức) |
| 015 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích App Router cho người mới | 013, 014 | https://nextjs.org/docs |

## Đối chiếu từ roadmap/react/nextjs.md (khung cũ)

| Khung cũ | Chủ đề | → react/nextjs# | Ghi chú |
|---|---|---|---|
| L2 | App Router, layout và page; server component và client component; data fetching; route handler; form với server action | 001–005 | Đánh số, thêm mini-project 006 |
| L2 mini-project | (chưa có) | 006 | Mới |
| L3 | caching và revalidate; auth; database từ server component; SEO và metadata; triển khai | 007–011 | Đánh số, thêm mini-project 012 |
| L3 mini-project | (chưa có) | 012 | Mới |
| L4 | rendering model (SSR, SSG, streaming) và trade-off; Next.js và SPA thuần; dạy lại | 013–015 | Đánh số, thêm capstone 015 |

Bài mới (không có trong khung cũ): tất cả mini-project (006, 012) và capstone 015. Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3.