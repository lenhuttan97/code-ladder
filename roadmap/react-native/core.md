# Roadmap: react-native/core

- Track: `react-native/core`
- Học trước: `react/core` L2
- Nhóm: `react-native` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `react-native/core`)
- Nguồn chính:
  - https://reactnative.dev/docs/getting-started
  - https://reactnative.dev/docs/environment-setup
  - https://reactnative.dev/docs/flatlist
  - https://reactnative.dev/docs/textinput
  - https://reactnative.dev/docs/handling-touches
  - https://reactnative.dev/docs/navigation
  - https://github.com/react-native-async-storage/async-storage
  - https://reactnative.dev/docs/permissionsandroid
  - https://reactnative.dev/docs/performance
  - https://reactnative.dev/docs/animated
  - https://reactnative.dev/docs/architecture-overview
  - https://reactnative.dev/docs/running-on-device
  - https://reactnative.dev/docs/troubleshooting

Track `react-native/expo` là track framework; nó **không dạy lại** nội dung `react-native/core`: nó trỏ sang bài lõi trong cột "Học trước" (ví dụ `react-native/core#002` View/Text/Image). Các bài Expo-specific (Expo Go, Expo Router, Expo Build, Expo Update, config plugin) nằm ở track `react-native/expo`, không nằm ở đây.

