console.log('1. order coffee');
setTimeout(() => console.log('4. timer rings'), 0);
Promise.resolve().then(() => console.log('3. promise answers'));
console.log('2. sit down');
