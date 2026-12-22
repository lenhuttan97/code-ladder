interface Product {
  name: string;
  price: number;
  tags?: string[];
}

function totalPrice(products: Product[], discount: number = 0): number {
  const sum = products.reduce((total, product) => total + product.price, 0);
  return sum * (1 - discount);
}

const cart: Product[] = [
  { name: 'Pen', price: 5 },
  { name: 'Book', price: 30, tags: ['paper'] },
];

console.log(totalPrice(cart));
console.log(totalPrice(cart, 0.1));
