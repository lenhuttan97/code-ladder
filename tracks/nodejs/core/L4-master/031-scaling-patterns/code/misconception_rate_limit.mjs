class Limiter {
  #used = 0;
  allow() {
    return ++this.#used <= 100;
  }
}

const instances = Array.from({ length: 4 }, () => new Limiter());
let allowed = 0;
for (let request = 0; request < 1000; request++) {
  if (instances[request % instances.length].allow()) allowed += 1;
}
console.log('limit is 100, allowed:', allowed);
