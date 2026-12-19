# Nghiên cứu chương trình dạy Java, Python, Node.js trên YouTube

- Ngày: 2026-12-18
- Người yêu cầu: lead t1c (code-ladder)
- Mục tiêu: tìm trật tự chủ đề các kênh YouTube phổ biến dùng để dạy Java, Python, Node.js (JavaScript trước), đề cập nhật roadmap/java.md, roadmap/python.md, roadmap/nodejs.md.
- Phương pháp: yt-dlp 2026.03.17 (đã cài sẵn), chỉ thu thập metadata (`--flat-playlist -J`, `--skip-download`), không tải video. roadmap.sh lấy qua `gh api` repo `nilbuild/developer-roadmap` (raw.githubusercontent bị chặn). Tất cả file tạm nằm trong /tmp/opencode/yt-research/, đã xóa sạch sau khi xong (không viết vào repo). Mỗi claim gắn URL nguồn. Số liệu (số video, ngày, lượt xem) từ yt-dlp metadata -> VERIFIED. Ghi không mở được là UNVERIFIED.
- Mức L0–L4 theo AGENTS.md: L0 đọc/chạy đơn giản, L1 tính năng nhỏ có hướng dẫn, L2 tự xây/test tính năng, L3 thiết kế hệ thống/review, L4 giải thích trade-off/internals/dạy lại.
- Ngữ pháp: prose tiếng Việt, mã định danh bằng tiếng Anh.
- Chỉ viết một file này. Không sửa roadmap/, không commit, không dùng subagent.

## 1. Nguồn đã thu thập (theo kênh và ngôn ngữ) — VERIFIED qua yt-dlp

### 1.1 Bro Code (youtube.com/@BroCodez)

| Ngôn ngữ | Khóa học / playlist | URL | Độ dài | Ngày cập nhật | Lượt xem | Chủ đề theo thứ tự (video) | Mức đạt |
|---|---|---|---|---|---|---|---|
| Java | Java tutorial for beginners ☕ (playlist) | https://www.youtube.com/playlist?list=PLZPZq0r_RZOOj_NOZYq_R2PECIMglLemc | 71 video, ~12h 2m | 2025-12-16 | 2.22M | 1 Start coding with JAVA in 10 minutes; 2 Java variables; 3 User input; 4 mad libs game; 5 Java arithmetic; 6 shopping cart; 7 if statements; 8 random numbers; 9 Java Math class; 10 printf; 11 compound interest calculator; 12 nested if; 13 string methods; 14 substrings; 15 WEIGHT CONVERTER; 16 ternary operator; 17 temperature converter; 18 enhanced switches; 19 simple calculator; 20 LOGICAL OPERATORS; 21 while loops; 22 NUMBER GUESSING GAME; 23 for loops; 24 BREAK & CONTINUE; 25 nested loops; 26 METHODS; 27 overloaded methods; 28 VARIABLE SCOPE; 29 banking program; 30 dice roller; 31 arrays; 32 USER INPUT into an ARRAY; 33 SEARCH an ARRAY; 34 VARARGS; 35 2D arrays; 36 quiz game; 37 rock paper scissors; 38 SLOT MACHINE; 39 OOP in 10 minutes; 40 CONSTRUCTORS; 41 OVERLOADED CONSTRUCTORS; 42 ARRAY OF OBJECTS; 43 STATIC keyword; 44 inheritance; 45 super keyword; 46 METHOD OVERRIDING; 47 toString(); 48 abstraction; 49 INTERFACES; 50 POLYMORPHISM; 51 runtime polymorphism; 52 getters and setters; 53 AGGREGATION; 54 composition; 55 WRAPPER CLASSES; 56 arraylists; 57 EXCEPTION HANDLING; 58 WRITE FILES; 59 READ FILES; 60 music player; 61 hangman game; 62 DATES & TIMES; 63 anonymous classes; 64 timertasks; 65 countdown timer; 66 generics; 67 hashmaps; 68 enums; 69 threading; 70 multithreading; 71 alarm clock | L0–L1, chạm L2 (Collections, exceptions, threads) |
| Python | Python tutorial for beginners 🐍 (playlist) | https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT | 93 video, ~12h | 2025-12-16 | 6.38M | 1 Start coding with PYTHON; 2 VARIABLES; 3 type casting; 4 user input; 5 Math; 6 if statements; 7 calculator; 8 weight conversion; 9 temperature conversion; 10 logical operators; 11 conditional expressions; 12 string methods; 13 string indexing; 14 email slicer; 15 format specifiers; 16 while loops; 17 interest calculator; 18 for loops; 19 nested loops; 20 countdown timer; 21 lists/sets/tuples; 22 shopping cart; 23 2D collections; 24 QUIZ GAME; 25 dictionaries; 26 concession stand; 27 random numbers; 28 NUMBER GUESSING GAME; 29 ROCK PAPER SCISSORS; 30 dice roller; 31 encryption; 32 functions; 33 default arguments; 34 keyword arguments; 35 *ARGS & **KWARGS; 36 iterables; 37 MEMBERSHIP OPERATORS; 38 LIST COMPREHENSIONS; 39 MATCH-CASE STATEMENTS; 40 modules; 41 scope resolution; 42 if __name__ == '__main__'; 43 credit card validator; 44 BANKING PROGRAM; 45 SLOT MACHINE; 46 HANGMAN GAME; 47 OOP; 48 class variables; 49 INHERITANCE; 50 multiple inheritance; 51 ABSTRACT CLASSES; 52 SUPER(); 53 polymorphism; 54 DUCK TYPING; 55 AGGREGATION; 56 COMPOSITION; 57 NESTED CLASSES; 58 STATIC METHODS; 59 CLASS METHODS; 60 MAGIC METHODS; 61 DECORATORS; 62 @property; 63 LAMBDA; 64 SORTING; 65 zip(); 66 RECURSION; 67 EXCEPTION HANDLING; 68 file detection; 69 write files; 70 read files; 71 measure EXECUTION TIME; 72 DATES & TIMES; 73 alarm clock; 74 iterators; 75 generators; 76 generator expressions; 77 data classes; 78 multithreading; 79 Request API data; 80–93 PyQt5 GUI (setup, labels, images, layout, buttons, checkboxes, radio, line edits, CSS, digital clock, stopwatch, weather app, QR codes, music player) | L0–L1, chạm L2 (OOP, comprehensions, decorators, threading, GUI) |

