class Solution {
    public int[] twoSum(int[] nums, int target) {
         for (int i=0;i<nums.length;i++)
         {
             for(int j=i+1;j<nums.length;j++)
             {
                 if(nums[i]+nums[j]==target)
                 {
                     return new int[]{i,j};
                 }
             }
         }
         return new int[]{};
    }
    static void main() {
        Solution s=new Solution();
        int[] num={2,3,6,9,6};
        int t=9;
        int[] result=s.twoSum(num,t);
        System.out.println("indices whose element's sum is equal to "+t+" :\n"+Arrays.toString(result));
    }
}