import { Session } from './samples/objects.mjs';
import { countObjects, growth } from './snapshot.mjs';

const sessions = new Map();
function handleRequest(id) {
  const session = new Session(id);
  sessions.set(id, session);
  return session.id;
}

handleRequest(0);
const before = await countObjects();
for (let id = 1; id <= 1000; id++) handleRequest(id);
const after = await countObjects();

console.log(growth(before, after, 2));
sessions.clear();
console.log('after clear:', (await countObjects()).get('Session')?.count ?? 0);
