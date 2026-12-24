---
format: youtube
lesson: tracks/python/core/L1-junior/029-project-bank-accounts/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 8.7s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một ngân hàng nhỏ: tài khoản thường, tài khoản tiết kiệm, chuyển khoản và lịch sử. Sai một dòng là tiền tự sinh ra hoặc biến mất. Bạn dựng nó thế nào cho chắc?"
- slots: {"hook.text": "Ngân hàng mini, sao cho chắc?"}

## Scene 2 — Hứa

- type: title
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn chia được bài toán thành vài lớp, dựng một họ ngoại lệ riêng, viết chuyển khoản an toàn, và viết file kiểm tra có cả trường hợp sai. Đây là dự án cuối của chặng junior."
- slots: {"title.kicker": "PYTHON #029", "title.title": "Tài khoản ngân hàng", "title.sub": "lớp → ngoại lệ → chuyển khoản → kiểm tra"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Từ yêu cầu tới lớp

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Yêu cầu viết: tài khoản có số dư, gửi và rút được. Tài khoản tiết kiệm giữ tối thiểu năm mươi nghìn và được cộng lãi. Ngân hàng chuyển tiền giữa hai tài khoản. Hãy gạch chân danh từ và động từ."
- slots: {"board.layout": "rows", "board.title": "Từ yêu cầu tới lớp", "board.kicker": "BƯỚC ĐẦU", "board.items": [{"t": "Tài khoản: số dư, gửi, rút", "at": "tài khoản có số dư", "icon": "person", "c": 1}, {"t": "Tiết kiệm: tối thiểu, lãi", "at": "Tài khoản tiết kiệm", "icon": "money", "c": 2}, {"t": "chuyển tiền", "at": "chuyển tiền giữa", "icon": "repeat", "c": 3}]}
- beats: "tài khoản có số dư" → Tài khoản: số dư, gửi, rút; "Tài khoản tiết kiệm" → Tiết kiệm: tối thiểu, lãi; "chuyển tiền giữa" → chuyển tiền

## Scene 5 — Danh từ và động từ

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh từ gợi ý lớp: Account, và Savings Account kế thừa nó. Động từ gợi ý phương thức: deposit là gửi, withdraw là rút. Lớp nào giữ dữ liệu thì cũng giữ luôn quy tắc của dữ liệu đó. Đó là cách tách việc ngay từ bản yêu cầu."
- slots: {"board.layout": "flow", "board.title": "Danh từ và động từ", "board.kicker": "MÔ HÌNH", "board.items": [{"t": "Account", "at": "Danh từ gợi ý lớp", "icon": "file", "c": 1}, {"t": "SavingsAccount(Account)", "at": "Savings Account kế thừa", "icon": "file", "c": 2}, {"t": "deposit, withdraw", "at": "Động từ gợi ý", "icon": "gear", "c": "ok"}]}
- beats: "Danh từ gợi ý lớp" → Account; "Savings Account kế thừa" → SavingsAccount(Account); "Động từ gợi ý" → deposit, withdraw

## Scene 6 — Đoán chỗ đặt transfer

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gửi và rút là phương thức của Account. Còn chuyển tiền đụng tới hai tài khoản cùng lúc. Bạn đặt transfer làm phương thức của tài khoản nguồn, hay viết kiểu khác?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán chỗ đặt transfer", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "deposit, withdraw: trong lớp", "at": "Gửi và rút", "icon": "gear", "c": 1}, {"t": "transfer: hai tài khoản", "at": "đụng tới hai tài khoản", "icon": "repeat", "c": 2}, {"t": "đặt ở đâu?", "at": "Bạn đặt transfer", "icon": "question", "c": 6}]}
- beats: "Gửi và rút" → deposit, withdraw: trong lớp; "đụng tới hai tài khoản" → transfer: hai tài khoản; "Bạn đặt transfer" → đặt ở đâu?

## Scene 7 — Đáp án transfer

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Viết thành một hàm riêng. Nó tác động lên hai tài khoản ngang nhau, không thuộc riêng bên nào. Trong một chương trình, không phải thứ gì cũng cần nằm trong lớp. Phương thức hợp khi việc đó chỉ xoay quanh một đối tượng."
- slots: {"board.layout": "big", "board.title": "Đáp án transfer", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Một hàm", "s": "không thuộc bên nào", "at": "Viết thành", "c": "ok"}]}
- beats: "Viết thành" → Một hàm
- sound: sfx__ui__ding-success__v1 @ "Viết thành"

## Scene 8 — Đoán kiểu của tiền

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số dư nên lưu bằng kiểu gì? Thử cộng không phẩy một ba lần bằng float, rồi so với không phẩy ba. Python trả lời True hay False? Bấm dừng và đoán trước khi xem."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán kiểu của tiền", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "0.1 + 0.1 + 0.1", "at": "không phẩy một ba lần", "icon": "data", "c": 1}, {"t": "== 0.3 ?", "at": "so với không phẩy ba", "icon": "question", "c": 6}]}
- beats: "không phẩy một ba lần" → 0.1 + 0.1 + 0.1; "so với không phẩy ba" → == 0.3 ?

