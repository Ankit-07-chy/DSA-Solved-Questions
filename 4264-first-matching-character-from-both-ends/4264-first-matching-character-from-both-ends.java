class Solution {
    public int firstMatchingIndex(String s) {
        int i = 0; 
        int length = s.length();
        for(i = 0; i < length; i++){
            if (s.charAt(i) == s.charAt(length - i - 1)){
                return i;
            }

        }
        return -1;
        
    }
}