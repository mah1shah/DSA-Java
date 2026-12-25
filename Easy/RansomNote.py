class Solution {
    public boolean canConstruct(String ransomNote, String magazine) {
        int[] f=new int[26];
        for(int i=0;i<magazine.length();i++)
        {
            char ch=magazine.charAt(i);
            f[ch-'a']++;
        }
        for(int i=0;i<ransomNote.length();i++)
        {
            char ch=ransomNote.charAt(i);
            f[ch-'a']--;
            if(f[ch-'a']<0)
                return false;
        }
        return true;
    }
}
class run2
{
    static void main() {
        String ransomNote="aa";
        String magazine="ab";
        Solution s=new Solution();
        boolean res=s.canConstruct(ransomNote,magazine);
        System.out.println(res);
    }
}