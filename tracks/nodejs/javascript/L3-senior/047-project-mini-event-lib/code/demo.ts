import { Emitter } from './emitter.ts';

interface ShopEvents {
  orderPlaced: { orderId: number; total: number };
  stockLow: string;
}

const shop = new Emitter<ShopEvents>();
const stopMail = shop.on('orderPlaced', ({ orderId }) => console.log(`mail: order ${orderId}`));
shop.on('orderPlaced', ({ total }) => console.log(`stats: +${total}`));
shop.on('stockLow', (product) => console.log(`first warning: ${product}`), { once: true });

shop.emit('orderPlaced', { orderId: 1, total: 30 });
stopMail();
shop.emit('orderPlaced', { orderId: 2, total: 5 });
console.log('called:', shop.emit('stockLow', 'pen'), shop.emit('stockLow', 'pen'));
