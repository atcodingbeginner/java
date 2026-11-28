import java.util.Scanner;

public class main16 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("Enter a year: ");
        int year = input.nextInt();
        boolean leap = (year % 400 == 0) || (year % 4 == 0 && year % 100 != 0);
        String result = leap ? "is a leap year." : "is not a leap year.";
        System.out.println(year + " " + result);
        input.close();
    }
}