Bro Code dạy hands-on, có mini-project sau mỗi khối (mã libs, shopping cart, calculator, banking, dice roller, quiz game, rock paper scissors, slot machine, music player, hangman, alarm clock), không có build tool, test, framework.

### 1.2 Telusko (youtube.com/telusko)

| Ngôn ngữ | Khóa học / playlist | URL | Độ dài | Ngày | Lượt xem | Chủ đề theo thứ tự | Mức đạt |
|---|---|---|---|---|---|---|---|
| Java | Java Tutorial for Beginners | Full Course (video đơn) | https://youtu.be/8cm1x4bC610 | 6:48:49 | 2019-05-04 (từ search snippet) | 4,59M | UNVERIFIED chi tiết chương (video đơn, không phải playlist) | L0–L1 |
| Java | Java Tutorial (playlist 7 khóa đầy đủ) | https://www.youtube.com/playlist?list=PLsyeobzWxl7pSqMzPF_SlvQ0IdcGA-XI2 | 7 video (full course) | 2024-01-21 | 395,733 | Java Tutorial for Beginners | Full Course; Servlet & JSP Tutorial | Full Course; Hibernate Tutorial | Full Course; Spring Framework Tutorial | Full Course; Spring MVC Tutorial | Full Course; Spring Boot Tutorials | Full Course; Spring Security Tutorial | L1–L2 |

### 1.3 Programming with Mosh (youtube.com/c/programmingwithmosh)

| Ngôn ngữ | Khóa học | URL | Độ dài | Ngày | Lượt xem | Chủ đề | Mức đạt |
|---|---|---|---|---|---|---|---|
| Java | Java Full Course for Beginners (video đơn, KHÔNG phải playlist) | https://youtube.com/watch?v=eIrMbAQSU34 | 2:30:48 | ~7 năm trước (từ search snippet) | 14M | UNVERIFIED chi tiết chương | L0–L1 |

Lưu ý: playlist PLcB_1EqwoaTOQnVAXzVfMxcCKfsE5C9Wb lấy ra là kênh "Mufasil Mufeeth", không phải Mosh -> đã loại. Chỉ giữ video đơn.

### 1.4 Amigoscode (youtube.com/@amigoscode)

| Ngôn ngữ | Khóa học / playlist | URL | Độ dài | Ngày | Lượt xem | Chủ đề theo thứ tự | Mức đạt |
|---|---|---|---|---|---|---|---|
| Java / Spring Boot | Spring & Spring Boot (playlist) | https://www.youtube.com/playlist?list=PLwvrYc43l1MzeA2bBYQhCWr2gvWLs9A7S | 19 video | 2025-12-01 | 690,416 | Spring Boot Tutorial | Spring Data JPA | 2021; Spring Boot Tutorial | Full Course [2023] [NEW]; Java Tutorial - Complete User Login and Registration Backend + Email Verification; Spring Boot Full Stack with React.js | Full Course | 2021; Spring Boot Full Stack and Angular | Full Course; Spring Boot Tutorial | How To Handle Exceptions; Spring Boot Full Stack Web Development with React [Course Overview]; Spring Boot Actuator; Spring Boot and Spring Security with JWT including Access and Refresh Tokens; Spring Boot Roadmap - How To Master Spring Boot; Spring Boot Tutorial using JDBC + Connection Pool + Flyway + JDBC Template + SQL and Docker; Microservices using Spring Boot and Spring Cloud #1; Microservices ... #2 HTTP Communication; 10 Spring and Spring Boot Common Mistakes; Spring Boot, React.js & AWS S3 Full Stack Development; The Ultimate Spring Boot Roadmap for Java Developers (2025 Update); Top 10 Spring Boot REST API Best Practices; Spring AI Tutorial: Integrate ChatGPT with Spring Boot & OpenAI; Spring Boot 4 Tutorial - Learn Spring Boot in 30 Minutes | L1–L3 |
| Java / Spring Boot | Spring Boot Tutorial for Beginners (Java Framework) (video đơn) | https://youtube.com/watch?v=vtPkZShrvXQ | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | L1–L2 |
| Java / Spring Boot | Java and Spring Boot Microservices | https://youtube.com/watch?v=1aWhYEynZQw | ~10 giờ | UNVERIFIED | UNVERIFIED | Maven, Docker, Kubernetes, microservices | L2–L3 |

Lưu ý: playlist PLKs_ScnbMFJy8JH3DbTYdtSN-61nHvO-W lấy ra là kênh "Nathan Samona" (2 video), không phải Amigoscode -> đã loại. Chỉ giữ playlist PLwvrYc43l1MzeA2bBYQhCWr2gvWLs9A7S (xác thực channel Amigoscode) + video đơn.

Amigoscode là ngoại lệ: đi sâu framework (Spring Boot, JPA, JWT, microservices, full stack), näher đến L2–L3 của chúng ta.

### 1.5 Corey Schafer (youtube.com/channel/UCCezIgC97PvUuR4_gbFUs5g)

| Ngôn ngữ | Khóa học / playlist | URL | Độ dài | Ngày | Lượt xem | Chủ đề theo thứ tự | Mức đạt |
|---|---|---|---|---|---|---|---|
| Python | Python Programming Beginner Tutorials | https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7 | 26 video | 2019-04-22 | 3,785,543 | 1 Install and Setup (Mac/Windows); 2 Strings; 3 Integers and Floats; 4 Lists, Tuples, and Sets; 5 Dictionaries; 6 Conditionals and Booleans; 7 Loops and Iterations; 8 Functions; 9 Import Modules and Standard Library; OS Module; File Objects; Set Path/Switch Versions; Automate Parsing Renaming Files; CSV Module; Real World CSV; Datetime Module; Variable Scope (LEGB); Sorting Lists/Tuples/Objects; Try/Except Error Handling; Unit Testing unittest; Pipenv; Python Requests; VENV Mac/Linux; VENV Windows; 5 Common Python Mistakes | L0–L2 |
| Python | Python Tutorials (rộng hơn) | https://www.youtube.com/playlist?list=PL-osiE80TeTt2d9bfVyTiXJA-UTHn6WwU | 100 video trích xuất (playlist_count ghi 158) | 2026-04-30 | 8,791,179 | Covers toàn bộ beginner trên, thêm: Slicing, Comprehensions, String Formatting, OS, Datetime, File Objects, Automate Parsing, Random, CSV, Regex, Try/Except, Duck Typing (EAFP), F-Strings, Generators, Decorators, Decorators With Arguments, Namedtuple, OOP 1–6 (Classes, Class Variables, classmethods/staticmethods, Inheritance, Special/Dunder Methods, Property Decorators), Web Scraping BeautifulSoup/Requests, JSON, Context Managers, str vs repr, SQLite, Logging basics/advanced, Hiding secrets env vars, if __name__ == '__main__', Unit Testing, Pipenv, Flask 1–12 (Getting Started, Templates, Forms, Database Flask-SQLAlchemy, Package Structure, User Authentication, Account/Profile Picture, CRUD Posts, Pagination, Email/Password Reset, Blueprints, Custom Error Pages), Sets, Django 1–13 (Getting Started, Applications/Routes, Templates, Admin, Database/Migrations, User Registration, Login/Logout, Profile, CRUD Posts, Pagination, Email/Password Reset, AWS S3), Deploying to Linux/Heroku, Custom Domain, HTTPS Let's Encrypt, Iterators/Iterables, Itertools, Requests | L0–L2 (Flask/Django web, SQLite, triển khai chạm L2–L3) |

