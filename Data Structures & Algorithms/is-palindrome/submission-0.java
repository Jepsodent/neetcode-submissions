class Solution {
    public boolean isPalindrome(String s) {
        StringBuilder cleaned = new StringBuilder();
        for (char c : s.toCharArray()){
            if(Character.isLetterOrDigit(c)){
                cleaned.append(Character.toLowerCase(c));
            }
        }
        int counterForward = 0;
        int counterBackward = cleaned.length() - 1; 
        while(counterForward <= counterBackward){
            if(cleaned.charAt(counterForward) != cleaned.charAt(counterBackward)){
                return false; 
            }
            counterForward++;
            counterBackward--;
        }  
        return true; 
    }
}
