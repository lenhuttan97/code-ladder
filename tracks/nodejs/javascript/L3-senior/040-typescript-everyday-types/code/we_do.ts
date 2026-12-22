type LoadState =
  | { status: 'loading' }
  | { status: 'success'; items: string[] }
  | { status: 'error'; message: string };

function render(state: LoadState): string {
  if (state.status === 'loading') return 'Loading...';
  if (state.status === 'error') return `Error: ${state.message}`;
  return state.items.length === 0 ? 'Nothing here' : state.items.join(', ');
}

console.log(render({ status: 'loading' }));
console.log(render({ status: 'success', items: [] }));
console.log(render({ status: 'success', items: ['pen', 'book'] }));
console.log(render({ status: 'error', message: 'offline' }));
