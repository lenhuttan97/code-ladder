// module: reusable graceful shutdown
export function setUpShutdown({ server, cleanUp = async () => {}, timeout = 10_000, log = console.log }) {
  let stopping = false;

  async function stop(reason, exitCode) {
    if (stopping) {
      return;
    }
    stopping = true;
    log(`stopping: ${reason}`);
    setTimeout(() => {
      log('took too long, forcing exit');
      process.exit(1);
    }, timeout).unref();

    const sweep = setInterval(() => server.closeIdleConnections(), 50);
    await new Promise((resolve) => server.close(resolve));
    clearInterval(sweep);
    await cleanUp();
    log('stopped cleanly');
    process.exitCode = exitCode;
  }

  process.on('SIGTERM', () => stop('SIGTERM', 0));
  process.on('SIGINT', () => stop('SIGINT', 0));
  process.on('uncaughtException', (error) => stop(`uncaught ${error.message}`, 1));
}
