import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class Demo {
    static class Version implements Comparable<Version> {
        private final int major;
        private final int minor;

        Version(int major, int minor) {
            this.major = major;
            this.minor = minor;
        }

        @Override
        public int compareTo(Version other) {
            int byMajor = Integer.compare(major, other.major);
            return byMajor != 0 ? byMajor : Integer.compare(minor, other.minor);
        }

        @Override
        public String toString() {
            return major + "." + minor;
        }
    }

    public static void main(String[] args) {
        List<Version> versions = new ArrayList<>(List.of(new Version(1, 10), new Version(2, 0), new Version(1, 9)));
        Collections.sort(versions);
        System.out.println(versions + " mới nhất: " + Collections.max(versions));
        versions.sort(Comparator.reverseOrder());
        System.out.println(versions);
    }
}
