class Animal {
  constructor(name) {
    this.name = name;
  }

  hello() {
    return `Tôi là ${this.name}`;
  }
}

class NoSuper extends Animal {
  constructor(name) {
    this.name = name;
  }
}

function attempt(label, action) {
  try {
    console.log(`${label}:`, action());
  } catch (error) {
    console.log(`${label}: ${error.name}: ${error.message}`);
  }
}

attempt('no super()', () => new NoSuper('Rex'));
attempt('no new', () => Animal('Rex'));
attempt('method taken out', () => {
  const { hello } = new Animal('Rex');
  return hello();
});
attempt('static on an instance', () => {
  class Tools {
    static build() {
      return 'ok';
    }
  }
  return new Tools().build();
});
