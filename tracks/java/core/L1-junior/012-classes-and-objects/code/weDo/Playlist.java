class Playlist {
    String name;
    int count;
    int totalSeconds;

    void add(int seconds) {
        count++;
        totalSeconds += seconds;
    }

    int minutes() {
        return totalSeconds / 60;
    }
}
