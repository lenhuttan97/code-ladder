// module: solutions for the exercises
export function parsePrice(text) {
  const digits = text.replace(/[.\s₫đ]/g, '');
  if (!/^\d+$/.test(digits)) {
    throw new TypeError(`not a price: "${text}"`);
  }
  return Number(digits);
}

export function isExpired(coupon, now = new Date()) {
  return now >= coupon.expiresAt;
}
