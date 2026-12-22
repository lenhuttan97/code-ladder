import { Emitter } from '../emitter.ts';

const shop = new Emitter<{ orderPlaced: { orderId: number }; stockLow: string }>();
shop.emit('orderplaced', { orderId: 1 });
shop.emit('orderPlaced', { orderId: '1' });
shop.on('stockLow', (product) => product.toFixed(2));
