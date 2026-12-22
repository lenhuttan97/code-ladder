function shout(value: string | number): string {
  return value.toUpperCase();
}

type Size = 'small' | 'large';
const picked = { size: 'small' };
const size: Size = picked.size;

shout('a');
