import { EventEmitter } from 'node:events';

import { Report } from './app.mjs';

const MAX_CACHED = 50;

export function createApp() {
  const prices = new EventEmitter();
  const cache = new Map();
  prices.on('change', () => cache.clear());

  return {
    prices,
    handle(url) {
      const key = new URL(url, 'http://localhost').pathname;
      let report = cache.get(key);
      if (!report) {
        report = new Report(key);
        cache.set(key, report);
        if (cache.size > MAX_CACHED) cache.delete(cache.keys().next().value);
      }
      return report.rows.length;
    },
  };
}
