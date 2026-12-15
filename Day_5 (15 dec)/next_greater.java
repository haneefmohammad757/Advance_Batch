import java.util.*;
public class next_greater {
    public static int[] nextGreaterElement(int[] nums1, int[] nums2) {
        int[] stack = new int[nums2.length];
        int top = -1, max = Integer.MIN_VALUE;
        for(int i = 0; i < nums2.length; i++){
            if (nums2[i] > max) {
                max = nums2[i];
            }
        }
        int[] freq = new int[max + 1];
        for (int i = nums2.length - 1; i >=0; i--) {
            int s = nums2[i];
            while (top >=0 && stack[top] <= s) {
                top--;
            }
            freq[s] = top == -1 ? -1:stack[top];
            top++;
            stack[top] = s;
        }
        int[] res = new int[nums1.length];
        for (int i = 0; i < nums1.length; i++) {
            res[i] = freq[nums1[i]];
        }
        return res;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] nums1 = new int[n];
        for (int i = 0; i < n; i++) {
            nums1[i] = sc.nextInt();
        }
        int m = sc.nextInt();
        int[] nums2 = new int[m];
        for (int i = 0; i < m; i++) {
            nums2[i] = sc.nextInt();
        }
        
        int[] res = new next_greater().nextGreaterElement(nums1, nums2);
        for (int i = 0; i < res.length; i++) {
            System.out.print(res[i] + " ");
        }
        sc.close();
    }
}

