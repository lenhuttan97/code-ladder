type Payment =
  | { kind: 'cash'; received: number }
  | { kind: 'card'; last4: string }
  | { kind: 'voucher'; code: string };

function describe(payment: Payment): string {
  switch (payment.kind) {
    case 'cash':
      return `cash, received ${payment.received}`;
    case 'card':
      return `card ending in ${payment.last4}`;
    default:
      return assertNever(payment);
  }
}

function assertNever(value: never): never {
  throw new Error(`unexpected value: ${JSON.stringify(value)}`);
}

describe({ kind: 'voucher', code: 'XMAS' });
