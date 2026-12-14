import java.util.Arrays;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;

public class ArraysAndHashing {

    static boolean containsDuplicate(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        for (int n : nums) {
            if (!seen.add(n)) {
                return true;
            }
        }
        return false;
    }

    // LeetCode 242 limits input to lowercase English letters, so 26 counters are enough.
    static boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) {
            return false;
        }
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) {
            count[s.charAt(i) - 'a']++;
            count[t.charAt(i) - 'a']--;
        }
        for (int c : count) {
            if (c != 0) {
                return false;
            }
        }
        return true;
    }

    static int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> indexByValue = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            Integer j = indexByValue.get(target - nums[i]);
            if (j != null) {
                return new int[] {j, i};
            }
            indexByValue.put(nums[i], i);
        }
        return new int[0];
    }

    public static void main(String[] args) {
        check(containsDuplicate(new int[] {1, 2, 3, 1}), "containsDuplicate [1,2,3,1]");
        check(!containsDuplicate(new int[] {1, 2, 3}), "containsDuplicate [1,2,3]");
        check(!containsDuplicate(new int[] {}), "containsDuplicate []");
        check(containsDuplicate(new int[] {1, 1}), "containsDuplicate [1,1]");
        check(containsDuplicate(new int[] {1, 2, 3, 3}), "containsDuplicate duplicate at end");

        check(isAnagram("listen", "silent"), "isAnagram listen/silent");
        check(!isAnagram("rat", "car"), "isAnagram rat/car");
        check(!isAnagram("ab", "abc"), "isAnagram ab/abc");
        check(isAnagram("", ""), "isAnagram empty");
        check(!isAnagram("aab", "abb"), "isAnagram same letters, different counts");

        check(Arrays.equals(twoSum(new int[] {2, 7, 11, 15}, 9), new int[] {0, 1}), "twoSum 9");
        check(Arrays.equals(twoSum(new int[] {3, 3}, 6), new int[] {0, 1}), "twoSum duplicates");
        check(Arrays.equals(twoSum(new int[] {-1, -2, -3, -4}, -6), new int[] {1, 3}), "twoSum negatives");
        check(Arrays.equals(twoSum(new int[] {3, 2, 4}, 6), new int[] {1, 2}), "twoSum no self-pairing");
        check(twoSum(new int[] {1, 2}, 10).length == 0, "twoSum no answer");

        System.out.println("Java: all checks passed");
    }

    // A plain check instead of `assert`: `assert` is skipped unless the JVM runs with -ea.
    private static void check(boolean ok, String name) {
        if (!ok) {
            throw new AssertionError("FAIL: " + name);
        }
    }
}