## Scene 9 — Tiền là số nguyên

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "False. In ra thì thấy không phẩy ba kèm một đuôi rất nhỏ, vì float không ghi chính xác được nhiều số thập phân. Cộng dồn qua nhiều giao dịch là sai sổ. Tiền Việt không có phần lẻ nên dùng int."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/wrong_float_money.py", "code.highlight": "1-5", "code.lang": "python", "code.output": "False\n0.30000000000000004"}

## Scene 10 — Phản ứng

- type: react
- duration: 2.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một cái đuôi bé xíu làm sai cả sổ!"
- slots: {"react.pose": "oops", "react.caption": "Đuôi bé, *sai cả sổ*!"}

## Scene 11 — Họ ngoại lệ

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ngân hàng có lỗi riêng. Bank Error là cha. Invalid Amount Error cho số tiền không hợp lệ, Not Enough Money Error cho trường hợp thiếu tiền, cả hai đều kế thừa Bank Error. Mỗi lỗi có tên riêng nên đọc là biết chuyện gì."
- slots: {"board.layout": "flow", "board.title": "Họ ngoại lệ", "board.kicker": "LỖI CỦA NGÂN HÀNG", "board.items": [{"t": "BankError: cha", "at": "Bank Error là cha", "icon": "warning", "c": 1}, {"t": "số tiền sai", "at": "Invalid Amount Error", "icon": "cross", "c": 2}, {"t": "thiếu tiền", "at": "Not Enough Money Error", "icon": "money", "c": 3}]}
- beats: "Bank Error là cha" → BankError: cha; "Invalid Amount Error" → số tiền sai; "Not Enough Money Error" → thiếu tiền

## Scene 12 — Đoán except bắt gì

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỗ gọi viết except Not Enough Money Error. Lúc chạy, có người chuyển số tiền âm một, gây ra Invalid Amount Error. Cái except đó có bắt được không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán except bắt gì", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "except NotEnoughMoneyError", "at": "viết except", "icon": "search", "c": 1}, {"t": "InvalidAmountError", "at": "gây ra Invalid", "icon": "cross", "c": 6}, {"t": "bắt được?", "at": "có bắt được không", "icon": "question", "c": 6}]}
- beats: "viết except" → except NotEnoughMoneyError; "gây ra Invalid" → InvalidAmountError; "có bắt được không" → bắt được?

## Scene 13 — Bắt con hay bắt cha

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Bắt loại con thì chỉ được đúng loại đó, lỗi anh em lọt qua và làm chương trình dừng. Muốn xử lý riêng thiếu tiền thì bắt con, muốn báo chung mọi lỗi ngân hàng thì bắt Bank Error."
- slots: {"board.layout": "versus", "board.title": "Bắt con hay bắt cha", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "except loại con", "at": "Bắt loại con", "icon": "search", "c": 2, "l": ["đúng một loại"]}, {"t": "except BankError", "at": "muốn báo chung", "icon": "check", "c": "ok", "l": ["cả họ"]}]}
- beats: "Bắt loại con" → except loại con; "muốn báo chung" → except BankError

