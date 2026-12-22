const team = {
  name: 'Đội A',
  members: ['Lan', 'Minh'],
  list() {
    return this.members.map((member) => `${member} (${this.name})`);
  },
};

console.log(team.list());
