import { EventEmitter } from 'node:events';

export class Report {
  constructor(id) {
    this.id = id;
    this.rows = Array.from({ length: 200 }, (_, n) => ({ n }));
  }
}

/** The app under investigation. It works, and it leaks in two places. */
export function createLeakyApp() {
  const prices = new EventEmitter();
  prices.setMaxListeners(0);
  const cache = new Map();

  return {
    prices,
    handle(url) {
      const report = new Report(url);
      cache.set(url, report);
      prices.on('change', () => { report.stale = true; });
      return report.rows.length;
    },
  };
}