## Scene 14 — check_amount

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số tiền bằng không hoặc âm đều vô nghĩa với ngân hàng, nên có một hàm check amount đứng riêng. Gặp số như vậy nó ném Invalid Amount Error. Cả gửi lẫn rút đều gọi nó ở dòng đầu tiên, trước khi đụng tới số dư."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/bank.py", "code.highlight": "25,30,51-53", "code.lang": "python"}

## Scene 15 — Lớp Account

- type: code
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Account giữ chủ, lịch sử và số dư. Tên số dư có dấu gạch dưới ở đầu: đó là lời nhắn chỉ dùng bên trong lớp, ngoài muốn đọc thì gọi balance. deposit kiểm số tiền, cộng vào, rồi ghi lịch sử. Lịch sử là một list, mỗi phần tử một cặp."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/bank.py", "code.highlight": "13-27", "code.lang": "python"}

## Scene 16 — Đoán gạch dưới

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ngoài lớp, có người viết lan chấm gạch dưới balance rồi trừ đi năm trăm nghìn, trong khi Lan đang có không đồng. Python có chặn dòng đó lại không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gạch dưới", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "lan._balance - 500000", "at": "trừ đi năm trăm nghìn", "icon": "pencil", "c": 6}, {"t": "Lan: 0 đồng", "at": "đang có không đồng", "icon": "money", "c": 1}, {"t": "Python chặn?", "at": "Python có chặn", "icon": "question", "c": 6}]}
- beats: "trừ đi năm trăm nghìn" → lan._balance - 500000; "đang có không đồng" → Lan: 0 đồng; "Python có chặn" → Python chặn?

## Scene 17 — Sửa thẳng số dư

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không chặn. Số dư thành âm năm trăm nghìn mà lịch sử trống trơn, vì mọi kiểm tra bị bỏ qua và không có dấu vết. Chỉ đổi số dư qua deposit và withdraw; thấy chấm gạch dưới ở ngoài lớp là phải xem lại."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/wrong_direct_balance.py", "code.highlight": "3-5", "code.lang": "python", "code.output": "-500000 []"}

## Scene 18 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dòng gán, mọi luật thành vô nghĩa!"
- slots: {"react.pose": "surprised", "react.caption": "Gán thẳng, *luật vô nghĩa*!"}

## Scene 19 — withdraw

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "withdraw kiểm số tiền, rồi tính phần rút được bằng số dư trừ min balance. Đòi nhiều hơn thì ném Not Enough Money Error kèm con số còn rút được. Đủ thì trừ và ghi lịch sử. Tài khoản thường có min balance bằng không."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/bank.py", "code.highlight": "29-35", "code.lang": "python"}

## Scene 20 — Đoán lớp tiết kiệm

- type: board
- duration: 12.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Savings Account phải luôn giữ lại ít nhất năm mươi nghìn. withdraw của Account đã có sẵn. Bạn cần viết lại withdraw, hay chỉ đổi một thứ gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lớp tiết kiệm", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "giữ tối thiểu 50000", "at": "giữ lại ít nhất", "icon": "lock", "c": 1}, {"t": "viết lại withdraw?", "at": "cần viết lại withdraw", "icon": "question", "c": 6}, {"t": "hay đổi gì?", "at": "chỉ đổi một thứ", "icon": "question", "c": 6}]}
- beats: "giữ lại ít nhất" → giữ tối thiểu 50000; "cần viết lại withdraw" → viết lại withdraw?; "chỉ đổi một thứ" → hay đổi gì?

## Scene 21 — Savings Account

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỉ đổi min balance thành năm mươi nghìn, giống cách lớp con đổi giá giờ ở bãi xe. Init gọi super rồi cất lãi suất. add monthly interest tính lãi bằng phép chia lấy phần nguyên, rồi gọi deposit nên lãi cũng vào lịch sử."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/bank.py", "code.highlight": "38-48", "code.lang": "python"}

## Scene 22 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đổi một con số là thành lớp mới!"
- slots: {"react.pose": "shrug", "react.caption": "Đổi *một con số*!"}

