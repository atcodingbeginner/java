import java.util.Scanner;

public class main14 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("How many ratings were submitted? ");
        int count = input.nextInt();

        if (count <= 0) {
            System.out.println("Enter at least one rating.");
            input.close();
            return;
        }

        int total = 0;
        for (int i = 1; i <= count; i++) {
            System.out.print("Rating " + i + " (1 to 5): ");
            int rating = input.nextInt();
            if (rating < 1 || rating > 5) {
                System.out.println("Ratings must be from 1 to 5.");
                input.close();
                return;
            }
            total += rating;
        }

        double average = (double) total / count;
        System.out.printf("Average movie rating: %.1f out of 5%n", average);
        input.close();
    }
}
