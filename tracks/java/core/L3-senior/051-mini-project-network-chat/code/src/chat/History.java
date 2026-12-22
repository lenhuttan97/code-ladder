package chat;

import java.util.List;

interface History {
    void add(String line);

    List<String> last(int count);
}
