---
title: ""Mở rộng quy mô: từ một tiến trình tới nhiều máy""
track: nodejs/core
level: L4
prereqs:
  - tracks/nodejs/core/L2-mid/020-cluster-pm2
  - tracks/nodejs/core/L3-senior/028-production-runtime
status: verified
scene3d: null
sources:
  - https://12factor.net/
  - https://nodejs.org/docs/latest/api/cluster.html
  - https://12factor.net/processes
  - https://12factor.net/concurrency
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt bốn cách mở rộng và biết mỗi cách chữa bệnh gì.
2. Chỉ ra trạng thái trong bộ nhớ cản trở việc chạy nhiều bản.
3. Ước lượng số bản cần chạy từ thời gian CPU mỗi yêu cầu.
4. Nói khi nào tách dịch vụ và khi nào chưa.

# Giải thích

Bài 020 chạy nhiều tiến trình bằng `cluster`, bài 028 chuẩn bị cho production. Giờ lưu lượng tăng gấp mười. Thêm gì, và ở đâu?

## Bốn cách, bốn bệnh

| Cách | Chữa | Không chữa |
|---|---|---|
| **Worker thread** | một việc tính nặng làm đứng event loop | quá nhiều yêu cầu nhẹ |
| **Cluster** | một máy nhiều nhân mà chỉ dùng một | máy hỏng |
| **Nhiều bản sau load balancer** | hết sức một máy, máy hỏng, triển khai không dừng | cơ sở dữ liệu là chỗ nghẽn |
| **Tách dịch vụ** | các phần cần mở rộng hoặc phát hành khác nhịp | code rối; nó còn làm rối thêm |

Trên nền tảng container, cách hay gặp là mỗi container một tiến trình và để nền tảng nhân số bản. Khi đó `cluster` thường không cần nữa.

## Điều kiện: không giữ trạng thái

Muốn chạy nhiều bản, mỗi bản phải thay thế được cho nhau. Giỏ hàng, phiên đăng nhập, bộ đếm nằm trong bộ nhớ của **một** bản thì yêu cầu kế tiếp có thể tới bản khác và không thấy. Hãy đưa chúng ra kho chung: cơ sở dữ liệu hoặc Redis.

# Ví dụ

## Ví dụ mẫu (I Do): giỏ hàng biến mất

`app.mjs` là cửa hàng nhận kho giỏ hàng từ bên ngoài. `balancer.mjs` là một load balancer chia lần lượt:

```javascript
// module: a round-robin load balancer that skips servers which do not answer.
import { createServer, request as httpRequest } from 'node:http';

const forward = (port, incoming) =>
  new Promise((resolve, reject) => {
    const { url, method, headers } = incoming;
    httpRequest({ port, host: '127.0.0.1', path: url, method, headers, agent: false }, resolve)
      .on('error', reject)
      .end();
  });

export function createBalancer(ports) {
  let next = 0;
  const server = createServer(async (incoming, response) => {
    for (let attempt = 0; attempt < ports.length; attempt++) {
      const port = ports[next++ % ports.length];
      try {
        const answer = await forward(port, incoming);
        response.writeHead(answer.statusCode, answer.headers);
        answer.pipe(response);
        return;
      } catch {
        // This server is down; try the next one.
      }
    }
    response.writeHead(503).end();
  });
  return new Promise((resolve) => server.listen(0, '127.0.0.1', () => resolve(server)));
}
```

`demo.mjs` chạy hai cửa hàng thật trên hai cổng, lần đầu mỗi bên giữ giỏ riêng, lần sau dùng chung:

```
each server keeps its own carts
  add tea  { servedBy: 'shop-1', cart: [ 'tea' ] }
  add milk { servedBy: 'shop-2', cart: [ 'milk' ] }
  look     { servedBy: 'shop-1', cart: [ 'tea' ] }
  shop-1 is down: { servedBy: 'shop-2', cart: [ 'milk' ] }
carts live in one shared store
  add tea  { servedBy: 'shop-1', cart: [ 'tea' ] }
  add milk { servedBy: 'shop-2', cart: [ 'tea', 'milk' ] }
  look     { servedBy: 'shop-1', cart: [ 'tea', 'milk' ] }
  shop-1 is down: { servedBy: 'shop-2', cart: [ 'tea', 'milk' ] }
```

1. Lan thêm trà ở `shop-1`, thêm sữa ở `shop-2`. Mỗi bên biết một nửa giỏ. Không có lỗi nào trong log, chỉ có khách hàng bực mình.
2. `shop-1` tắt thì mất luôn phần giỏ của nó.
3. Với kho chung, bản nào trả lời cũng như nhau, và một bản tắt thì khách không nhận ra.

Trong ví dụ, kho chung chỉ là một `Map` vì hai cửa hàng nằm cùng tiến trình. Khi chạy thật, đó là Redis hoặc cơ sở dữ liệu. Constructor nhận kho từ ngoài nên code cửa hàng không phải đổi.

Load balancer thử bản kế tiếp khi một bản không trả lời. Với yêu cầu **ghi**, thử lại như vậy chỉ an toàn khi yêu cầu lặp lại không gây hậu quả. Load balancer thật còn kiểm tra sức khỏe định kỳ để loại bản hỏng trước.

## Cần bao nhiêu bản?

`capacity.mjs`:

