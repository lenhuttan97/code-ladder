# code-ladder

Dự án tự học lập trình của một người mới, học cùng AI theo lộ trình cá nhân:
học công nghệ từng bậc, rồi ghi lại những gì học được thành bài viết và video.

> **Miễn trừ trách nhiệm**
>
> - Đây là ghi chép học tập cá nhân, không phải giáo trình chính thức hay tài
>   liệu của chuyên gia. Người viết đang học, nên nội dung có thể sai, thiếu
>   hoặc đã cũ.
> - Phần lớn nội dung (bài học, code ví dụ, kịch bản, hình minh họa) được soạn
>   với sự hỗ trợ của AI. Đã cố kiểm tra bằng test và nguồn trích dẫn, nhưng
>   không bảo đảm chính xác tuyệt đối.
> - Lộ trình được sắp theo nhu cầu riêng của người viết, không phải lộ trình
>   chuẩn cho mọi người.
> - Hãy đối chiếu với tài liệu chính thức trước khi dùng cho công việc thật.
>   Người viết không chịu trách nhiệm cho thiệt hại phát sinh từ việc dùng nội
>   dung trong repo này.
> - Tên sách, sản phẩm và thương hiệu được nhắc đến thuộc về chủ sở hữu của
>   chúng; repo chỉ trích dẫn nguồn, không chép nội dung sách.

## Mục đích

1. Học Java, Python, LLM, Node.js (kèm JavaScript), React và React Native,
   cùng framework (Spring, Hibernate, FastAPI, Express), database và queue.
2. Theo dõi tin công nghệ và các repo GitHub đang trending.
3. Làm video để tự hiểu sâu hơn, và chia sẻ cho ai đang học cùng hướng.

Nội dung viết bằng tiếng Việt. Code, tên file và commit message viết bằng
tiếng Anh.

## Các bậc

| Bậc | Tên | Người học làm được |
|---|---|---|
| L0 | Beginner | đọc và chạy chương trình đơn giản |
| L1 | Junior | làm tính năng nhỏ khi có hướng dẫn |
| L2 | Mid | tự làm và tự test một tính năng |
| L3 | Senior | thiết kế hệ thống và review cho người khác |
| L4 | Master | giải thích trade-off, cơ chế bên trong và dạy lại |

## Các track

`java`, `python`, `llm`, `nodejs`, `react`, `react-native`, `database`, `queue`, `dsa`, `git`.

Track `nodejs` gồm cả JavaScript và runtime Node.js. Nên học nó trước `react`.

Track `database` (PostgreSQL, MySQL, SQLite) và `queue` không gắn với ngôn ngữ
nào. Các track ngôn ngữ chỉ có bài kết nối tới database và queue, và ghi bài
của hai track này là bài học trước.

Track `git` (Git và GitHub) cũng độc lập với ngôn ngữ, nên học sớm.

Mỗi nhóm có một track lõi và các track framework riêng (ví dụ `java/core`,
`java/spring`, `java/spring-boot`). Lộ trình chi tiết của từng track nằm trong
`roadmap/<nhóm>/<track>.md`; danh sách track ở `AGENTS.md`.

## Cấu trúc thư mục

```
roadmap/<nhóm>/<track>.md                  lộ trình của từng track
tracks/<nhóm>/<track>/L<n>-<level>/<nnn>-<slug>/  một bài học
  lesson.md                                nguồn gốc duy nhất (copy từ templates/lesson.md)
  code/                                    ví dụ chạy được, kèm test
  quiz.md                                  câu hỏi ôn tập
news/<yyyy>/W<ww>.md                       tin công nghệ và repo trending theo tuần
video-engine/                              package video tự chứa (git riêng, chỉ ở máy): productions/, scenes/, brand/, clips/, voice/
video-engine/productions/                  kịch bản video, asset, project HyperFrames của từng bài
video-engine/scenes/                       cảnh 2D dùng lại (HyperFrames)
video-engine/clips/                        clip Manim/Three.js khi bài cần
video-engine/voice/                        TTS và phụ đề (model không vào git)
tools/                                     script hỗ trợ
templates/                                 file mẫu
docs/specs/                                spec (thiết kế)
docs/plans/                                plan (kế hoạch thực hiện)
```

## Viết một bài học

1. Copy `templates/lesson.md` vào
   `tracks/<nhóm>/<track>/L<n>-<level>/<nnn>-<slug>/lesson.md`.
2. Điền front matter (`track`, `level`, `prereqs`, `sources`) và nội dung.
3. Viết ví dụ trong `code/`, kèm test.
4. Bài chuyển sang `verified` chỉ khi mọi ví dụ chạy được và test đều pass.

Trạng thái bài học: `draft` → `verified` → `scripted` → `recorded` →
`published`.

## Quy trình làm video

```
lesson.md → kịch bản video dài (5–15 phút) và video ngắn (30–60 giây)
          → giọng đọc (TTS) → phụ đề → render HyperFrames → đăng
```

Máy không có GPU rời, nên TTS, phụ đề và render đều chạy trên CPU.

Các bước chi tiết, kèm lệnh: [`docs/video-workflow.md`](docs/video-workflow.md).

## Làm việc với AI agent

Quy tắc chung cho mọi agent nằm trong [`AGENTS.md`](AGENTS.md).
`CLAUDE.md` chỉ import file đó.

- Claude Code là lead, OpenCode là worker.
- Hai agent chạy trong terminal bền vững của `hc` (herdr-core) và nhắn tin
  cho nhau bằng `hc send`.
