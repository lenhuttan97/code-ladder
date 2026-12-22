const notes = new WeakMap();

function addNote(user, text) {
  notes.set(user, text);
}

const lan = { name: 'Lan' };
addNote(lan, 'khách quen');
console.log(notes.get(lan), notes.has({ name: 'Lan' }), Object.keys(lan));
console.log('cannot be listed:', notes.size, typeof notes.forEach);
