export const TAX_RATE = 0.1;

export function addTax(price) {
  return Math.round(price * (1 + TAX_RATE));
}
