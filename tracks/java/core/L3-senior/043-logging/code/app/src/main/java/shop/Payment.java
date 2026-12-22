package shop;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

class Payment {
    private static final Logger log = LoggerFactory.getLogger(Payment.class);

    void charge(int orderId, String cardNumber, int amount) {
        log.debug("charging order {} on card {}", orderId, mask(cardNumber));
        if (amount > 50_000) {
            throw new IllegalStateException("limit exceeded");
        }
    }

    static String mask(String cardNumber) {
        return "****" + cardNumber.substring(cardNumber.length() - 4);
    }
}
