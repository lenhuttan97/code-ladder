type Listener<T> = (payload: T) => void;

export interface ListenOptions {
  once?: boolean;
  signal?: AbortSignal;
}

/** `Events` maps every event name to the type of its payload. */
export class Emitter<Events extends object> {
  readonly #listeners = new Map<keyof Events, Map<Listener<never>, ListenOptions>>();

  /** Start listening. Returns a function that stops listening. */
  on<K extends keyof Events>(name: K, listener: Listener<Events[K]>, options: ListenOptions = {}): () => void {
    const stop = () => this.off(name, listener);
    if (options.signal?.aborted) return stop;
    let group = this.#listeners.get(name);
    if (!group) this.#listeners.set(name, (group = new Map()));
    group.set(listener, options);
    options.signal?.addEventListener('abort', stop, { once: true });
    return stop;
  }

  off<K extends keyof Events>(name: K, listener: Listener<Events[K]>): void {
    const group = this.#listeners.get(name);
    group?.delete(listener);
    if (group?.size === 0) this.#listeners.delete(name);
  }

  /** Call every listener. One failing listener does not stop the others. */
  emit<K extends keyof Events>(name: K, payload: Events[K]): number {
    const group = [...(this.#listeners.get(name) ?? [])];
    const errors: unknown[] = [];
    for (const [listener, options] of group) {
      if (options.once) this.off(name, listener as Listener<Events[K]>);
      try {
        (listener as Listener<Events[K]>)(payload);
      } catch (error) {
        errors.push(error);
      }
    }
    if (errors.length > 0) throw new AggregateError(errors, `${errors.length} listener(s) of "${String(name)}" failed`);
    return group.length;
  }

  listenerCount(name: keyof Events): number {
    return this.#listeners.get(name)?.size ?? 0;
  }
}