## Scene 23 — Đoán tiền lãi

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Minh có hai trăm nghìn trong tài khoản tiết kiệm, lãi sáu phần trăm một năm. Lãi một tháng là bao nhiêu? Tính tay trước khi chạy chương trình."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán tiền lãi", "board.kicker": "TỰ TÍNH", "board.items": [{"t": "số dư 200000", "at": "hai trăm nghìn", "icon": "money", "c": 1}, {"t": "6% một năm", "at": "sáu phần trăm", "icon": "data", "c": 2}, {"t": "lãi một tháng?", "at": "Lãi một tháng", "icon": "question", "c": 6}]}
- beats: "hai trăm nghìn" → số dư 200000; "sáu phần trăm" → 6% một năm; "Lãi một tháng" → lãi một tháng?

## Scene 24 — Đáp án tiền lãi

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một nghìn đồng. Hai trăm nghìn nhân sáu, chia một trăm, rồi chia mười hai. Có con số này tính sẵn thì lát nữa nhìn kết quả chạy là biết chương trình đúng hay sai. Phép chia làm tròn xuống nên kết quả luôn là số nguyên."
- slots: {"board.layout": "big", "board.title": "Đáp án tiền lãi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "1000", "s": "200000 × 6 / 100 / 12", "at": "Một nghìn đồng", "c": "ok"}]}
- beats: "Một nghìn đồng" → 1000
- sound: sfx__ui__ding-success__v1 @ "Một nghìn đồng"

## Scene 25 — transfer

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "transfer chỉ có hai dòng: nguồn rút, rồi đích gửi. Rút đứng trước vì nó có thể báo thiếu tiền, lúc đó dòng gửi không chạy và không ai mất gì. Rút được rồi thì số tiền đã qua kiểm tra."
- slots: {"board.layout": "flow", "board.title": "transfer", "board.kicker": "CHUYỂN KHOẢN", "board.items": [{"t": "source.withdraw(amount)", "at": "nguồn rút", "icon": "money", "c": 1}, {"t": "target.deposit(amount)", "at": "đích gửi", "icon": "money", "c": 2}, {"t": "hỏng thì dừng", "at": "không ai mất gì", "icon": "check", "c": "ok"}]}
- beats: "nguồn rút" → source.withdraw(amount); "đích gửi" → target.deposit(amount); "không ai mất gì" → hỏng thì dừng

## Scene 26 — Đoán còn rút được

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lan gửi ba trăm nghìn, chuyển cho Minh hai trăm, Minh được cộng một nghìn lãi. Sau đó Minh chuyển lại một trăm tám mươi nghìn thì bị từ chối. Minh rút được tối đa bao nhiêu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán còn rút được", "board.kicker": "TỰ TÍNH", "board.items": [{"t": "Minh: 201000", "at": "một nghìn lãi", "icon": "money", "c": 1}, {"t": "chuyển 180000: bị từ chối", "at": "một trăm tám mươi nghìn", "icon": "cross", "c": 6}, {"t": "tối đa = ?", "at": "rút được tối đa", "icon": "question", "c": 6}]}
- beats: "một nghìn lãi" → Minh: 201000; "một trăm tám mươi nghìn" → chuyển 180000: bị từ chối; "rút được tối đa" → tối đa = ?

## Scene 27 — Chạy kiểm tra

- type: terminal
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Minh chỉ rút được một trăm năm mươi mốt nghìn, vì phải giữ năm mươi nghìn. Ba lần chuyển sai đều bị từ chối, mỗi lần một câu rõ ràng, và lịch sử của Minh chỉ có hai lần gửi. Minh có hai trăm linh một nghìn nhưng không lấy hết được."
- slots: {"terminal.command": "python3 check_bank.py", "terminal.stdout": "Lan: 100000\nMinh: 201000\nTừ chối: Lan chỉ rút được 100000\nTừ chối: Minh chỉ rút được 151000\nTừ chối: số tiền phải lớn hơn 0\nLịch sử của Minh: [('gửi', 200000), ('gửi', 1000)]"}

## Scene 28 — Đoán điều luôn đúng

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cuối file kiểm tra có một dòng assert. Sau ba lần chuyển hỏng và một lần cộng lãi, bạn kiểm một điều nào về tiền để biết không đồng nào tự sinh ra hay mất đi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán điều luôn đúng", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "3 lần bị từ chối", "at": "ba lần chuyển hỏng", "icon": "cross", "c": 6}, {"t": "1 lần cộng lãi", "at": "một lần cộng lãi", "icon": "money", "c": 2}, {"t": "assert điều gì?", "at": "kiểm một điều nào", "icon": "question", "c": 6}]}
- beats: "ba lần chuyển hỏng" → 3 lần bị từ chối; "một lần cộng lãi" → 1 lần cộng lãi; "kiểm một điều nào" → assert điều gì?

## Scene 29 — Tổng tiền không đổi

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Kiểm tổng hai số dư: phải bằng ba trăm linh một nghìn, tức ba trăm nghìn gửi vào cộng một nghìn lãi. Chuyển khoản chỉ dời tiền qua lại. File kiểm tra chạy cả trường hợp đúng lẫn sai. Tổng sai là assert dừng chương trình ngay."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/check_bank.py", "code.highlight": "11-18", "code.lang": "python", "code.output": "Từ chối: Lan chỉ rút được 100000\nTừ chối: Minh chỉ rút được 151000\nTừ chối: số tiền phải lớn hơn 0\nLịch sử của Minh: [('gửi', 200000), ('gửi', 1000)]"}

