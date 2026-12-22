import { createApp } from '../server.mjs';

const { server, shutdown } = createApp();
for (const signal of ['SIGTERM', 'SIGINT']) {
  process.on(signal, async () => {
    await shutdown({ drainMs: 50 });
    process.exitCode = 0;
  });
}
server.listen(Number(process.env.PORT ?? 0), () => console.log(`port ${server.address().port}`));
