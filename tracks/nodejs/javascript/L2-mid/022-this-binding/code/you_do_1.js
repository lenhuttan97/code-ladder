const player = {
  score: 10,
  read() {
    return this.score;
  },
};
const other = { score: 99, read: player.read };

console.log(player.read(), other.read(), player.read.call({ score: 7 }));
