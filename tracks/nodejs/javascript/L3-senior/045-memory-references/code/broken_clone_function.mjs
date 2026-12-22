try {
  structuredClone({ name: 'pen', print() {} });
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
