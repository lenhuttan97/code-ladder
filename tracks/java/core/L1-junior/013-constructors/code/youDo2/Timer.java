class Timer {
    int totalSeconds;

    Timer(int minutes, int seconds) {
        this.totalSeconds = minutes * 60 + seconds;
    }

    Timer(int minutes) {
        this(minutes, 0);
    }
}
