function totalPrice(price, quantity) {
  return price * quantity;
}

const priceStr = process.argv[2];
const quantityStr = process.argv[3];

if (priceStr === undefined || quantityStr === undefined) {
  console.log("Lỗi: cần giá và số lượng");
} else {
  const price = Number(priceStr);
  const quantity = Number(quantityStr);
  if (Number.isNaN(price) || Number.isNaN(quantity)) {
    console.log("Lỗi: đối số không phải số");
  } else {
    console.log("Thành tiền: " + totalPrice(price, quantity) + " đồng");
  }
}
