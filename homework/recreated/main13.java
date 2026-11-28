import java.util.Scanner;

public class main13 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("Print Fibonacci numbers up to: ");
        long limit = input.nextLong();

        if (limit < 0) {
            System.out.println("Enter a number greater than or equal to zero.");
            input.close();
            return;
        }

        long first = 0;
        long second = 1;
        System.out.print("Fibonacci series: ");
        while (first <= limit) {
            System.out.print(first + " ");
            long next = first + second;
            first = second;
            second = next;
        }
        System.out.println();
        input.close();
    }
}
