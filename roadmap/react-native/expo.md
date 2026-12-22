# Roadmap: react-native/expo

- Track: `react-native/expo`
- Học trước: `react-native/core` L1
- Nhóm: `react-native` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `react-native/expo`)
- Nguồn chính:
  - https://docs.expo.dev/
  - https://docs.expo.dev/router/introduction/
  - https://docs.expo.dev/versions/latest/sdk/camera
  - https://docs.expo.dev/versions/latest/sdk/notifications
  - https://docs.expo.dev/versions/latest/sdk/securestore
  - https://docs.expo.dev/build/introduction
  - https://docs.expo.dev/build/eas-json
  - https://docs.expo.dev/eas-update/introduction
  - https://docs.expo.dev/config-plugins/introduction/
  - https://docs.expo.dev/submit/introduction/

Track `react-native/expo` là track framework; nó **không dạy lại** nội dung `react-native/core`: nó trỏ sang bài lõi trong cột "Học trước" (ví dụ `react-native/core#002` component lõi). Các bài React Native lõi (component lõi, navigation, state, storage) nằm ở track `react-native/core`, không nằm ở đây.

Tên dịch vụ: tài liệu Expo nay gọi EAS Build, EAS Update, EAS Submit là Expo Build, Expo Update, Expo Submit; lệnh vẫn là `eas`.

Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

Cài đặt: phần cài Expo ngắn nên gộp trong bài `#001`, kèm một video ngắn riêng.

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `create-expo-app` — Tạo app Expo và chạy trên máy thật | Tạo app bằng `npx create-expo-app`, chạy trên điện thoại bằng Expo Go; biết Expo Go chỉ để học, app thật cần development build (#011) | react-native/core#001–005 | https://docs.expo.dev/ |
| 002 | `expo-router` — Expo Router | Thiết lập file-based routing, stack/tab navigator | 001 | https://docs.expo.dev/router/introduction/ |
| 003 | `mini-project-expo-todo` — Mini-project: Todo list Expo | Dùng Expo Router, component lõi, form để xây Todo list | 001, 002 | https://docs.expo.dev/router/introduction/ |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 004 | `expo-camera-and-storage` — Camera và lưu trữ an toàn | Xin quyền và chụp ảnh bằng expo-camera; lưu bí mật bằng expo-secure-store | 002 | https://docs.expo.dev/versions/latest/sdk/camera/; https://docs.expo.dev/versions/latest/sdk/securestore/ |
| 005 | `expo-notifications` — Thông báo | Hiện thông báo cục bộ bằng expo-notifications; biết push từ server cần development build trên Android (#011) | 002 | https://docs.expo.dev/versions/latest/sdk/notifications/ |
| 006 | `expo-linking` — Liên kết sâu (deep links) | Cấu hình scheme, xử lý deep link mở app | 002 | https://docs.expo.dev/router/introduction/ |
| 007 | `expo-build` — Expo Build | Cấu hình eas.json, build app cho iOS/Android | 006 | https://docs.expo.dev/build/introduction |
| 008 | `mini-project-media-app` — Mini-project: app chụp ảnh và thông báo | Dùng camera, secure store, thông báo, Expo Build để xây app chụp ảnh | 004, 005, 006, 007 | https://docs.expo.dev/versions/latest/sdk/camera |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 009 | `expo-update` — Expo Update (OTA) | Cập nhật JS/assets qua OTA mà không qua store review | 007 | https://docs.expo.dev/eas-update/introduction |
| 010 | `config-plugin` — Config plugin | Viết/sửa config plugin để cấu hình native code | 007 | https://docs.expo.dev/config-plugins/introduction/ |
| 011 | `expo-dev-client` — Dev builds | Tạo dev build, cài app dev trên thiết bị thật | 007 | https://docs.expo.dev/build/introduction |
| 012 | `publish-store` — Phát hành lên store | Gửi app lên App Store/Google Play bằng Expo Submit | 009, 010, 011 | https://docs.expo.dev/submit/introduction/ |
| 013 | `capstone-expo-app` — Capstone: xây app Expo hoàn chỉnh | Dựng app Expo đầy đủ (routing, SDK, OTA, config plugin, store) và giải thích cho người mới | 009, 010, 011, 012 | https://docs.expo.dev/submit/introduction/ |

## Đối chiếu từ roadmap/react-native/expo.md (khung cũ)

| Khung cũ | Chủ đề | → react-native/expo# | Ghi chú |
|---|---|---|---|
| L1 | tạo app Expo, Expo Go, Expo Router | 001–002 | Đánh số, thêm mini-project 003 |
| L2 | thư viện Expo SDK (camera, thông báo, lưu trữ); Expo Build | 004–007 | Đánh số, thêm expo-linking 006, mini-project 008 |
| L3 | Expo Update (OTA), config plugin, phát hành lên store | 009–012 | Đánh số, thêm expo-dev-client 011, capstone 013 |

Bài mới (không có trong khung cũ): expo-linking (006), expo-dev-client (011), tất cả mini-project (003, 008) và capstone 013. Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3.

Cập nhật 2026-12-22 (rà cho người mới): gộp `create-expo-app` và `expo-go` thành `#001`; tách `expo-sdk-camera` thành `expo-camera-and-storage` (004) và `expo-notifications` (005).
