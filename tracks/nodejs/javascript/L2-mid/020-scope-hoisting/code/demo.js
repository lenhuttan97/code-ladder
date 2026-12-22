const shop = 'Tiệm trà';

function sell(quantity) {
  const price = 30000;
  if (quantity >= 3) {
    const discount = 5000;
    console.log(shop, quantity * (price - discount));
  }
  console.log('discount outside the block:', typeof discount);
}

sell(3);
console.log('price outside the function:', typeof price);
