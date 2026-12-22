interface Payment {
  kind: 'cash' | 'card';
  received?: number;
  last4?: string;
}

const nonsense: Payment = { kind: 'cash', last4: '4242' };

function label(payment: Payment): string {
  return payment.kind === 'card' ? payment.last4.padStart(8, '*') : 'cash';
}

label(nonsense);