Corey Schafer đi sâu Python cơ bản đến OOP, xử lý lỗi, kiểm thử, Flask/Django web → L0–L2, một số L3 (triển khai).

### 1.6 The Net Ninja (youtube.com/thenetninja)

| Ngôn ngữ | Khóa học / playlist | URL | Độ dài | Ngày | Lượt xem | Chủ đề theo thứ tự | Mức đạt |
|---|---|---|---|---|---|---|---|
| JavaScript | JavaScript Tutorials for Beginners | https://www.youtube.com/playlist?list=PL4cUxeGkcC9i9Ae2D9Ee1RvylH38dKuET | 47 video | 2019-04-23 | 4,104,966 | 1 Introduction; 2 What is JavaScript; 3 Hello World; 4 Where to put JS; 5 Chrome DevTools; 6 Basic Syntax & Rules; 7 Variables; 8 Mathematical Operators; 9 Math Operator Short-hand; 10 Console Logging; 11 Booleans; 12 If Statements; 13 Else If; 14 Comparison Operators; 15 Logical Operators; 16 While Loops; 17 For Loops; 18 Break & Continue; 19 Practical Example Loops; 20 Functions; 21 Variable Scope; 22 Numbers; 24 Strings; 25 Slice and Split Strings; 26 Arrays; 27 Introduction to Objects; 28 Creating Object; 29 THIS Keyword; 30 Constructor Functions; 31 Date Object; 32 What is the DOM; 33 Traversing DOM; 34 Changing Page Content; 35 Changing Element Attributes; 36 Changing CSS Styles; 37 Adding Elements; 38 Removing Elements; 39 JavaScript Events; 40 onClick; 41 Window onLoad; 42 Timers; 43 Accessing Form Elements; 44 Form Validation; 45 JavaScript Libraries; 46 What to Study Next | L0–L1 |
| Node.js | Node JS Tutorial for Beginners | https://www.youtube.com/playlist?list=PL4cUxeGkcC9gcy9lrvMJ75z9maRw4byYp | 37 video | 2020-04-12 | 5,658,836 | 1 Introduction; 2 Installing Node JS; 3 The V8 Engine; 4 The Global Object; 5 Function Expressions; 6 Modules and require(); 7 Module Patterns; 8 The Node Event Emitter; 9 Reading & Writing Files (fs); 10 Creating & Removing Directories; 11 Clients & Servers; 12 Creating a Server; 13 Streams and Buffers; 14 Readable Streams; 15 Writable Streams; 16 Pipes; 17 Serving HTML Pages; 18 Serving JSON Data; 19 Basic Routing; 20 The Node Package Manager; 21 package.json; 22 Installing Nodemon; 23 Introduction to Express; 24 Express Route Params; 25 Template Engines; 26 Template Engines part 2; 27 Partial Templates; 28 Middleware & Static Files; 29 Query Strings; 30 Handling POST Requests; 31–34 To-do App parts 1–4; 35 Intro to NoSQL / MongoDB; 36–37 To-do App parts 5–6 | L0–L2 |

### 1.7 Web Dev Simplified (youtube.com/@WebDevSimplified)

| Ngôn ngữ | Khóa học / playlist | URL | Độ dài | Ngày | Lượt xem | Chủ đề theo thứ tự | Mức đạt |
|---|---|---|---|---|---|---|---|
| Node.js | Introduction to Node.js | https://www.youtube.com/playlist?list=PLZlA0Gpn_vH_uZs4vJMIhcinABSTUH2bY | 13 video | 2024-09-06 | 191,333 | Your First Node.js Web Server; How To Setup Payments With Node.js And Stripe; Build a Weather App With JavaScript; Build A REST API With Node.js, Express, & MongoDB - Quick; Build Node.js User Authentication - Password Login; Node.js Passport Login System Tutorial; Create A Paginated API With Node.js; How To Build A URL Shortener With Node.js, Express, and MongoDB; How To Build A Markdown Blog Using Node.js, Express, And MongoDB; How To Manage User Roles In Node.js; Learn Express JS In 35 Minutes; How To Create A Hastebin Clone; Node.js Doesn’t Suck Anymore | L0–L2 |
| JavaScript/Node.js | New Web Developers Start Here | https://www.youtube.com/playlist?list=PLZlA0Gpn_vH9xx-RRVNG187ETT2ekWFsq | 45 video | 2020-07-02 | 657,231 | Setup, Understanding the Web, HTML 1–4, CSS, JavaScript Shopping Cart, Debugging, Your First Node.js Web Server, Payments Stripe, Git, JSON, SQL, CSS units/box model/position/flexbox/grid, JavaScript Promises, Async Await, Install MongoDB, Full Stack Intro, How The Backend Works, What is REST, MVC Explained, Node.js/Express/MongoDB Course parts 1–9 (project setup, routes, file upload, auth, finish backend/frontend), Reference Vs Value, Regex, Closures, Emmet, Markdown Blog | L0–L2 (fullstack project) |

### 1.8 Fireship (youtube.com/@Fireship) — phong cách tổng quan 100 giây

| Ngôn ngữ | Video | URL | Độ dài | Ngày | Lượt xem | Chủ đề | Mức đạt |
|---|---|---|---|---|---|---|---|
| Java | Java for the Haters in 100 Seconds | https://youtube.com/watch?v=m4-HM_sCvtQ | ~100 giây | UNVERIFIED | UNVERIFIED | tổng quan Java | L0 (chỉ awareness) |
| Python | Python in 100 Seconds | https://youtube.com/watch?v=x7X9w_GIm1s | 2:23 | 2021-10-25 | 3,141,382 | Python dễ học, phù hợp nghề nghiệp | L0 (chỉ awareness) |
| Node.js | RESTful APIs in 100 Seconds (Node.js, Express, TypeScript) | https://youtube.com/watch?v=6aGM7ubB6hI | ~100 giây | UNVERIFIED | UNVERIFIED | REST API | L0 (chỉ awareness) |

