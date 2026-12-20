class Solution {
    public int calculateScore(String word, String chars, int[] limits) {
        int final_score = 0; // to calculate full score it will be return at end
        Map<Character, Integer> map = new HashMap<>();
        for (int i = 0; i < word.length(); i++) {
            char c = word.charAt(i);
            map.put(c,map.getOrDefault(c,0) + 1);
        }

        for (int i = 0; i < limits.length; i++) {
            char c = chars.charAt(i);
            final_score += Math.min(map.getOrDefault(c,0), limits[i]);
        }

        return final_score;

    }
}

// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna