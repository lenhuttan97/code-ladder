import type { Emitter } from './emitter.ts';

/** Exercise 1: `await` the next event. */
export function waitFor<Events extends object, K extends keyof Events>(
  emitter: Emitter<Events>, name: K,
): Promise<Events[K]> {
  return new Promise((resolve) => {
    emitter.on(name, resolve, { once: true });
  });
}