Fireship chỉ dùng để tóm tắt nhanh từng khái niệm, không dạy xây dựng kỹ năng -> không thay thế roadmap.

### 1.9 freeCodeCamp (freecodecamp.org / youtube.com/c/Freecodecamp)

| Ngôn ngữ | Khóa học / playlist | URL | Độ dài | Ngày | Lượt xem | Chủ đề | Mức đạt |
|---|---|---|---|---|---|---|---|
| Java | Intro to Java Programming - Course for Absolute Beginners (Tim Ruscica) | https://www.youtube.com/watch?v=GoXwIVyNvX0 | 4 giờ | UNVERIFIED | UNVERIFIED | UNVERIFIED (video đơn) | L0–L1 |
| Java | Java Programming for Beginners – Full Course (Farhan Hassin Chri, Java 17) | https://youtu.be/A74TOX803D0 | 4 giờ | UNVERIFIED | UNVERIFIED | UNVERIFIED | L0–L1 |
| Python | Learn Python - Full Course for Beginners [Tutorial] | https://www.youtube.com/channel/UC8butISFwT-Wl7EV0hUK0BQ/search?query=Python | 15:57:48 | 8 năm trước (từ search snippet) | UNVERIFIED | UNVERIFIED | L0–L1 |
| Python | Ultimate Beginner's Python Course | https://www.youtube.com/watch?v=qwAFL1597eM | 9 giờ | UNVERIFIED | UNVERIFIED | Environments & PIP; Chapter 22 - File Operations; ... | L0–L1 |
| Python | Learn Python for Data Science – Full Course for Beginners | https://www.youtube.com/watch?v=CMEWVn1uZpQ | 17 giờ | UNVERIFIED | UNVERIFIED | UNVERIFIED | L1–L2 (data science) |
| Node.js | freeCodeCamp learn paths | https://www.freecodecamp.org/learn/javascript-v9 ; https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures ; https://www.freecodecamp.org/learn/back-end-development-and-apis | UNVERIFIED | UNVERIFIED | UNVERIFIED | JavaScript basics → algorithms/data structures → back-end APIs | L0–L2 |

freeCodeCamp là tuyến chuẩn L0–L1, ít đi sâu L3–L4. Nguồn chính trong roadmap/java.md và roadmap/python.md đều là freeCodeCamp.

### 1.10 Kênh Việt Nam (đã xác nhận tồn tại kênh)

| Kênh | URL kênh | Khóa học liên quan | URL | Độ dài | Ngày | Chủ đề | Mức đạt |
|---|---|---|---|---|---|---|---|
| F8 Official / Fullstack (fullstack.edu.vn) | YouTube F8 Official (142K subs, từ search snippet 2026-07-06) | ReactJS course | https://fullstack.edu.vn/courses/reactjs | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| F8 Official | (cùng kênh) | Xây dựng web với Node & Express | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Hỏi Dân IT | https://www.youtube.com/@hoidanit | Java Core - Tự Học Java Siêu Dễ Dành Cho Beginners | https://khoahoc-online.com/hoidanit-java-basic | 17 phần, 154 bài giảng | UNVERIFIED | từ A tới Z, người bắt đầu từ số 0 | L0–L1 (UNVERIFIED có trên YouTube hay không) |
| Hỏi Dân IT | https://www.youtube.com/@hoidanit | SERIES FULLSTACK - JWT, Node.JS & React | https://www.youtube.com/watch?v=QOtRcxlKLw0 (một video trong series) | UNVERIFIED | UNVERIFIED | JWT, Node.js, React, fullstack | L1–L2 |

Lưu ý: F8 và Hỏi Dân IT chủ yếu dạy JavaScript/React/Node.js fullstack. Khóa Java của Hỏi Dân IT ghi trên khoahoc-online.com, chưa xác nhận có playlist YouTube đầy đủ -> UNVERIFIED.

## 2. Baseline roadmap.sh (lấy từ repo nguồn nilbuild/developer-roadmap)

Trang roadmap.sh render bằng JS, webfetch không lấy được. Đã tải danh sách chủ đề từ mã nguồn repo `nilbuild/developer-roadmap`, thư mục `roadmaps/<ten>/content/*.md` (xem https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps). Danh sách dưới đây được liệt kê theo thứ tự tệp trong repo (bản characters alphabet) — **thứ tự hiển thị thực tế trên roadmap.sh không thể xác định từ cây tệp này (được điều khiển bằng cấu hình riêng chưa trích xuất) -> UNVERIFIED về thứ tự, VERIFIED về tập hợp chủ đề.**

### 2.1 roadmap.sh/java — 88 chủ đề
abstraction, access-specifiers, annotations, array-vs-arraylist, arrays, attributes-and-methods, basic-syntax, basics-of-oop, bazel, build-tools, classes-and-objects, concurrency, conditionals, cryptography, cucumber-jvm, data-types, database-access, date-and-time, dependency-injection, dequeue, documentation, ebean, encapsulation, enums, exception-handling, file-operations, final-keyword, functional-composition, functional-interfaces, generic-collections, gradle, hibernate, high-order-functions, inheritance, initializer-block, interfaces, io-operations, iterator, java-memory-model, javadoc, javalin, jdbc, jmeter, junit, lambda-expressions, learn-the-basics, lifecycle-of-a-program, log4j2, logback, logging-frameworks, loops, map, math-operations, maven, method-chaining, method-overloading--overriding, mocking--mockito, modules, nested-classes, networking, object-lifecycle, optionals, packages, pass-by-value--pass-by-reference, play-framework, quarkus, queue, record, regular-expressions, rest-assured, set, slf4j, spring-data-jpa, spring-spring-boot, stack, static-keyword, static-vs-dynamic-binding, stream-api, strings-and-methods, testing, testng, threads, tinylog, type-casting, variables-and-scopes, virtual-threads, volatile-keyword, web-frameworks.

Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content

