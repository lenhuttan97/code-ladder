type Shape =
  | { kind: 'circle'; radius: number }
  | { kind: 'rectangle'; width: number; height: number };

function area(shape: Shape): number {
  return shape.kind === 'circle' ? Math.PI * shape.radius ** 2 : shape.width * shape.height;
}

function toList(value: string | string[]): string[] {
  return Array.isArray(value) ? value : [value];
}

const SIZES = ['small', 'medium', 'large'] as const;
type Size = (typeof SIZES)[number];

function isSize(text: string): text is Size {
  return (SIZES as readonly string[]).includes(text);
}

console.log(area({ kind: 'circle', radius: 1 }).toFixed(2), area({ kind: 'rectangle', width: 2, height: 3 }));
console.log(toList('a'), toList(['a', 'b']));
console.log(isSize('medium'), isSize('huge'));
