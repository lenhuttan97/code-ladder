function divideLater(a, b) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (b === 0) {
        reject(new Error('cannot divide by zero'));
        return;
      }
      resolve(a / b);
    }, 5);
  });
}

divideLater(100, 5)
  .then((result) => divideLater(result, 2))
  .then((result) => console.log(result));

divideLater(1, 0).catch((error) => console.log(error.message));