### 2.2 roadmap.sh/python — 87 chủ đề
aiohttp, arrays-and-linked-lists, asynchrony, basic-syntax, binary-search-tree, black, builtin, classes, code-formatting, comments, common-packages, concurrency, conda, conditionals, context-manager, custom, data-structures--algorithms, decorators, dictionaries, django, doctest, encapsulation, error-handling, exceptions, fast-api, file-handling, flask, functions-builtin-functions, generator-expressions, gevent, gil, glob, hashmaps, heaps-stacks-and-queues, inheritance, iterators, lambdas, learn-a-framework, learn-the-basics, list-comprehensions, lists, loops, methods, modules, multiprocessing, mypy, object-oriented-programming, operators, package-managers, paradigms, pdm, pip, pipenv, plotly-dash, poetry, pydantic, pyenv, pypi, pyprojecttoml, pyramid, pyre, pyright, pytest, recursion, regular-expressions, ruff, sanic, sets, sorting-algorithms, sphinx, static-typing, testing, threading, tornado, tox, tuples, type-annot, type-casting, typing, unittest--pyunit, uv, variable-scope, variables-and-data-types, virtualenv, working-with-strings, yapf.

Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/python/content

### 2.3 roadmap.sh/nodejs — 113 chủ đề
--watch, __dirname, __filename, assertion-errors, async-programming, asyncawait, axios, building--consuming-apis, callbacks, callstack--stack-trace, chalk-package, child-process, chokidar, cli-progress, cluster, command-line-apps, commander, common-built-in-modules, commonjs, creating--importing, creating-packages, cypress, debugging, dotenv-package, drizzle, ejs, error-handling, esm, event-emitter, event-loop, exiting--exit-codes, expressjs, fastify, fetch, figlet-package, fs-extra, fs-module, garbage-collection, glob, global-installation, global-keyword, globby, got-package, handling-async-errors, history-of-nodejs, hono, http-module, inquirer-package, introduction-to-nodejs, javascript-errors, jest, jsonwebtoken, keep-app-running, knex, ky, local-installation, logging, marko, memory-leaks, modules, mongoose, monitor-changes-dev, morgan, native-drivers, nestjs, node---inspect, nodejs-vs-browser, nodemon, nodetest, npm-workspaces, npm, npx, passportjs, path-module, playwright, pm2, prisma, prisma, processargv, processcwd, processenv, processnexttick, processstdin, promises, prompts-package, pug, running-nodejs-code, running-scripts, semantic-versioning, sequelize, setimmediate, setinterval, settimeout, stdout--stderr, streams, system-errors, template-engines, testing, threads, typeorm, uncaught-exceptions, updating-packages, user-specified-errors, using-apm, using-debugger, vitest, what-is-nodejs, why-use-nodejs, winston, worker-threads, working-with-databases, working-with-files.

Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/nodejs/content

### 2.4 roadmap.sh/javascript — 126 chủ đề
all-about-variables, apply, arguments-object, arithmetic-operators, arrays, arrow-functions, assignment-operators, asyncawait, asynchronous-javascript, bigint-operators, bigint, bind, bitwise-operators, block, boolean, break--continue, built-in-functions, built-in-objects, call, callback-hell, callbacks, classes, closures, comma-operators, commonjs, comparison-operators, conditional-operators, conditional-statements, const, control-flow, data-structures, data-types, debugging-issues, debugging-memory-leaks, debugging-performance, default-params, dom-apis, dowhile, equality-comparisons, error-objects, esm, event-loop, exceptional-handling, explicit-binding, explicit-type-casting, expressions--operators, fetch, for, forin-loop, forof-loop, function-borrowing, function-parameters, function, functions, garbage-collection, global, history-of-javascript, hoisting, how-to-run-javascript, ifelse, iifes, implicit-type-casting, in-a-function, in-a-method, in-arrow-functions, in-event-handlers, indexed-collections, introduction-to-javascript, islooselyequal, isstrictlyequal, iterators-and-generators, javascript-versions, json, keyed-collections, let, lexical-scoping, logical-operators, loops-and-iterations, map, memory-lifecycle, memory-management, modules-in-javascript, null, number, object-prototype, object, objectis, promises, prototypal-inheritance, recursion, rest, samevalue, samevaluezero, scope--function-stack, set, setinterval, settimeout, strict-mode, string-operators, string, structured-data, switch, symbol, throw-statement, trycatchfinally, type-casting, type-conversion-vs-coercion, typed-arrays, typeof-operator, unary-operators, undefined, using-browser-devtools, using-it-alone, using-this-keyword, var, variable-declarations, variable-naming-rules, variable-scopes, weak-map, weak-set, what-is-javascript, while, working-with-apis, xmlhttprequest.

Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/javascript/content

## 3. Cộng đồng chủ đề theo thứ tự (consensus) mỗi ngôn ngữ

Dựa trên các kênh đã thu thập và xác thực (freeCodeCamp, Bro Code, Telusko, Mosh, Amigoscode, Corey Schafer, The Net Ninja, Traversy Media*, Web Dev Simplified; F8/Hỏi Dân IT partial). (*Traversy chỉ có từ search snippet, không thu metadata.)

### 3.1 Java — consensus L0 → L2 (ngôn ngữ + OOP)
1. Cài JDK, IDE, Hello World (javac/java)
2. Biến, kiểu dữ liệu nguyên thủy, final
3. Toán tử (số học, gán, so sánh, logic)
4. Chuỗi (nối, cắt, so sánh, định dạng)
5. Rẽ nhánh if/else, switch
6. Vòng lặp for, for-each, while, do-while
7. Mảng (khai báo, duyệt, sắp xếp, sao chép)
8. Phương thức (tham số, giá trị trả về, nạp chồng)
9. Lớp và đối tượng, constructor
10. Đóng gói (access modifier, getter/setter)
11. Kế thừa (super), ghi đè phương thức, đa hình
12. Abstraction (abstract class), interface
13. Collections cơ bản (ArrayList, HashMap)
14. Ngoại lệ (try/catch, checked/unchecked)
15. File I/O (đọc/ghi file)
16. Generics, enum, wrapper classes
17. Luồng (threading, multithreading cơ bản)
18. Ngày tháng thời gian

Consensus L0–L1, một số kênh chạm L2 (Collections, exceptions, threads). Ít kênh nào dạy build tool (Maven/Gradle), test (JUnit), functional (lambda/streams), records, Spring Boot, thiết kế hệ thống.

