interface User {
  name: string;
  age: number;
  email?: string;
}

function describe(user: User): string {
  const contact = user.email ?? 'no email';
  return `${user.name} (${user.age}), ${contact}`;
}

console.log(describe({ name: 'Lan', age: 20 }));
console.log(describe({ name: 'Minh', age: 25, email: 'minh@example.com' }));
