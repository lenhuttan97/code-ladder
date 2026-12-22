import java.io.IOException;

/** Contract: a known product returns its amount, an unknown one returns 0, failures throw IOException. */
interface StockSource {
    int amount(String product) throws IOException;
}
