class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        Map<Integer, Integer> map = new HashMap<>();

        for(int i = 0; i<nums.length; i++){
            map.put(nums[i],i);
        }

        for(int i =0; i<operations.length; i++){
            int curr = operations[i][0];
            int new_ele = operations[i][1];

            int idx = map.get(curr);
            nums[idx] = new_ele;
            map.remove(curr);
            map.put(new_ele,idx);
        }

        return nums;
    }
}