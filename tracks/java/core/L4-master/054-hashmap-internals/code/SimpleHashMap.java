import java.util.Objects;

/** The core of a hash map: an array of buckets, each holding a linked list of entries. */
public class SimpleHashMap<K, V> {
    private static final class Node<K, V> {
        final K key;
        final int hash;
        V value;
        Node<K, V> next;

        Node(K key, int hash, V value, Node<K, V> next) {
            this.key = key;
            this.hash = hash;
            this.value = value;
            this.next = next;
        }
    }

    private Node<K, V>[] table = newTable(16);
    private int size;

    @SuppressWarnings("unchecked")
    private static <K, V> Node<K, V>[] newTable(int length) {
        return (Node<K, V>[]) new Node<?, ?>[length];
    }

    static int spread(Object key) {
        int hash = Objects.hashCode(key);
        return hash ^ (hash >>> 16);
    }

    public V get(K key) {
        Node<K, V> node = find(key, spread(key));
        return node == null ? null : node.value;
    }

    public void put(K key, V value) {
        int hash = spread(key);
        Node<K, V> node = find(key, hash);
        if (node != null) {
            node.value = value;
            return;
        }
        if (size + 1 > table.length * 3 / 4) {
            resize();
        }
        int bucket = hash & (table.length - 1);
        table[bucket] = new Node<>(key, hash, value, table[bucket]);
        size++;
    }

    private Node<K, V> find(K key, int hash) {
        for (Node<K, V> node = table[hash & (table.length - 1)]; node != null; node = node.next) {
            if (node.hash == hash && Objects.equals(node.key, key)) {
                return node;
            }
        }
        return null;
    }

    private void resize() {
        Node<K, V>[] old = table;
        table = newTable(old.length * 2);
        for (Node<K, V> head : old) {
            for (Node<K, V> node = head; node != null; node = node.next) {
                int bucket = node.hash & (table.length - 1);
                table[bucket] = new Node<>(node.key, node.hash, node.value, table[bucket]);
            }
        }
    }

    public int size() {
        return size;
    }

    int buckets() {
        return table.length;
    }

    int longestChain() {
        int longest = 0;
        for (Node<K, V> head : table) {
            int length = 0;
            for (Node<K, V> node = head; node != null; node = node.next) {
                length++;
            }
            longest = Math.max(longest, length);
        }
        return longest;
    }
}
