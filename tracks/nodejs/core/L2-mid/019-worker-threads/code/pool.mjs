// module: a small worker pool
import { Worker } from 'node:worker_threads';

export class WorkerPool {
  #file;
  #idle = [];
  #queue = [];
  #all = new Set();
  #closed = false;

  constructor(file, size) {
    this.#file = file;
    for (let i = 0; i < size; i += 1) {
      this.#addWorker();
    }
  }

  run(data) {
    if (this.#closed) {
      return Promise.reject(new Error('the pool is closed'));
    }
    return new Promise((resolve, reject) => {
      this.#queue.push({ data, resolve, reject });
      this.#next();
    });
  }

  async close() {
    this.#closed = true;
    await Promise.all([...this.#all].map((worker) => worker.terminate()));
  }

  #addWorker() {
    const worker = new Worker(this.#file);
    worker.on('message', (result) => {
      worker.job.resolve(result);
      worker.job = null;
      this.#idle.push(worker);
      this.#next();
    });
    worker.on('error', (error) => {
      worker.job?.reject(error);
      this.#all.delete(worker);
      this.#addWorker();
    });
    this.#all.add(worker);
    this.#idle.push(worker);
    this.#next();
  }

  #next() {
    if (this.#queue.length === 0 || this.#idle.length === 0) {
      return;
    }
    const worker = this.#idle.pop();
    worker.job = this.#queue.shift();
    worker.postMessage(worker.job.data);
  }
}
