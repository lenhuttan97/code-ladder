import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class Catalog {
    private final Map<String, Item> itemsById = new LinkedHashMap<>();

    public boolean add(Item item) {
        return itemsById.putIfAbsent(item.getId(), item) == null;
    }

    public Item find(String id) {
        return itemsById.get(id);
    }

    public List<Item> search(String text) {
        List<Item> found = new ArrayList<>();
        for (Item item : itemsById.values()) {
            if (item.getTitle().toLowerCase().contains(text.toLowerCase())) {
                found.add(item);
            }
        }
        return found;
    }

    public boolean borrow(String id) {
        Item item = find(id);
        return item != null && item.borrow();
    }

    public int size() {
        return itemsById.size();
    }
}
