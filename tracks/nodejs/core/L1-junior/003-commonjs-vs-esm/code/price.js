export const TAX_PERCENT = 8;

export function addTax(price) {
  return price + (price * TAX_PERCENT) / 100;
}
