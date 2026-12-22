function divideLater(a, b, callback) {
  setTimeout(() => {
    if (b === 0) {
      callback(new Error('cannot divide by zero'));
      return;
    }
    callback(null, a / b);
  }, 5);
}

divideLater(10, 2, (error, result) => console.log(error, result));
divideLater(1, 0, (error, result) => console.log(error.message, result));