## Scene 30 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba lần chuyển sai, sổ vẫn khớp!"
- slots: {"react.pose": "point", "react.caption": "Chuyển sai, *sổ vẫn khớp*!"}

## Scene 31 — Đoán ba trường hợp sai

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File kiểm tra riêng cho withdraw thì không chỉ thử lần rút đúng. Bạn sẽ đưa vào ba trường hợp sai nào, và sau mỗi lần thử thì số dư phải ra sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ba trường hợp sai", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "kiểm withdraw", "at": "File kiểm tra riêng", "icon": "search", "c": 1}, {"t": "ba ca sai nào?", "at": "ba trường hợp sai nào", "icon": "question", "c": 6}, {"t": "số dư ra sao?", "at": "số dư phải ra sao", "icon": "question", "c": 6}]}
- beats: "File kiểm tra riêng" → kiểm withdraw; "ba trường hợp sai nào" → ba ca sai nào?; "số dư phải ra sao" → số dư ra sao?

## Scene 32 — Ba ca sai

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Rút quá số dư, rút số không, và rút số âm. Cả ba đều phải bị từ chối, và sau mỗi lần thử, số dư phải giữ nguyên đúng như trước khi gọi. Thử xong còn so lại số dư với con số ban đầu."
- slots: {"board.layout": "rows", "board.title": "Ba ca sai", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "rút quá số dư", "at": "Rút quá số dư", "icon": "cross", "c": "err"}, {"t": "rút 0", "at": "rút số không", "icon": "cross", "c": "err"}, {"t": "rút số âm", "at": "rút số âm", "icon": "cross", "c": "err"}, {"t": "số dư giữ nguyên", "at": "số dư phải giữ nguyên", "icon": "check", "c": "ok"}]}
- beats: "Rút quá số dư" → rút quá số dư; "rút số không" → rút 0; "rút số âm" → rút số âm; "số dư phải giữ nguyên" → số dư giữ nguyên

## Scene 33 — Đoán hạn mức âm

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm. Credit Account cho phép âm tới một hạn mức riêng của từng khách. withdraw tính số dư trừ min balance. Muốn khách rút được một trăm nghìn khi số dư bằng không, min balance phải bằng mấy?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hạn mức âm", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "rút được = số dư - min_balance", "at": "số dư trừ min balance", "icon": "gear", "c": 1}, {"t": "số dư 0, rút 100000", "at": "rút được một trăm nghìn", "icon": "money", "c": 2}, {"t": "min_balance = ?", "at": "phải bằng mấy", "icon": "question", "c": 6}]}
- beats: "số dư trừ min balance" → rút được = số dư - min_balance; "rút được một trăm nghìn" → số dư 0, rút 100000; "phải bằng mấy" → min_balance = ?

## Scene 34 — Credit Account

