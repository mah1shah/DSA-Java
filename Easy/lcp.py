class Solution {
    public String longestCommonPrefix(String[] strs) {
          if (strs.length == 0 || strs == null) {
            return "";
        }
        String prefix = strs[0];
        for (int i = 1; i < strs.length; i++) {
            while (!strs[i].startsWith(prefix)) {
                prefix = prefix.substring(0, prefix.length() - 1);
                if (prefix.isEmpty()) {
                    return "";
                }
            }
        }
        return prefix;
    }
}
class m2
{
    static void main() {
        Solution l=new Solution();
        String[] s={"sea","dog"};
        String r=l.longestCommonPrefix(s);
        System.out.println(r);
    }
}