Phiên bản: từ React Native 0.82 chỉ còn New Architecture; không dạy kiến trúc cũ.

Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `setup-and-first-app` — Cài môi trường và chạy app đầu tiên | Cài Xcode/Android Studio, tạo app và chạy trên trình giả lập; biết vì sao tài liệu chính thức khuyên bắt đầu với framework (Expo) | react/core#015–021 | https://reactnative.dev/docs/environment-setup |
| 002 | `core-components` — Component lõi (View, Text, Image, ScrollView, FlatList) | Xây giao diện bằng component lõi | 001 | https://reactnative.dev/docs/flatlist |
| 003 | `style-and-flexbox` — Style và Flexbox | Viết StyleSheet, dùng Flexbox để bố cục | 002 | https://reactnative.dev/docs/getting-started |
| 004 | `input-and-touch` — Input và sự kiện chạm | Dùng TextInput, xử lý sự kiện chạm (TouchableOpacity, Pressable) | 002, 003 | https://reactnative.dev/docs/textinput |
| 005 | `debugging` — Gỡ lỗi app di động | Dùng Dev Menu, React Native DevTools và LogBox để gỡ lỗi | 001 | https://reactnative.dev/docs/debugging; https://reactnative.dev/docs/react-native-devtools |
| 006 | `environment-config` — Biến môi trường | Dùng biến môi trường, dotenv, cấu hình theo môi trường | 001 | https://reactnative.dev/docs/getting-started |
| 007 | `mini-project-profile-screen` — Mini-project: màn hình hồ sơ | Dùng View, Text, Image, ScrollView, FlatList, style, TextInput để xây màn hình hồ sơ | 002, 003, 004 | https://reactnative.dev/docs/flatlist |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 008 | `navigation` — Điều hướng | Thiết lập React Navigation, stack/tab/navigator, chuyển màn hình | 001 | https://reactnative.dev/docs/navigation |
| 009 | `state-and-data-fetching` — Quản lý trạng thái và gọi API | Dùng useState/useReducer, gọi API, xử lý loading/lỗi | 001 | https://reactnative.dev/docs/getting-started |
| 010 | `local-storage` — Lưu trữ cục bộ | Lưu dữ liệu cục bộ bằng gói cộng đồng `@react-native-async-storage/async-storage` (React Native đã gỡ AsyncStorage khỏi lõi); không lưu bí mật ở đây | 009 | https://github.com/react-native-async-storage/async-storage |
| 011 | `permissions-and-device` — Quyền và API thiết bị | Yêu cầu quyền (Android), dùng camera, tài liệu, thư viện ảnh | 009 | https://reactnative.dev/docs/permissionsandroid |
| 012 | `gesture-handling` — Xử lý cử chỉ người dùng | Dùng PanResponder, React Native Gesture Handler | 004 | https://reactnative.dev/docs/handling-touches |
| 013 | `testing` — Kiểm thử app di động | Viết test bằng Jest và React Native Testing Library | 008 | https://reactnative.dev/docs/testing-overview |
| 014 | `mini-project-task-app` — Mini-project: app quản lý công việc | Dùng navigation, state, data fetching, AsyncStorage để xây app quản lý công việc | 008, 009, 010, 013 | https://reactnative.dev/docs/navigation |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 015 | `list-performance` — Hiệu năng danh sách | Tối ưu FlatList (windowSize, getItemLayout, keyExtractor) | 002 | https://reactnative.dev/docs/performance |
| 016 | `animation` — Hoạt hình | Dùng Animated API, useSharedValue (Reanimated), chuyển động mượt | 003 | https://reactnative.dev/docs/animated |
| 017 | `new-architecture` — New Architecture cho người viết app | Giải thích JSI, Fabric, TurboModule ở mức tổng quan; biết từ 0.82 không tắt được; kiểm tra thư viện có tương thích không | 001 | https://reactnative.dev/blog/2025/10/08/react-native-0.82; https://reactnative.dev/architecture/landing-page |
| 018 | `native-module` — Module gốc (native module) | Viết module gốc iOS/Android bằng TurboModule và codegen | 017 | https://reactnative.dev/docs/turbo-native-modules-introduction |
| 019 | `image-performance` — Tối ưu hình ảnh | Cache, resize, tải trước hình ảnh để tránh lag | 002 | https://reactnative.dev/docs/performance |
| 020 | `updates-and-release` — Cập nhật và phát hành | Build bản release, ký ứng dụng, gửi store; hiểu cập nhật OTA làm được gì (thực hành ở `react-native/expo#009`) | 001 | https://reactnative.dev/docs/publishing-to-app-store |
| 021 | `mini-project-media-viewer` — Mini-project: trình xem ảnh/video | Dùng hiệu năng danh sách, hoạt hình, native module để xây trình xem đa phương tiện | 015, 016, 017, 018, 019 | https://reactnative.dev/docs/performance |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 022 | `rendering-internals` — Bên trong Fabric và codegen | Giải thích các pha render của Fabric, JSI và codegen; đọc được vì sao một màn hình giật | 017, 018 | https://reactnative.dev/architecture/fabric-renderer |
| 023 | `rn-vs-native` — React Native và native thuần | So sánh RN với Swift/Kotlin native bằng trade-off thật | 022 | https://reactnative.dev/docs/architecture-overview |
| 024 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một khái niệm React Native cho người mới | 022, 023 | https://reactnative.dev/docs/getting-started |

## Đối chiếu từ roadmap/react-native/core.md (khung cũ)

| Khung cũ | Chủ đề | → react-native/core# | Ghi chú |
|---|---|---|---|
| L1 | component lõi (View, Text, Image, ScrollView, FlatList); style và Flexbox; input và sự kiện chạm | 002–004 | Đánh số, thêm debugging 005, environment-config 006, mini-project 007 |
| L2 | navigation; state và data fetching; lưu trữ cục bộ; quyền và API thiết bị; test | 008–013 | Đánh số, thêm gesture-handling 012, mini-project 014 |
| L3 | hiệu năng danh sách và animation; native module; cập nhật và phát hành | 015–020 | Đánh số, thêm image-performance 019, mini-project 021 |
| L4 | kiến trúc mới (Fabric, TurboModules); React Native và native thuần; dạy lại | 017, 022–024 | Đánh số, thêm capstone 024 |

Bài mới (không có trong khung cũ): debugging (005), environment-config (006), gesture-handling (012), image-performance (019), tất cả mini-project (007, 014, 021) và capstone 024. Thêm 2026-12-22: `new-architecture` xuống L3 (017), L4 giữ phần bên trong ở `rendering-internals` (022). Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3.