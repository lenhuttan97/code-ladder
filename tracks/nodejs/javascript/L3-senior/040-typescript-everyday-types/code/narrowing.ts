type Id = string | number;

function formatId(id: Id): string {
  if (typeof id === 'number') {
    return id.toString().padStart(4, '0');
  }
  return id.trim().toUpperCase();
}

function firstWord(text: string | null): string {
  if (text === null) return '(none)';
  return text.split(' ')[0] ?? '';
}

console.log(formatId(7), formatId(' ab1 '));
console.log(firstWord('hello world'), firstWord(null), JSON.stringify(firstWord('')));
