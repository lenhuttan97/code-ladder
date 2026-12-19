# Ghi chú repo

Mỗi file tìm hiểu sâu một repo: là gì, cách hoạt động, cài đặt, so sánh, hạn chế,
dùng được gì cho code-ladder, và ý tưởng video. Mẫu: `templates/repo-notes.md`.

Nguồn danh sách: GitHub trending tuần 2026-W50 (`news/2026/W50.md`), cộng thêm các repo
chọn tay ngày 2026-12-14 làm công cụ video (motion, công thức toán, quay terminal) và nguồn
bài giảng (nhóm `learning`). Chỉ đọc README, docs và source, không chạy code của repo. Số sao
là số lúc đọc.

52 repo, 49 có ý tưởng video.

## learning: Nguồn bài giảng (2)

| Repo | Là gì | Video |
|---|---|---|
| [rasbt/LLMs-from-scratch](learning/rasbt__LLMs-from-scratch.md) | Code của sách *Build a Large Language Model (From Scratch)*: tự viết GPT bằng PyTorch từ tokenizer tới finetune. | tech L2: Attention là gì? Tự viết bằng 30 dòng PyTorch |
| [Snailclimb/JavaGuide](learning/Snailclimb__JavaGuide.md) | Bộ tài liệu Java và backend (tiếng Trung) dạng điểm kiến thức + câu phỏng vấn, có phân tích mã nguồn JDK. | tech L3: HashMap bên trong: từ mảng, danh sách tới cây đỏ đen |

## local-llm: Chạy và train LLM trên máy cá nhân (10)

