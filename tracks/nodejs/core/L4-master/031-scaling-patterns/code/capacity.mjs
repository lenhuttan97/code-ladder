export function instancesNeeded({ requestsPerSecond, cpuMs, targetLoad = 0.6 }) {
  const perInstance = (1000 / cpuMs) * targetLoad;
  return Math.ceil(requestsPerSecond / perInstance) + 1;
}

console.log('2 ms of CPU: ', instancesNeeded({ requestsPerSecond: 1000, cpuMs: 2 }));
console.log('20 ms of CPU:', instancesNeeded({ requestsPerSecond: 1000, cpuMs: 20 }));
