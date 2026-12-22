import { buildReport, sample } from '../report.mjs';

const { orders, customers } = sample(20_000, 5_000);
const lines = buildReport(orders, customers);
JSON.stringify(lines);
