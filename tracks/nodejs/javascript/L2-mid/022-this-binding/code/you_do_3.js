function myBind(fn, thisValue, ...first) {
  return (...rest) => fn.apply(thisValue, [...first, ...rest]);
}

function price(currency, amount) {
  return `${amount * this.rate} ${currency}`;
}

const inDong = myBind(price, { rate: 25000 }, 'VND');
console.log(inDong(2));
