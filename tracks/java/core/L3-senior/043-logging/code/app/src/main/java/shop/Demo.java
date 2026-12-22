package shop;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.slf4j.MDC;

public class Demo {
    private static final Logger log = LoggerFactory.getLogger(Demo.class);

    public static void main(String[] args) {
        MDC.put("requestId", "r-17");
        try {
            log.debug("not shown: the root level is INFO");
            log.info("order {} received, {} items", 42, 3);
            new Payment().charge(42, "4111111111111234", 90_000);
        } catch (IllegalStateException error) {
            log.error("order {} failed", 42, error);
        } finally {
            MDC.clear();
        }
    }
}
