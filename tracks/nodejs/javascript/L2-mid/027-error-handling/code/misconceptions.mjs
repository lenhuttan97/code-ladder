function saveQuietly(data) {
  try {
    data.items.push('new');
  } catch {
    // ignored
  }
  return 'saved';
}
console.log('empty catch says:', saveQuietly({}));

try {
  throw 'just text';
} catch (error) {
  console.log('thrown string has no message or stack:', error.message, error.stack);
}

function confusing() {
  try {
    return 'from try';
  } finally {
    return 'from finally';
  }
}
console.log(confusing());

try {
  setTimeout(() => console.log('the callback runs later, outside try'), 0);
} catch {
  console.log('never reached');
}