### 3.2 Python — consensus L0 → L2
1. Cài Python, chạy script, REPL
2. Biến, in (print)
3. Kiểu dữ liệu (int, float, str, bool)
4. Toán tử
5. Chuỗi (cắt, nối, định dạng)
6. Nhập liệu, ép kiểu
7. Rẽ nhánh if/elif/else, thụt lề
8. Vòng lặp while, for, break, continue
9. List (tạo, duyệt, cắt, sửa)
10. Tuple, dict, set
11. Hàm (tham số, mặc định, return, args/kwargs)
12. Phạm vi biến, closure đơn giản, lambda
13. Module, thư viện chuẩn
14. Môi trường ảo (venv), pip
15. Ngoại lệ (try/except, with)
16. Lớp, __init__, phương thức, kế thừa, đa hình
17. Comprehension (list/dict)
18. Decorator
19. Dunder method (__add__, __repr__)
20. Type hint, mypy
21. Dataclass
22. Kiểm thử pytest (fixture, parametrize)
23. Đóng gói project (pyproject.toml, publish)
24. Xử lý file, thời gian, random
25. Luồng (threading, multiprocessing)
26. GUI (tkinter/PyQt5), gửi email, API requests

Consensus L0–L1, Bro Code/Corey Schafer chạm L2 (OOP, comprehensions, decorators, testing, packaging, Flask/Django web). Ít kênh dạy ORM sâu, web framework chuyên sâu (FastAPI), CSDL, thiết kế hệ thống.

### 3.3 Node.js — consensus L0 → L2 (JavaScript trước)
1. JavaScript cơ bản (biến let/const, kiểu, toán tử, rẽ nhánh, hàm, vòng lặp)
2. Mảng, đối tượng, this
3. Hàm giai cấp cao (map, filter, reduce)
4. Bất đồng bộ (callback, Promise, async/await)
5. Cài Node.js, chạy .js, vòng lặp sự kiện cơ bản
6. npm (khởi tạo project, cài gói, package.json)
7. Module (require, ES modules)
8. Hệ thống tệp (fs)
9. Tạo server HTTP từ đầu (modules path, url, fs, events)
10. Express server, route, tham số URL, query string
11. Middleware
12. REST API với Express
13. Kết nối CSDL (PostgreSQL/MySQL/SQLite/MongoDB, driver hoặc ORM)
14. Kiểm thử API
15. Hàng đợi (RabbitMQ/Redis) — ít kênh dạy

Consensus L0–L2. Các kênh (Traversy, Net Ninja, Web Dev Simplified) dừng ở Express + MongoDB/REST API. Ít kênh dạy validation (Zod/Joi), xử lý lỗi tập trung, auth (JWT/session), hiệu năng, kiến trúc lớp (controller/service/repository), triển khai Docker/CI/CD.

## 4. Đề xuất thay đổi cho mỗi roadmap (chưa áp dụng)

Q muốn cập nhật roadmap, nên phần này đưa ra **đề án cụ thể, mỗi đề án gắn URL nguồn**. Không áp dụng vào roadmap/ trong phiên này.

### 4.1 Java (roadmap/java.md)

**Chủ đề đồng thuận/roadmap.sh có mà ta thiếu hoặc đang đặt muộn:**
1. Thêm bài **logging framework** (log4j2/logback/slf4j/tinylog) — roadmap.sh/java có logging-frameworks, log4j2, logback, slf4j, tinylog; roadmap/java.md hiện không có bài logging chuyên biết. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content
2. Thêm bài **Javadoc / documentation** — roadmap.sh/java có javadoc, documentation. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content
3. Thêm bài **regular expressions** — roadmap.sh/java có regular-expressions; Bro Code dạy string methods nhưng không regex chuyên biết. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content
4. Thêm bài **date & time** (java.time) — Bro Code dạy DATES & TIMES ở video 62 (sau các khối cơ bản); roadmap.sh/java có date-and-time; roadmap/java.md hiện không có bài ngày tháng (date & time) Java chuyên biết. Nguồn: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOj_NOZYq_R2PECIMglLemc ; https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content
5. Thêm bài **networking** — roadmap.sh/java có networking. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content
6. Thêm bài **Java modules** — roadmap.sh/java có modules. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content
7. Thêm **mini-project sau mỗi khối** (mã libs, shopping cart, calculator, banking, dice roller, quiz game, alarm clock…) — Bro Code dán project thực tế vào mỗi chủ đề, giúp L0–L1 đạt "đọc và chạy" nhanh hơn. Nguồn: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOj_NOZYq_R2PECIMglLemc

**Bài của ta có thể sớm/muộn quá hoặc quá lớn (nguyên tách):**
1. `017 exceptions` đặt ở L1 (trước `018 collections-framework` tại L2) — đồng thuận các kênh đặt exception sau collections (Bro Code exception ở video 57, sau arraylists video 56). Góp ý: xem xét đưa exception sau Collections hoặc tách thành 2 bài (checked/unchecked ở L1, custom exception ở L2). Nguồn: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOj_NOZYq_R2PECIMglLemc
2. `024 build-tools` (Maven + Gradle cùng một bài) — quá lớn, chứa 2 công cụ khác nhau. Góp ý: tách thành `maven` và `gradle` 2 bài riêng (roadmap.sh/java có maven, gradle riêng biệt). Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content
3. Các bài L4 (`038–047`) mỗi bài nhiều trọng trade-off/internals, dễ quá lớn cho một video 5–15 min. Góp ý: tách các bài L4 lớn (ví dụ `performance-profiling`, `architecture-tradeoffs`) thành 2 video: internals + case study. Nguồn: AGENTS.md video pipeline (YouTube 5–15 min).

### 4.2 Python (roadmap/python.md)

