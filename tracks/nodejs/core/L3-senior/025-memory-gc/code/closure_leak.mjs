import { Session } from './samples/objects.mjs';
import { countObjects } from './snapshot.mjs';

const live = async () => (await countObjects()).get('Session')?.count ?? 0;

function leaky() {
  const session = new Session(1);
  const timer = setInterval(() => session.history.length, 60_000);
  timer.unref();
}
for (let i = 0; i < 100; i++) leaky();
console.log('timer keeps them alive:', await live());

function clean() {
  const session = new Session(2);
  const timer = setInterval(() => session.history.length, 60_000);
  clearInterval(timer);
}
for (let i = 0; i < 100; i++) clean();
console.log('after 100 clean ones, still:', await live());
