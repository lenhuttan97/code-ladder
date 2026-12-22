const stopwatch = {
  ticks: 0,
  start(run) {
    run(() => {
      this.ticks += 1;
    });
  },
};

stopwatch.start((tick) => {
  tick();
  tick();
});
console.log(stopwatch.ticks);