```javascript
export function instancesNeeded({ requestsPerSecond, cpuMs, targetLoad = 0.6 }) {
  const perInstance = (1000 / cpuMs) * targetLoad;
  return Math.ceil(requestsPerSecond / perInstance) + 1;
}

console.log('2 ms of CPU: ', instancesNeeded({ requestsPerSecond: 1000, cpuMs: 2 }));
console.log('20 ms of CPU:', instancesNeeded({ requestsPerSecond: 1000, cpuMs: 20 }));
```

```
2 ms of CPU:  5
20 ms of CPU: 35
```

Một tiến trình có 1000 ms CPU mỗi giây. Mỗi yêu cầu tốn 2 ms thì tối đa 500 yêu cầu, giữ tải ở 60% còn 300. Cộng thêm một bản dự phòng cho lúc triển khai hoặc hỏng.

Cùng lưu lượng, 20 ms CPU cần gấp 7 lần số bản. Tối ưu 20 ms xuống 5 ms thường rẻ hơn trả tiền cho 35 bản. Con số phải là thời gian **CPU**, không phải thời gian phản hồi: thời gian chờ cơ sở dữ liệu không chiếm event loop.

## Cùng làm (We Do): chọn thuốc theo triệu chứng

```
1. CPU 25% trên máy 4 nhân, phản hồi chậm dần khi đông:           ____
2. Mỗi lần xuất PDF, mọi người khác đứng 3 giây:                  ____
3. CPU máy chủ 10%, truy vấn SQL mất 2 giây:                      ____
4. Nhóm thanh toán phát hành mỗi tuần, nhóm báo cáo mỗi quý, chung một repo, hay chặn nhau: ____
```

Đáp án: (1) Một nhân đã đầy, vì 25% của 4 nhân là trọn một nhân: cluster hoặc nhiều bản. (2) Worker thread, hoặc đẩy vào hàng đợi (`queue/core#002`). (3) Không cách nào ở trên; sửa truy vấn hoặc index. Thêm bản chỉ làm cơ sở dữ liệu nghẽn hơn. (4) Ứng viên thật sự cho việc tách dịch vụ.

## Tự làm (You Do)

1. Liệt kê mọi biến ở mức module trong một ứng dụng của bạn. Biến nào là trạng thái phải chia sẻ? Biến nào chỉ là cache đọc được?
2. Đo thời gian CPU mỗi yêu cầu bằng `process.cpuUsage()` trước và sau 1000 yêu cầu, rồi tính số bản cho lưu lượng gấp mười.
3. Thêm vào `balancer.mjs` việc nhớ bản nào vừa hỏng và bỏ qua nó trong 5 giây. Viết test.

# Lỗi hay gặp

## 1. Giới hạn tần suất đếm trong bộ nhớ

`misconception_rate_limit.mjs`:

```javascript
class Limiter {
  #used = 0;
  allow() {
    return ++this.#used <= 100;
  }
}

const instances = Array.from({ length: 4 }, () => new Limiter());
let allowed = 0;
for (let request = 0; request < 1000; request++) {
  if (instances[request % instances.length].allow()) allowed += 1;
}
console.log('limit is 100, allowed:', allowed);
```

```
limit is 100, allowed: 400
```

Vì sao: mỗi bản có bộ đếm riêng, bốn bản cho qua gấp bốn. Sửa: đếm ở Redis, hoặc đặt giới hạn ở load balancer.

## 2. Việc định kỳ chạy ở mọi bản

`misconception_timer.mjs`:

```javascript
const sent = [];
const instances = ['shop-1', 'shop-2', 'shop-3'];
for (const name of instances) sent.push(`daily report from ${name}`);
console.log(sent);

const locks = new Set();
const takeLock = (key) => !locks.has(key) && Boolean(locks.add(key));
console.log(instances.filter(() => takeLock('daily-report:2026-12-22')));
```

```
[
  'daily report from shop-1',
  'daily report from shop-2',
  'daily report from shop-3'
]
[ 'shop-1' ]
```

Vì sao: `setInterval` trong ứng dụng chạy ở từng bản, khách nhận ba email. Sửa: một bộ lập lịch riêng, hoặc lấy khóa ở kho chung trước khi chạy (`Set` ở đây chỉ mô phỏng khóa đó). Khóa thật cần có hạn, phòng khi bản giữ khóa bị sập.

## 3. "Sticky session là đủ"

Ghim mỗi khách vào một bản giúp giỏ hàng không lạc. Nhưng bản đó tắt thì giỏ mất, và tải chia không đều. Dùng tạm được; kho chung mới là cách chữa.

## 4. Tách microservice để chạy nhanh hơn

Lời gọi hàm trở thành lời gọi mạng: chậm hơn và có thêm kiểu lỗi mới. Dữ liệu chung một giao dịch giờ nằm ở hai nơi. Sửa: giữ một ứng dụng chia module rõ ràng, chỉ tách phần có lý do cụ thể. `queue/core#018` nói về cách giữ dữ liệu khớp nhau khi đã tách.

# Tóm tắt

- Tìm chỗ nghẽn trước, chọn cách mở rộng sau.
- Worker cho việc tính nặng, nhiều bản cho nhiều yêu cầu, tách dịch vụ cho nhịp làm việc khác nhau.
- Chạy nhiều bản đòi hỏi trạng thái nằm ở kho chung.
- Số bản = lưu lượng × CPU mỗi yêu cầu ÷ mức tải mong muốn, cộng dự phòng.
- Bộ đếm, việc định kỳ và cache cục bộ là ba thứ hay hỏng khi tăng số bản.

Bài tiếp theo: `032-capstone-teaching`, dạy lại event loop.
