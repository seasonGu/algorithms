package org.example;

import java.util.HashSet;
import java.util.Set;

public class LongestConsecutive {
    public int longestConsecutive(int[] nums) {
        if (nums == null || nums.length == 0) {
            return 0;
        }

        int longest = 0;
        Set<Integer> set = new HashSet<>();
        for (int num : nums) {
            set.add(num);
        }

        for(int num : set) {
            if(!set.contains(num - 1)) {
                int currNum = num;
                int currCount = 1;
                while (set.contains(currNum + 1)) {
                    currNum++;
                    currCount++;
                }
                longest = Math.max(longest, currCount);
            }
        }
        return longest;
    }
}
