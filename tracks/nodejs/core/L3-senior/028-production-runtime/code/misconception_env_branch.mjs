function handleError(error, env) {
  if (env === 'production') return { status: 500, body: 'Something went wrong' };
  return { status: 500, body: error.stack.split('\n')[0] };
}

const error = new Error('connect failed for postgresql://app:s3cret@db');
for (const env of ['production', 'Production', undefined]) console.log(env, '->', handleError(error, env).body);
