function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}

class Stack<T> {
  #items: T[] = [];

  push(item: T): void {
    this.#items.push(item);
  }

  pop(): T | undefined {
    return this.#items.pop();
  }

  get size(): number {
    return this.#items.length;
  }
}

interface Settings {
  theme: string;
  fontSize: number;
}

function update<T extends object>(current: T, changes: Partial<T>): T {
  return { ...current, ...changes };
}

console.log(longest('pen', 'book'), longest([1, 2, 3], [4]));
const stack = new Stack<string>();
stack.push('a');
console.log(stack.pop(), stack.pop(), stack.size);
const settings: Settings = { theme: 'light', fontSize: 14 };
console.log(update(settings, { theme: 'dark' }), settings.theme);
