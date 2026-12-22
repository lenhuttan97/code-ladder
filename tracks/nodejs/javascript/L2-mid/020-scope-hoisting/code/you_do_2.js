function shippingFee(total) {
  let fee = 30000;
  if (total >= 200000) {
    fee = 0;
  }
  return fee;
}

console.log(shippingFee(100000), shippingFee(250000));
