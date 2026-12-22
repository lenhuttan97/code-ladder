interface User {
  id: number;
  name: string;
}

function isUser(value: unknown): value is User {
  return (
    typeof value === 'object' && value !== null &&
    'id' in value && typeof value.id === 'number' &&
    'name' in value && typeof value.name === 'string'
  );
}

for (const text of ['{"id": 1, "name": "Lan"}', '{"id": "1"}', 'null']) {
  const data: unknown = JSON.parse(text);
  console.log(isUser(data) ? `user ${data.name}` : 'not a user');
}