- type: code
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bằng âm limit. Số không trừ âm một trăm nghìn là một trăm nghìn. Gán self chấm min balance tạo thuộc tính riêng cho đối tượng, che số của lớp, nên withdraw không phải sửa. Hoa rút bảy mươi, còn rút được ba mươi. Mỗi khách truyền một hạn mức riêng lúc mở."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/we_do_credit.py", "code.highlight": "4-7,10-16", "code.lang": "python", "code.output": "Số dư: -70000\nTừ chối: Hoa chỉ rút được 30000"}

## Scene 35 — Tự làm sao kê

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Viết hàm statement trả về mỗi giao dịch một chuỗi, thêm dòng số dư ở cuối. Lan gửi ba trăm nghìn rồi rút hai trăm nghìn. Vòng lặp của bạn duyệt thuộc tính nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm sao kê", "board.kicker": "TỰ LÀM", "board.items": [{"t": "dòng cuối: số dư", "at": "dòng số dư ở cuối", "icon": "file", "c": 2}, {"t": "gửi 300000, rút 200000", "at": "Lan gửi ba trăm", "icon": "money", "c": 1}, {"t": "duyệt gì?", "at": "duyệt thuộc tính nào", "icon": "question", "c": 6}]}
- beats: "dòng số dư ở cuối" → dòng cuối: số dư; "Lan gửi ba trăm" → gửi 300000, rút 200000; "duyệt thuộc tính nào" → duyệt gì?

## Scene 36 — Đáp án sao kê

- type: code
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Duyệt account chấm history, mỗi phần tử là một cặp hành động và số tiền, tách thẳng ra hai biến trong for. Cuối cùng nối thêm số dư lấy từ balance, không đọc gạch dưới balance. Hàm trả về list chuỗi để chỗ gọi tự quyết định in hay ghi file."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/you_do_1_statement.py", "code.highlight": "4-9,12-16", "code.lang": "python", "code.output": "gửi 300000\nrút 200000\nsố dư 100000"}

## Scene 37 — Tự làm tìm chủ

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài hai. Lớp Bank giữ một dict tài khoản theo tên chủ. open mở tài khoản mới, find tìm theo tên. Mở Lan hai lần rồi tìm Hoa. Hai trường hợp đó nên xử lý thế nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm tìm chủ", "board.kicker": "TỰ LÀM", "board.items": [{"t": "accounts = {}", "at": "giữ một dict", "icon": "data", "c": 1}, {"t": "open(\"Lan\") lần hai", "at": "Mở Lan hai lần", "icon": "person", "c": 2}, {"t": "find(\"Hoa\")", "at": "tìm Hoa", "icon": "search", "c": 3}, {"t": "xử lý sao?", "at": "nên xử lý thế nào", "icon": "question", "c": 6}]}
- beats: "giữ một dict" → accounts = {}; "Mở Lan hai lần" → open("Lan") lần hai; "tìm Hoa" → find("Hoa"); "nên xử lý thế nào" → xử lý sao?

## Scene 38 — Đáp án tìm chủ

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cả hai đều ném Bank Error kèm lời giải thích. open kiểm tên đã có chưa, find kiểm tên có tồn tại không, bằng toán tử in trên dict. Chỗ gọi chỉ cần một except Bank Error. Chương trình không dừng, hai dòng lỗi được in lần lượt."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/you_do_2_find_owner.py", "code.highlight": "8-17,22-26", "code.lang": "python", "code.output": "Lỗi: Lan đã có tài khoản\nLỗi: không có tài khoản của Hoa"}

## Scene 39 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một except, hứng trọn cả hai lỗi!"
- slots: {"react.pose": "point", "react.caption": "Một except, *cả hai lỗi*!"}

## Scene 40 — Tự làm thu phí

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài ba. Fee Account thu một nghìn mỗi lần rút. Gửi năm mươi nghìn, rút hai mươi nghìn, rồi thử rút hai mươi chín nghìn. Lần thử sau có được không, và phí có bị trừ không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm thu phí", "board.kicker": "TỰ LÀM", "board.items": [{"t": "phí 1000/lần", "at": "thu một nghìn", "icon": "data", "c": 2}, {"t": "gửi 50000, rút 20000", "at": "Gửi năm mươi nghìn", "icon": "money", "c": 1}, {"t": "rút 29000?", "at": "thử rút hai mươi chín", "icon": "question", "c": 6}]}
- beats: "thu một nghìn" → phí 1000/lần; "Gửi năm mươi nghìn" → gửi 50000, rút 20000; "thử rút hai mươi chín" → rút 29000?

