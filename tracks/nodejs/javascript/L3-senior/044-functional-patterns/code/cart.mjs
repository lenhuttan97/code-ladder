export const addItem = (cart, item) => [...cart, item];

export const applyDiscount = (cart, rate) =>
  cart.map((item) => ({ ...item, price: item.price * (1 - rate) }));

export const total = (cart) => cart.reduce((sum, item) => sum + item.price, 0);
