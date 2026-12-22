/** Exercise 1: a cache that is limited in time and in size. */
export class TtlCache {
  #items = new Map();
  #ttlMs;
  #max;
  #clock;

  constructor({ ttlMs, max, clock = Date.now }) {
    this.#ttlMs = ttlMs;
    this.#max = max;
    this.#clock = clock;
  }

  get(key) {
    const item = this.#items.get(key);
    if (!item) return undefined;
    if (this.#clock() >= item.expires) {
      this.#items.delete(key);
      return undefined;
    }
    return item.value;
  }

  set(key, value) {
    this.#items.delete(key);
    this.#items.set(key, { value, expires: this.#clock() + this.#ttlMs });
    if (this.#items.size > this.#max) this.#items.delete(this.#items.keys().next().value);
  }

  get size() {
    return this.#items.size;
  }
}