| Repo | Là gì | Video |
|---|---|---|
| [AlexsJones/llmfit](local-llm/AlexsJones__llmfit.md) | llmfit là công cụ terminal giúp bạn tìm ra các mô hình LLM mã mở mà phần cứng của mình có thể chạy thoải mái. | tech L1: Chọn LLM chạy được trên máy của bạn với llmfit |
| [Niko1221/Strata](local-llm/Niko1221__Strata.md) | Strata là ứng dụng chạy AI mạnh mẽ trên máy của riêng bạn: chat, viết code và làm việc với ảnh, hoàn toàn cục bộ. | beginner L1: Chạy AI cục bộ trên máy mình với Strata |
| [PurpleDoubleD/locally-uncensored](local-llm/PurpleDoubleD__locally-uncensored.md) | Locally Uncensored là phòng studio AI cục bộ all-in-one cho desktop: chat, ảnh, video và agent code trong một ứng dụng. | beginner L1: Cài đặt và dùng AI hoàn toàn cục bộ với Locally Uncensored |
| [jesdga95/basalt](local-llm/jesdga95__basalt.md) | Basalt là engine inference LLM cục bộ cho nhiều mô hình lớn (Qwen3.8-Flash-Next, DeepSeek-V4.1-Flash, Qwen4-35B-A3B, Gemma 4 và hơn nữa). | tech L3: Chạy inference LLM trên GPU Blackwell với Basalt |
| [jingyaogong/minimind](local-llm/jingyaogong__minimind.md) | MiniMind là dự án mở nguyên From scratch để đào tạo một mô hình ngôn ngữ siêu nhỏ (~64M tham số) với chi phí rất thấp (khoảng 3 đồng, 2 giờ trên một GPU NVID… | tech L2: Đào tạo mô hình LLM siêu nhỏ từ không với MiniMind |
| [jundot/omlx](local-llm/jundot__omlx.md) | oMLX là engine inference LLM tối ưu cho Mac, có continuous batching và lưu trữ KV phân cấp (tiered KV caching), quản lý trực tiếp từ thanh menu (menu bar). | tech L2: Chạy LLM trên Mac từ thanh menu với oMLX |
| [magnitudedev/magnitude](local-llm/magnitudedev__magnitude.md) | Magnitude là engine inference mã mở trải các mô hình lớn qua GPU, RAM và SSD, cho phép chúng chạy trên Mac và PC hằng ngày. | tech L2: Chạy LLM lớn trên PC bình thường với Magnitude |
| [p-e-w/heretic](local-llm/p-e-w__heretic.md) | Heretic là công cụ chỉnh sửa hành vi mô hình ngôn ngữ mà không cần đào tạo (training-free). | tech L3: Heretic điều chỉnh hành vi LLM mà không cần đào tạo lại |
| [shiyu-coder/Kronos](local-llm/shiyu-coder__Kronos.md) | Kronos là mô hình foundation mã mở đầu tiên dành cho dữ liệu nến tài chính (K-lines), được huấn luyện trên dữ liệu từ hơn 45 sàn giao dịch trên toàn thế giới. | beginner L1: Dự báo giá tài chính bằng mô hình foundation Kronos |
| [unslothai/unsloth](local-llm/unslothai__unsloth.md) | Unsloth là ứng dụng desktop đầu tiên để chạy và huấn luyện mô hình. | tech L2: Huấn luyện và chạy LLM cục bộ với Unsloth |

## agent-skills: Skill và plugin cho coding agent (9)

| Repo | Là gì | Video |
|---|---|---|
| [DietrichGebert/ponytail](agent-skills/DietrichGebert__ponytail.md) | Ponytail là một skill (một prompt kèm bộ lệnh) đặt vào coding agent để agent viết ít code hơn: trước khi viết, nó dừng ở "nấc thang" đầu tiên còn đúng — việc… | tech L2: Vì sao agent viết 335 dòng khi chỉ cần 10? Cách Ponytail bắt agent viết ít lại |
| [RinDig/icm-architect](agent-skills/RinDig__icm-architect.md) | `icm-architect` là một skill dạng `SKILL.md` thiết kế một quy trình, ý tưởng hoặc mớ kiến thức thành "ICM workspace", hoặc chuyển một thư mục/repo/vault có s… | tech L3: Thay multi-agent framework bằng… thư mục: ICM hoạt động thế nào? |
| [anthropics/skills](agent-skills/anthropics__skills.md) | Repo công khai của Anthropic chứa các Agent Skill mẫu và các skill tạo/sửa tài liệu đang chạy trong sản phẩm Claude. | beginner L0: Agent Skill là gì? Một thư mục dạy AI làm đúng việc |
| [cursor/plugins](agent-skills/cursor__plugins.md) | Đây là nơi Cursor công bố **đặc tả plugin** và các plugin chính thức: mỗi plugin là một thư mục độc lập ở gốc repo, có manifest `.cursor-plugin/plugin.json`. | tech L1: Plugin agent: một file manifest biến agent thành công cụ của bạn |
| [google-labs-code/stitch-skills](agent-skills/google-labs-code__stitch-skills.md) | Bộ 16 Agent Skill cho Google Stitch (công cụ sinh thiết kế UI của Google), đóng thành ba plugin: `stitch-design` (6 skill), `stitch-build` (5 skill), `stitch… | tech L2: Từ screen Stitch tới component React: design token không bị lệch thế nào? |
| [mvanhorn/last30days-skill](agent-skills/mvanhorn__last30days-skill.md) | `/last30days` là một agent skill biến phiên chat thành công cụ nghiên cứu: gõ một chủ đề (người, công ty, sản phẩm, "X vs Y"), skill tìm song song trên Reddi… | tech L2: Một agent, 20 nguồn: vì sao không AI nào tìm được hết Reddit, X và TikTok? |
| [obra/superpowers](agent-skills/obra__superpowers.md) | Superpowers là một bộ skill + phương pháp phát triển phần mềm cho coding agent. | tech L2: Vì sao agent viết code nhanh mà vẫn hỏng? Superpowers ép nó làm theo 7 bước |
| [obsidianmd/obsidian-skills](agent-skills/obsidianmd__obsidian-skills.md) | Bộ skill chính thức của Obsidian dạy agent dùng đúng các định dạng mở của Obsidian: Markdown mở rộng (wikilink, embed, callout, properties), Bases (`.base` —… | tech L1: Dạy agent viết đúng Obsidian Markdown, Bases và Canvas |
| [tradermonty/claude-trading-skills](agent-skills/tradermonty__claude-trading-skills.md) | Bộ skill Claude dành cho nhà đầu tư cá nhân ít thời gian: phân tích thị trường, chart kỹ thuật, lịch kinh tế, screener, quản trị rủi ro, nhật ký giao dịch và… | tech L2: Đưa quy trình đầu tư vào agent: skill nhỏ, cổng rủi ro, nhật ký tự động |

## agent-tools: Agent, điều phối agent, context và bộ nhớ (11)

| Repo | Là gì | Video |
|---|---|---|
| [HKUDS/CLI-Anything](agent-tools/HKUDS__CLI-Anything.md) | CLI-Anything: "Làm TẤT CẢ phần mềm trở nên agent-native." Giải pháp một dòng lệnh để làm mọi phần mềm sẵn sàng cho agent (Pi, OpenClaw, nanobot, Cursor, Clau… | tech L2: CLI-Anything: làm mọi phần mềm trở nên agent-native |
| [MervinPraison/PraisonAI](agent-tools/MervinPraison__PraisonAI.md) | PraisonAI là framework agent chạy trên máy mình, kể cả hoàn toàn offline. | tech L2: Agent hỏng vì tầng nào? Năm tầng của PraisonAI |
| [NousResearch/hermes-agent](agent-tools/NousResearch__hermes-agent.md) | Hermes Agent là một coding/general agent mã nguồn mở của Nous Research, tự chạy trên máy hoặc VPS, có "learning loop": tự tạo skill từ kinh nghiệm, tự sửa sk… | tech L3: Một agent, nhiều cửa vào: Hermes Agent hoạt động thế nào? |
| [andrewyng/openworker](agent-tools/andrewyng__openworker.md) | OpenWorker là "AI coworker" của Andrew Ng: một desktop app (macOS/Windows) làm việc trên máy bạn — nghiên cứu, viết, review code, chạy task qua GitHub/Slack/… | tech L3: Cho agent tự chạy mà không phá máy: bốn tầng quản trị của OpenWorker |
| [backnotprop/plannotator](agent-tools/backnotprop__plannotator.md) | Plannotator là bề mặt đánh giá cục bộ, chạy trong trình duyệt, cho agent code AI: Claude Code, Codex, Copilot CLI, Gemini CLI, OpenCode, Kiro, Droid, Amp, De… | beginner L1: Plannotator: cửa sổ đánh giá tập trung cho agent code |
| [hindsightai/hindsight](agent-tools/hindsightai__hindsight.md) | Hindsight™ là hệ thống bộ nhớ agent được xây dựng để tạo agent thông minh hơn học hỏi theo thời gian. | tech L2: Hindsight: hệ thống bộ nhớ agent học hỏi, không chỉ ghi nhớ |
| [jackwener/OpenCLI](agent-tools/jackwener__OpenCLI.md) | OpenCLI là CLI tự động hóa trình duyệt tổng thể cho agent AI và một lựa chọn thay thế cho agent-trình duyệt (Apache-2.0, 170+ adapter trang web tích hợp sẵn). | beginner L1: Tự động hóa trang web thành CLI cho agent AI với OpenCLI |
| [langbot-app/LangBot](agent-tools/langbot-app__LangBot.md) | LangBot đưa AI agent vào chính các app chat mà cộng đồng/đồng nghiệp đang dùng: Discord, Telegram, Slack, LINE, QQ, WeChat, WeCom, Lark, DingTalk; cộng đồng … | tech L2: Một bot, chín app chat: LangBot xử lý khác biệt nền tảng thế nào? |
| [mksglu/context-mode](agent-tools/mksglu__context-mode.md) | Context Mode là plugin local cho coding agent, giữ output của tool **ngoài** context window: agent chạy việc trong một sandbox, output đầy đủ vào index SQLit… | tech L2: Nhét 1 MB log vào agent mà không tốn context: Context Mode làm thế nào? |
| [pingdotgg/t3code](agent-tools/pingdotgg__t3code.md) | T3 Code là khung điều khiển mã nguồn mở cho agent code. | beginner L1: T3 Code: khung điều khiển agent code trên một giao diện |
| [stablyai/orca](agent-tools/stablyai__orca.md) | Orca là một "agent IDE" mã nguồn mở cho desktop (macOS, Windows, Linux) + app mobile (iOS, Android). | tech L2: Hai agent sửa cùng repo: vì sao phải worktree? |

## security: Bảo mật (phòng thủ và tấn công) (7)

| Repo | Là gì | Video |
|---|---|---|
| [BaaRai/ARTEX](security/BaaRai__ARTEX.md) | ARTEX là nền tảng kiểm tra thâm nhập tự chủ (penetration testing), tự host, nhiều agent. | không |
| [BitterSecurity/Decepticon](security/BitterSecurity__Decepticon.md) | Decepticon là agent Red Team tự chủ. | không |
| [Infisical/infisical](security/Infisical__infisical.md) | Infisical là nền tảng bảo mật cơ sở hạ tầng mã opensource: quản lý bí mật, chứng chỉ, khóa, truy cập đặc quyền và truy cập agent AI trong một nền tảng. | beginner L1: Quản lý bí mật và chứng chỉ cho nhóm với Infisical |
| [KeygraphHQ/shannon](security/KeygraphHQ__shannon.md) | Shannon là pentester AI tự chủ cho ứng dụng web và API. | tech L3: Shannon pentester AI tự chủ và nguyên lý 'no exploit, no report' |
| [antoniaci/blackbird](security/antoniaci__blackbird.md) | Blackbird là công cụ OSINT mạnh mẽ kết hợp tìm tên người dùng và email nhanh trên hơn 600 nền tảng với profilينغ AI miễn phí. | không |
| [cloudflare/security-audit-skill](security/cloudflare__security-audit-skill.md) | security-audit-skill là kỹ năng của coding agent biến agent thành kiểm toán viên bảo mật. | beginner L1: Kiểm tra bảo mật codebase bằng AI agent skill của Cloudflare |
| [elementalsouls/Claude-BugHunter](security/elementalsouls__Claude-BugHunter.md) | claude-bughunter là gói kỹ năng drop-in cho hệ thống kỹ năng Claude Code. | tech L3: Cách kỹ năng BugHunter định tuyến chủ đề thử nghiệm cho Claude Code |

## ui-design: UI do AI sinh ra, sơ đồ (3)

| Repo | Là gì | Video |
|---|---|---|
| [VoltAgent/awesome-design-md](ui-design/VoltAgent__awesome-design-md.md) | Awesome DESIGN.md là bộ sưu tập được phân tích của DESIGN.md từ các trang web dành cho developer. | beginner L1: Tạo giao diện nhất quán bằng DESIGN.md và agent AI |
| [thesysdev/openui](ui-design/thesysdev__openui.md) | OpenUI là framework Generative UI full-stack, không lệ thuộc framework, được xây dựng xung quanh một ngôn ngữ gọn gàng, ưu tiên streaming gọi là OpenUI Lang. | tech L2: Giao diện sinh từ AI stream theo OpenUI Lang |
| [tt-a1i/archify](ui-design/tt-a1i__archify.md) | Archify biến bất cứ ý tưởng, câu hỏi hoặc kế hoạch nào bạn muốn hiểu, lên kế hoạch hoặc chia sẻ thành một bản minh họa tương tác (HTML). | tech L2: Vẽ kiến trúc phần mềm tương tác từ mô tả bằng Archify |

## media: Video, motion, công thức toán, FFmpeg, Blender (7)

| Repo | Là gì | Video |
|---|---|---|
| [greensock/GSAP](media/greensock__GSAP.md) | Thư viện animation JS dựa trên timeline; là runtime motion mà HyperFrames đang dùng cho mọi scene 2D. | tech L2: Timeline là gì? Vì sao animation web cần tua được như video |
| [3b1b/manim](media/3b1b__manim.md) | Engine animation Python của 3Blue1Brown cho video toán; công thức LaTeX biến hình từng ký hiệu (có bản cộng đồng ManimCE). | tech L2: Video toán kiểu 3Blue1Brown được làm bằng Python thế nào? |
| [motion-canvas/motion-canvas](media/motion-canvas__motion-canvas.md) | Thư viện TypeScript dùng generator để làm animation giải thích, có editor xem trước, node `Latex` (MathJax) và `Code`. | tech L2: Generator trong JavaScript làm được cả… video |
| [charmbracelet/vhs](media/charmbracelet__vhs.md) | Quay terminal bằng file kịch bản `.tape`, xuất MP4/WebM/GIF, chạy code thật lúc render. | tech L1: Quay terminal bằng code: demo không bao giờ gõ sai |
| [arjun988/blender-skills](media/arjun988__blender-skills.md) | Blender Skills là gói 95 kỹ năng chuyên biệt dành cho nghệ sĩ Blender, biến Cursor, Claude Code, Kiro và Codex thành nhóm kỹ thuật mỹ thuật cao cấp — không p… | beginner L1: Tạo asset 3D trong Blender bằng agent qua Blender Skills |
| [kajisho5/ffmpeg-skill](media/kajisho5__ffmpeg-skill.md) | ffmpeg-skill là kỹ năng agent (Agent Skills) cho Claude Code, Cursor, Codex và mọi khách MCP đọc `SKILL.md`: "Cho agent code của bạn một trình biên tập video… | beginner L1: Cho agent code một trình biên tập video cục bộ với ffmpeg-skill |
| [lemomo-ai/lemo-opuscar](media/lemomo-ai__lemo-opuscar.md) | Lemo-Opuscar là kỹ năng để agent lập trình làm phim: "99 kiểu phim cho agent code của bạn. | beginner L1: Làm phim ngắn hoàn toàn bằng mã với Lemo-Opuscar |

## apps: Ứng dụng hoàn chỉnh (3)

| Repo | Là gì | Video |
|---|---|---|
| [LadybirdBrowser/ladybird](apps/LadybirdBrowser__ladybird.md) | Ladybird là trình duyệt web độc lập thực sự, dùng engine mới dựa trên các tiêu chuẩn web. | tech L2: Kiến trúc trình duyệt web độc lập Ladybird |
| [abhinavxd/libredesk](apps/abhinavxd__libredesk.md) | LibreDesk là phần mềm chăm sóc khách hàng mã opensource, tự host, dành cho email, live chat và WhatsApp. | beginner L1: Hệ thống chăm sóc khách hàng tự host với LibreDesk |
| [koala73/worldmonitor](apps/koala73__worldmonitor.md) | World Monitor là bảng thông tin tình huống toàn bộ thế giới real-time — tổng hợp tin tức AI, giám sát địa chính trị và cơ sở hạ tầng trong một giao diện nhận… | beginner L1: Bảng điều khiển thông tin thế giới real-time tự host với World Monitor |
