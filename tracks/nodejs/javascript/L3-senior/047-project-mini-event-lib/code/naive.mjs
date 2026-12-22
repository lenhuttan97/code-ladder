class NaiveEmitter {
  listeners = {};
  on(name, listener) { (this.listeners[name] ??= []).push(listener); }
  off(name, listener) { this.listeners[name].splice(this.listeners[name].indexOf(listener), 1); }
  emit(name, payload) { this.listeners[name]?.forEach((listener) => listener(payload)); }
}

const calls = [];
const emitter = new NaiveEmitter();
const first = () => { calls.push('first'); emitter.off('x', first); };
emitter.on('x', first);
emitter.on('x', () => calls.push('second'));
emitter.on('x', () => calls.push('third'));
emitter.emit('x');
console.log(calls);

emitter.on('y', () => { throw new Error('mail server down'); });
emitter.on('y', () => calls.push('never reached'));
try {
  emitter.emit('y');
} catch (error) {
  console.log(error.message, '|', calls.at(-1));
}
