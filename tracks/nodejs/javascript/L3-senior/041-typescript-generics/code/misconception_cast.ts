function parseAs<T>(text: string): T {
  return JSON.parse(text) as T;
}

const user = parseAs<{ name: string }>('{"title": "Lan"}');
console.log(user.name);
