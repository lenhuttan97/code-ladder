const line = "  Trà Đào ; 35.000đ ; 2 ";

const [rawName, rawPrice, rawQuantity] = line.split(";");
const name = rawName.trim().toLowerCase();
const price = Number(rawPrice.replaceAll(".", "").replace("đ", ""));
const quantity = parseInt(rawQuantity, 10);

console.log({ name, price, quantity });

const total = price * quantity;
console.log(`${name[0].toUpperCase()}${name.slice(1)}: ${total.toLocaleString("vi-VN")} đ`);

const orderId = 7;
console.log("Mã đơn:", `DH-${String(orderId).padStart(4, "0")}`);
console.log("Tiền mỗi người:", Math.ceil(total / 3));
