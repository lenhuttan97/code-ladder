const later = (value) => new Promise((resolve) => setTimeout(() => resolve(value), 5));
const getPrice = (product) => later({ trà: 30000, bánh: 45000 }[product]);
const getDiscount = () => later(0.1);

async function finalPrice(product) {
  const [price, discount] = await Promise.all([getPrice(product), getDiscount()]);
  if (price === undefined) {
    throw new Error(`unknown product ${product}`);
  }
  return price * (1 - discount);
}

console.log(await finalPrice('trà'));
await finalPrice('xe').catch((error) => console.log(error.message));