## Scene 41 — Đáp án thu phí

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không được, còn hai mươi chín nghìn mà cần ba mươi nghìn cả phí. withdraw gọi super với số tiền cộng phí trong một lần, nên hỏng thì không trừ gì cả, phí cũng vậy. Lớp Account không phải sửa dòng nào."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/you_do_3_fee.py", "code.highlight": "4-8,11-19", "code.lang": "python", "code.output": "29000\nTừ chối: Lan chỉ rút được 29000"}

## Scene 42 — Tự làm lưu file

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. Lưu số dư ra bank chấm json rồi đọc lại thành đối tượng Account. Khi dựng lại một tài khoản có một trăm hai mươi nghìn, bạn nạp số dư vào bằng cách nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm lưu file", "board.kicker": "TỰ LÀM", "board.items": [{"t": "lưu: owner → balance", "at": "Lưu số dư", "icon": "file", "c": 1}, {"t": "đọc lại thành Account", "at": "đọc lại thành đối tượng", "icon": "person", "c": 2}, {"t": "nạp số dư bằng gì?", "at": "bằng cách nào", "icon": "question", "c": 6}]}
- beats: "Lưu số dư" → lưu: owner → balance; "đọc lại thành đối tượng" → đọc lại thành Account; "bằng cách nào" → nạp số dư bằng gì?

## Scene 43 — Đáp án lưu file

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tạo Account mới rồi gọi deposit, không gán thẳng vào gạch dưới balance. Số dư bằng không thì bỏ qua, vì deposit từ chối số không. File này chỉ lưu số dư, lịch sử cũ không còn, muốn giữ thì phải lưu thêm nó."
- slots: {"code.file": "tracks/python/core/L1-junior/029-project-bank-accounts/code/you_do_4_save.py", "code.highlight": "6-11,14-22,29-31", "code.lang": "python", "code.output": "Lan 120000\nMinh 80000"}

## Scene 44 — Ôn nhanh

- type: board
- duration: 14.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Tiền lưu bằng kiểu gì? Muốn bắt mọi lỗi của ngân hàng thì except loại nào? Và đổi số dư thì phải đi qua những phương thức nào? Trả lời thành tiếng rồi nghe tóm lại nhé."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "tiền: kiểu gì?", "at": "Tiền lưu bằng kiểu gì", "icon": "question", "c": 1}, {"t": "bắt mọi lỗi: loại nào?", "at": "bắt mọi lỗi", "icon": "question", "c": 2}, {"t": "đổi số dư qua đâu?", "at": "đổi số dư", "icon": "question", "c": 3}]}
- beats: "Tiền lưu bằng kiểu gì" → tiền: kiểu gì?; "bắt mọi lỗi" → bắt mọi lỗi: loại nào?; "đổi số dư" → đổi số dư qua đâu?

## Scene 45 — Tóm lại

- type: summary
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Danh từ gợi ý lớp, động từ gợi ý phương thức. Tiền dùng số nguyên. Lỗi có cha có con. Bước có thể hỏng làm trước. Kiểm tra cả trường hợp sai và điều luôn đúng. Số dư chỉ đổi qua deposit và withdraw."
- slots: {"summary.points": ["Danh từ → lớp, động từ → phương thức", "Tiền dùng int", "Họ ngoại lệ: bắt cha hoặc con", "Kiểm cả trường hợp sai"]}

## Scene 46 — Bài tiếp

- type: cta
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã đi hết chặng junior: tự dựng được lớp, họ ngoại lệ và file kiểm tra. Chặng sau là mid, và bắt đầu bằng cách viết gọn: tạo cả một list chỉ trong một dòng. Bài tiếp theo: comprehension. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Comprehension"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__ding-success__v1 | "Viết thành" |
| 24 | sfx__ui__ding-success__v1 | "Một nghìn đồng" |
