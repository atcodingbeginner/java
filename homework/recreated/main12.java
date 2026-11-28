import java.util.Scanner;

public class main12 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("Enter a non-negative whole number: ");
        long number = input.nextLong();

        if (number < 0) {
            System.out.println("Please enter a non-negative number.");
            input.close();
            return;
        }

        long rotated = number;
        if (number >= 10) {
            long remaining = number / 10;
            long lastDigit = number % 10;
            long place = 1;
            while (place <= remaining) {
                place *= 10;
            }
            rotated = lastDigit * place + remaining;
        }

        System.out.println("Rotated number: " + rotated);
        input.close();
    }
}
