import { work } from './fake.mjs';

export async function loadPage(parts) {
  const names = Object.keys(parts);
  const results = await Promise.allSettled(names.map((name) => parts[name]()));
  const page = { data: {}, errors: {} };
  results.forEach((result, i) => {
    if (result.status === 'fulfilled') page.data[names[i]] = result.value;
    else page.errors[names[i]] = result.reason.message;
  });
  return page;
}

console.log(await loadPage({
  profile: () => work('Lan', 10),
  ads: () => work('ads', 5, { fail: true }),
}));
