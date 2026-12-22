type Payment =
  | { kind: 'cash'; received: number }
  | { kind: 'card'; last4: string }
  | { kind: 'transfer'; bank: string; reference: string };

function describe(payment: Payment): string {
  switch (payment.kind) {
    case 'cash':
      return `cash, received ${payment.received}`;
    case 'card':
      return `card ending in ${payment.last4}`;
    case 'transfer':
      return `${payment.bank} transfer ${payment.reference}`;
    default:
      return assertNever(payment);
  }
}

function assertNever(value: never): never {
  throw new Error(`unexpected value: ${JSON.stringify(value)}`);
}

console.log(describe({ kind: 'cash', received: 50 }));
console.log(describe({ kind: 'card', last4: '4242' }));
