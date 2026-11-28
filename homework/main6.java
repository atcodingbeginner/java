import java.util.ArrayList;

public class main6 {
    private ArrayList<Integer> digitList;

    public main6(int num) {
        digitList = new ArrayList<Integer>();
        if (num == 0) {
            digitList.add(Integer.valueOf(0));
        }
        while (num > 0) {
            digitList.add(0, Integer.valueOf(num % 10));
            num /= 10;
        }
    }

    public ArrayList<Integer> getDigitList() {
        return digitList;
    }

    public int getDigitCount() {
        return digitList.size();
    }

    public int getDigitSum() {
        int sum = 0;
        for (int digit : digitList) {
            sum += digit;
        }
        return sum;
    }

    public void displayDigits() {
        System.out.println("Digits: " + digitList);
        System.out.println("Total Digits: " + getDigitCount());
        System.out.println("Sum of Digits: " + getDigitSum());
    }

    public static void main(String[] args) {
        main6 obj1 = new main6(1345);
        obj1.displayDigits();

        System.out.println();

        main6 obj2 = new main6(0);
        obj2.displayDigits();

        System.out.println();

        main6 obj3 = new main6(987654);
        obj3.displayDigits();
    }
}