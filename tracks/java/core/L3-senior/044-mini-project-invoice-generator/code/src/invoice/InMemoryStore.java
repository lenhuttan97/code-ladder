package invoice;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

final class InMemoryStore implements InvoiceStore {
    private final Map<Integer, Integer> sequences = new HashMap<>();
    final List<Invoice> saved = new ArrayList<>();

    public int nextSequence(int year) {
        return sequences.merge(year, 1, Integer::sum);
    }

    public void save(Invoice invoice) {
        saved.add(invoice);
    }
}