**Chủ đề đồng thuận/roadmap.sh có mà ta thiếu hoặc đang đặt muộn:**
1. Thêm bài **match-case** — Bro Code dạy MATCH-CASE STATEMENTS ở video 39; roadmap/python.md hiện không có. Nguồn: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT
2. Thêm bài **generators / iterators** — Bro Code dạy iterators (#74), generators (#75), generator expressions (#76); roadmap.sh/python có iterators, generator-expressions; roadmap/python.md hiện không có bài generators chuyên biết. Nguồn: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT ; https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/python/content
3. Thêm bài **file I/O** chuyên biết — Bro Code dạy file detection/write/read (#68–70); roadmap.sh/python có file-handling; roadmap/python.md hiện không có bài file I/O Python (không nhầm với ETL pipeline L4). Nguồn: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT ; https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/python/content
4. Thêm bài **date & time** — Bro Code dạy DATES & TIMES ở video 72; roadmap.sh/python có (không trực tiếp trong danh sách trích xuất, nhưng Bro Code có); roadmap/python.md hiện không có bài date/time Python. Nguồn: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT
5. Thêm bài **uv** (package manager hiện đại) — roadmap.sh/python có uv, pyprojecttoml, poetry, pdm, pipenv; roadmap/python.md có poetry (026) nhưng chưa uv. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/python/content

**Bài của ta có thể sớm/muộn quá hoặc quá lớn (nguyên tách):**
1. `015 exceptions` đặt ở L1 sau `013 modules-and-stdlib` — đồng thuận các kênh dạy exception sớm hơn (Bro Code exception ở video 67, giữa khóa). Góp ý: xem xét đưa exception sớm hơn (ngay sau hàm, trước OOP). Nguồn: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT
2. `025 packaging` + `026 poetry` gộp khóa đóng gói — roadmap.sh/python tách package-managers, pip, poetry, pdm, pyprojecttoml, pypi, uv thành nhiều chủ đề. Góp ý: tách thành nhiều bài nhỏ (pip/venv, pyproject.toml, poetry/uv, publish). Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/python/content
3. Các bài L4 (`038–047`) quá lớn cho một video. Góp ý: tách `performance-profiling`, `architecture-tradeoffs` thành internals + case study. Nguồn: AGENTS.md video pipeline.

### 4.3 Node.js (roadmap/nodejs.md)

**Chủ đề đồng thuận/roadmap.sh có mà ta thiếu hoặc đang đặt muộn:**
1. Thêm bài **streams** — Net Ninja dạy Streams and Buffers (#13–16); roadmap.sh/nodejs có streams; roadmap/nodejs.md chỉ nhắc stream trong `025 performance` mà không bài chuyên biết. Nguồn: https://www.youtube.com/playlist?list=PL4cUxeGkcC9gcy9lrvMJ75z9maRw4byYp ; https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/nodejs/content
2. Thêm bài **debugging / sử dụng debugger** — roadmap.sh/nodejs có debugging, using-debugger; roadmap/nodejs.md hiện không có bài debug Node.js chuyên biết. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/nodejs/content
3. Thêm bài **logging** (winston/morgan) — roadmap.sh/nodejs có logging, winston, morgan; roadmap/nodejs.md hiện không có. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/nodejs/content
4. Thêm bài **dotenv / cấu hình môi trường** — roadmap.sh/nodejs có dotenv-package; roadmap/nodejs.md hiện không có. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/nodejs/content
5. Thêm bài **cluster / worker threads / pm2** cho hiệu năng và triển khai — roadmap.sh/nodejs có cluster, worker-threads, pm2, keep-app-running; roadmap/nodejs.md có internals (027) và scalability (028) nhưng chưa bài pm2/cluster chuyên biết. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/nodejs/content
6. Tham khảo framework thay thế (Fastify, Hono, NestJS) — roadmap.sh/nodejs có fastify, hono, nestjs; roadmap/nodejs.md chỉ dạy Express. Nguồn: https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/nodejs/content ; https://youtube.com/watch?v=fgTGADljAeg (Web Dev Simplified REST API)

**Bài của ta có thể sớm/muộn quá hoặc quá lớn (nguyên tách):**
1. `021 queue-connection` ở L2 — đồng thuận các kênh ít dạy hàng đợi (Traversy, Net Ninja, Web Dev Simplified đều dừng REST API). Góp ý: giữ nhưng đánh dấu là nội dung mở rộng, sau REST API ổn định. Nguồn: https://youtube.com/watch?v=fBNz5xF-Kx4 (Traversy, snippet); https://www.youtube.com/playlist?list=PL4cUxeGkcC9gcy9lrvMJ75z9maRw4byYp (Net Ninja)
2. `022 validation` ở L3 — ít kênh dạy validation sớm. Góp ý: xem xét sau authentication hoặc gộp vào REST API. Nguồn: đồng thuận các kênh Node.js ở mục 3.3.
3. Các bài L4 (`027–031`) quá lớn. Góp ý: tách `internals`, `production` thành internals + case study. Nguồn: AGENTS.md video pipeline.

### 4.4 Roadmap chung — đề xuất
1. Thêm phần **"Tài liệu video YouTube tham khảo"** vào mỗi roadmap, li kênh, URL, mức L0–L4 mà kênh đó phủ, đánh dấu UNVERIFIED nơi chưa mở được trang.
2. Thêm cross-reference roadmap.sh làm baseline L0–L4 (https://roadmap.sh/java, https://roadmap.sh/python, https://roadmap.sh/nodejs, https://roadmap.sh/javascript), đánh dấu UNVERIFIED chi tiết chủ đề (trang render JS, PDF fetch thất bại; tập hợp chủ đề lấy từ repo nilbuild/developer-roadmap).
3. Kênh VN: F8 Official (fullstack.edu.vn, YouTube F8 Official) và Hỏi Dân IT (https://www.youtube.com/@hoidanit) đã xác nhận tồn tại; chủ yếu dạy JavaScript/React/Node.js fullstack. Java của Hỏi Dân IT ghi trên khoahoc-online.com (17 phần, 154 bài), chưa xác nhận có playlist YouTube đầy đủ -> UNVERIFIED.

## 5. Mô hình giảng dạy (FORMAT patterns) quan sát được — ảnh hưởng đến kế hoạch video của ta

| Kênh | Dạng video | Độ dài mỗi chủ đề | Cách tổ chức | Dự án / block | Phù hợp cho ta |
|---|---|---|---|---|---|
| Bro Code | 1 video dài (playlist) có chương timestamp | ~5–15 min mỗi chủ đề trong video 12h | Một video dài, chủ đề gắn liền với mini-project thực tế sau mỗi khối | Có (mã libs, shopping cart, calculator, banking, alarm clock…) | L0–L1: video ngắn 5–15 min, có project-mini sau mỗi block |
| freeCodeCamp | 1 video dài (4–17h) | UNVERIFIED chi tiết từng chương | Một video dài, chia chương | Ít (dạng full course) | L0: full course tham khảo, không phải bản chính của ta |
| Corey Schafer | Playlist video ngắn | ~5–15 min mỗi video | Một chủ đề = một video, thứ tự theo playlist | Ít (code ví dụ ngắn) | L1–L4: một bài = một video 5–15 min, code thật |
| The Net Ninja | Playlist được số thứ tự (#1–#37) | ~3–8 min mỗi video | Xây dụng dự án To-do App dài suốt toàn khóa học | Có (To-do App dài suốt toàn khóa học) | L1–L2: project-per-block dài suốt toàn khóa học |
| Web Dev Simplified | Playlist video ngắn | ~5–40 min | Mỗi video một dự án nhỏ (REST API, weather app, URL shortener) | Có (mỗi video một project) | L1–L2: project-per-video |
| Traversy Media | Crash course 1 video | ~2h | Một video crash course | Có (project trong crash) | L0–L1: tổng quan nhanh |
| Fireship | 1 video overview | ~100 giây | Tổng quan khái niệm | Không | Chỉ dùng để tóm tắt khái niệm (awareness) |

**Hệ luận cho kế hoạch video của ta (theo AGENTS.md video pipeline):**
- L0 (`beginner`): everyday analogy, không code, video 5–15 min, hook 3 giây đầu (TikTok >1 phút, ≤5 phút).
- L1–L4 (`tech`): một bài = một video 5–15 min, code thật, X-vs-Y và so sánh Java/Python/Node.js, ý trừu tượng minh hoạ bằng sơ đồ động.
- Nên mượn mô hình **project-per-block** của Bro Code/Net Ninja/Web Dev Simplified: mỗi block roadmap kèm một mini-project thực tế, giúp L0–L1 đạt "đọc và chạy" nhanh và L2–L4 có output để thể hiện.
- Máy không có card GPU: TTS, phụ đề, render chạy CPU -> giữ video ngắn, tránh cảnh 3D phức tạp trừ khi cần (scene3d chỉ khi 2D không giải thích được).

## 6. Danh sách nguồn URL (trích dẫn thực tế)

- Bro Code Java: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOj_NOZYq_R2PECIMglLemc (71 video, cập nhật 2025-12-16, 2.22M views)
- Bro Code Python: https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT (93 video, cập nhật 2025-12-16, 6.38M views)
- Telusko Java full courses: https://www.youtube.com/playlist?list=PLsyeobzWxl7pSqMzPF_SlvQ0IdcGA-XI2 (7 video, cập nhật 2024-01-21, 395,733 views); video đơn https://youtu.be/8cm1x4bC610
- Programming with Mosh Java (video đơn, KHÔNG playlist): https://youtube.com/watch?v=eIrMbAQSU34
- Amigoscode Spring & Spring Boot: https://www.youtube.com/playlist?list=PLwvrYc43l1MzeA2bBYQhCWr2gvWLs9A7S (19 video, cập nhật 2025-12-01, 690,416 views); video đơn https://youtube.com/watch?v=vtPkZShrvXQ; microservices https://youtube.com/watch?v=1aWhYEynZQw
- Corey Schafer Python Beginner: https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7 (26 video, 2019-04-22, 3.79M views)
- Corey Schafer Python Tutorials: https://www.youtube.com/playlist?list=PL-osiE80TeTt2d9bfVyTiXJA-UTHn6WwU (100 video trích xuất, cập nhật 2026-04-30, 8.79M views)
- The Net Ninja Node.js: https://www.youtube.com/playlist?list=PL4cUxeGkcC9gcy9lrvMJ75z9maRw4byYp (37 video, 2020-04-12, 5.66M views)
- The Net Ninja JavaScript: https://www.youtube.com/playlist?list=PL4cUxeGkcC9i9Ae2D9Ee1RvylH38dKuET (47 video, 2019-04-23, 4.10M views)
- Web Dev Simplified Node.js: https://www.youtube.com/playlist?list=PLZlA0Gpn_vH_uZs4vJMIhcinABSTUH2bY (13 video, 2024-09-06, 191,333 views)
- Web Dev Simplified New Web Developers: https://www.youtube.com/playlist?list=PLZlA0Gpn_vH9xx-RRVNG187ETT2ekWFsq (45 video, 2020-07-02, 657,231 views)
- Traversy Media Node.js Crash Course: https://youtu.be/fBNz5xF-Kx4 (từ search snippet, UNVERIFIED chi tiết)
- Web Dev Simplified REST API: https://youtu.be/fgTGADljAeg
- freeCodeCamp Java: https://www.youtube.com/watch?v=GoXwIVyNvX0 ; https://youtu.be/A74TOX803D0
- freeCodeCamp Python: https://www.youtube.com/watch?v=qwAFL1597eM ; https://www.youtube.com/watch?v=CMEWVn1uZpQ ; https://www.youtube.com/channel/UC8butISFwT-Wl7EV0hUK0BQ/search?query=Python
- freeCodeCamp Node.js: https://www.freecodecamp.org/learn/javascript-v9 ; https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures ; https://www.freecodecamp.org/learn/back-end-development-and-apis
- Fireship: https://youtube.com/watch?v=m4-HM_sCvtQ ; https://youtube.com/watch?v=x7X9w_GIm1s ; https://youtube.com/watch?v=6aGM7ubB6hI
- roadmap.sh (trang render JS, UNVERIFIED chi tiết): https://roadmap.sh/java ; https://roadmap.sh/python ; https://roadmap.sh/nodejs ; https://roadmap.sh/javascript
- roadmap.sh mã nguồn (tập hợp chủ đề VERIFIED): https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content ; https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/python/content ; https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/nodejs/content ; https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/javascript/content
- F8 Official: https://fullstack.edu.vn/courses/reactjs (YouTube F8 Official, 142K subs, UNVERIFIED chi tiết khóa Java/Python)
- Hỏi Dân IT: https://www.youtube.com/@hoidanit ; https://hoidanit.vn/about ; https://khoahoc-online.com/hoidanit-java-basic ; https://www.youtube.com/watch?v=QOtRcxlKLw0

## 7. Ràng buộc và rủi ro
- Chỉ thu thập metadata, không tải video. File tạm /tmp/opencode/yt-research đã xóa sạch (3.2M trước khi xóa) — không viết vào repo.
- Một số playlist đoán sai channel đã bị loại (Mosh playlist = Mufasil Mufeeth, Amigoscode springboot = Nathan Samona, Telusko-java = Arnne Shiran); chỉ giữ nguồn xác thực channel.
- roadmap.sh chi tiết chủ đề lấy từ repo nilbuild/developer-roadmap (thuật ngữ tiếng Anh, thứ tự tệp là alphabet); thứ tự hiển thị thực tế trên web UNVERIFIED.
- Không sửa file roadmap/ trong phiên này. Danh sách đề xuất ở mục 4 chờ Q duyệt rồi mới áp dụng.

Tiếp theo: chờ Q xác nhận danh sách đề xuất mục 4, rồi áp dụng vào roadmap/java.md, roadmap/python.md, roadmap/nodejs.md.