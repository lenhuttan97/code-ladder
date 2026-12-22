package shop;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Misconceptions {
    private static final Logger log = LoggerFactory.getLogger(Misconceptions.class);
    private static int calls = 0;

    static String expensive() {
        calls++;
        return "big report";
    }

    public static void main(String[] args) {
        log.debug("report: " + expensive());
        log.debug("report: {}", expensive());
        System.out.println("built although DEBUG is off: " + calls + " times");
        log.atDebug().addArgument(() -> expensive()).log("report: {}");
        System.out.println("with a supplier, still: " + calls + " times");

        Exception error = new IllegalStateException("disk full");
        log.error("save failed: {}", error.getMessage());
        log.error("save failed", error);

        String userName = "lan\nERROR Payment [r-1] fake line";
        log.info("login by {}", userName);
        log.info("login by {}", userName.replaceAll("[\\r\\n]", "_"));
    }
}
