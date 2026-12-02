class Solution {
    public boolean hasDuplicate(int[] nums) {
        Map<Integer, Integer> hashMap = new HashMap<>();
        for(int number: nums){
            if(hashMap.get(number) == null){
                hashMap.put(number,0);
            }else{
                return true;
            }
        }
        return false;
    }
}