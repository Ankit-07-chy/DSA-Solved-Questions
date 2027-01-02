class Solution {
    public int secondHighest(String s) {
        int first_largest = -1;
        int second_largest = -2;

        int string_len = s.length();
        for(int i = 0; i<string_len; i++){
            char c = s.charAt(i);
            if(Character.isDigit(c)){
                int num = c - '0';
                if(num > first_largest){
                    second_largest = first_largest;
                    first_largest = num;
                }
                else if(num < first_largest && num > second_largest){
                    second_largest = num;
                }
            }
        }
        if(second_largest == -2){
            return -1;
        }
        return second_largest;

    }
}