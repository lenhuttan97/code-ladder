type Result<T, E = string> =
  | { ok: true; value: T }
  | { ok: false; error: E };

function parsePrice(text: string): Result<number> {
  const value = Number(text);
  if (text.trim() === '' || Number.isNaN(value)) return { ok: false, error: `not a price: ${text}` };
  return { ok: true, value };
}

function mapResult<T, U, E>(result: Result<T, E>, change: (value: T) => U): Result<U, E> {
  return result.ok ? { ok: true, value: change(result.value) } : result;
}

for (const text of ['12', 'abc']) {
  const label = mapResult(parsePrice(text), (price) => `${price * 2} VND`);
  console.log(label.ok ? label.value : label.error);
}
