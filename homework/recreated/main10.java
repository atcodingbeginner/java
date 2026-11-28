import java.util.Scanner;

class Calculator {
    double add(double a, double b) { return a + b; }
    double subtract(double a, double b) { return a - b; }
    double multiply(double a, double b) { return a * b; }

    double divide(double a, double b) {
        if (b == 0) {
            throw new ArithmeticException("Cannot divide by zero.");
        }
        return a / b;
    }
}

public class main10 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        Calculator calculator = new Calculator();
        System.out.print("First number: ");
        double a = input.nextDouble();
        System.out.print("Operator (+, -, *, /): ");
        char operator = input.next().charAt(0);
        System.out.print("Second number: ");
        double b = input.nextDouble();
        double result;

        try {
            switch (operator) {
                case '+': result = calculator.add(a, b); break;
                case '-': result = calculator.subtract(a, b); break;
                case '*': result = calculator.multiply(a, b); break;
                case '/': result = calculator.divide(a, b); break;
                default:
                    System.out.println("Choose +, -, *, or /.");
                    input.close();
                    return;
            }
            System.out.println("Result: " + result);
        } catch (ArithmeticException error) {
            System.out.println(error.getMessage());
        }
        input.close();
    }
}
