class NotFoundError extends Error {
  name = 'NotFoundError';
}

function findUser(users, id) {
  const user = users.find((candidate) => candidate.id === id);
  if (!user) {
    throw new NotFoundError(`no user with id ${id}`);
  }
  return user;
}

function userName(users, id) {
  try {
    return findUser(users, id).name;
  } catch (error) {
    if (error instanceof NotFoundError) {
      return 'Khách';
    }
    throw error;
  }
}

console.log(userName([{ id: 1, name: 'Lan' }], 1), userName([], 1));
