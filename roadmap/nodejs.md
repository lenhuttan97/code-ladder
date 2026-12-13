# Roadmap: Node.js

Ghi chú: track `react` học sau track này.

- Track: `nodejs`
- Học trước: none
- Nguồn chính:
  - https://www.freecodecamp.org/learn/javascript-v9
  - https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures
  - https://www.freecodecamp.org/learn/back-end-development-and-apis
  - https://expressjs.com/
  - https://nodejs.org/en/docs
  - https://www.postgresql.org/docs/
  - https://dev.mysql.com/doc/
  - https://sqlite.org/docs.html
  - https://www.rabbitmq.com/docs

Mỗi bài ánh xạ thư mục `tracks/nodejs/L<n>-<tier>/<nnn>-<slug>/`, số `nnn` chạy liên tục trên toàn track (L0 bắt đầu 001).

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được chương trình đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `hello-world` — Chào JavaScript | Viết và chạy chương trình JavaScript đầu tiên, in ra console. | — | https://www.freecodecamp.org/learn/javascript-v9 |
| 002 | `variables-data-types` — Biến và kiểu dữ liệu | Khai báo `let`/`const`, dùng string, number, boolean. | 001 | https://www.freecodecamp.org/learn/javascript-v9 |
| 003 | `operators` — Toán tử và biểu thức | Dùng toán tử số học, gán, so sánh trong biểu thức. | 002 | https://www.freecodecamp.org/learn/javascript-v9 |
| 004 | `conditionals` — Câu điều kiện if/else | Phân nhánh chương trình theo điều kiện. | 003 | https://www.freecodecamp.org/learn/javascript-v9 |
| 005 | `functions` — Hàm | Khai báo và gọi hàm, truyền tham số, trả về giá trị. | 004 | https://www.freecodecamp.org/learn/javascript-v9 |
| 006 | `loops` — Vòng lặp | Lặp qua dữ liệu với `for` và `while`. | 005 | https://www.freecodecamp.org/learn/javascript-v9 |

## L1 — Junior
Mục tiêu bậc: xây dựng tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `arrays` — Mảng | Tạo mảng, truy cập, thêm và xóa phần tử. | 006 | https://www.freecodecamp.org/learn/javascript-v9 |
| 008 | `objects` — Đối tượng | Dùng thuộc tính, phương thức và từ khóa `this`. | 007 | https://www.freecodecamp.org/learn/javascript-v9 |
| 009 | `higher-order-functions` — Hàm giai cấp cao | Dùng `map`, `filter`, `reduce` xử lý mảng. | 008 | https://www.freecodecamp.org/learn/javascript-v9 |
| 010 | `asynchronous-js` — JavaScript bất đồng bộ | Dùng callback, Promise và `async/await`. | 009 | https://www.freecodecamp.org/learn/javascript-v9 |
| 011 | `node-runtime` — Môi trường chạy Node.js | Cài Node.js, chạy tệp `.js`, hiểu vòng lặp sự kiện cơ bản. | 010 | https://www.freecodecamp.org/learn/back-end-development-and-apis |
| 012 | `npm-packages` — Quản lý gói npm | Khởi tạo dự án, cài gói, chỉnh `package.json`. | 011 | https://www.freecodecamp.org/learn/back-end-development-and-apis |
| 013 | `modules` — Module Node.js | Xuất/nhập module với `require` và ES modules. | 012 | https://www.freecodecamp.org/learn/back-end-development-and-apis |
| 014 | `file-system` — Hệ thống tệp | Đọc và ghi tệp với module `fs` của Node.js. | 013 | https://www.freecodecamp.org/learn/back-end-development-and-apis |

## L2 — Mid
Mục tiêu bậc: xây dựng và kiểm thử một tính năng một mình.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 015 | `express-server` — Express server | Tạo server Express, xử lý yêu cầu và phản hồi HTTP. | 014 | https://expressjs.com/ |
| 016 | `routing` — Định tuyến Express | Xây dựng các route, dùng tham số URL và query string. | 015 | https://expressjs.com/ |
| 017 | `middleware` — Middleware Express | Viết middleware xử lý trước khi đến route. | 016 | https://expressjs.com/ |
| 018 | `rest-api` — REST API với Express | Xây dựng API RESTful với Express. | 017 | https://expressjs.com/ |
| 019 | `database-connection` — Kết nối cơ sở dữ liệu | Kết nối PostgreSQL, MySQL hoặc SQLite từ Node.js (driver hoặc ORM Prisma/Sequelize). | 018, database/011 | https://www.postgresql.org/docs/ |
| 020 | `testing-api` — Kiểm thử API | Viết kiểm thử cho API Node.js/Express. | 019 | https://nodejs.org/en/docs |
| 021 | `queue-connection` — Kết nối hàng đợi | Kết nối ứng dụng Node.js với hàng đợi (RabbitMQ/Redis). | 020, queue/008 | https://www.rabbitmq.com/docs |

## L3 — Senior
Mục tiêu bậc: thiết kế hệ thống và đánh giá code người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 022 | `validation` — Xác thực dữ liệu đầu vào | Xác thực dữ liệu đầu vào với schema (Zod/Joi). | 021 | (chưa xác minh) |
| 023 | `error-handling` — Middleware xử lý lỗi | Xử lý lỗi tập trung bằng middleware Express. | 022 | (chưa xác minh) |
| 024 | `authentication` — Xác thực và phân quyền | Dùng JWT, cookie, session để xác thực và phân quyền. | 023 | (chưa xác minh) |
| 025 | `performance` — Hiệu năng Node.js | Tối ưu hiệu năng với clustering, cache, stream. | 024 | https://nodejs.org/en/docs |
| 026 | `architecture` — Kiến trúc dự án | Tách lớp controller, service, repository trong dự án. | 025 | (chưa xác minh) |

## L4 — Master
Mục tiêu bậc: giải thích trade-off, nội bộ và giảng dạy.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 027 | `internals` — Nội bộ Node.js | Hiểu sâu vòng lặp sự kiện, libuv, worker threads. | 026 | (ngoài freeCodeCamp) |
| 028 | `scalability` — Mở rộng hệ thống | Mở rộng với load balancing, microservice. | 027 | (ngoài freeCodeCamp) |
| 029 | `security` — Bảo mật API | Dùng helmet, CORS, rate limiting, phòng tấn công injection. | 028 | (ngoài freeCodeCamp) |
| 030 | `production` — Triển khai và vận hành | Triển khai với Docker, CI/CD, giám sát hệ thống. | 029 | (ngoài freeCodeCamp) |
| 031 | `teaching` — Giảng dạy và review cấp master | Viết tài liệu, giảng dạy, review code ở cấp độ master. | 030 | (ngoài freeCodeCamp) |
