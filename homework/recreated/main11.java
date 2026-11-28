import java.util.Scanner;

class Student {
    private String name;
    private int rollNumber;
    private int age;
    private String grade;

    Student(String name, int rollNumber, int age, String grade) {
        this.name = name;
        this.rollNumber = rollNumber;
        this.age = age;
        this.grade = grade;
    }

    void displayDetails() {
        System.out.println("Student name: " + name);
        System.out.println("Roll number: " + rollNumber);
        System.out.println("Age: " + age);
        System.out.println("Grade: " + grade);
    }
}

public class main11 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("Student name: ");
        String name = input.nextLine();
        System.out.print("Roll number: ");
        int roll = input.nextInt();
        System.out.print("Age: ");
        int age = input.nextInt();
        input.nextLine();
        System.out.print("Grade: ");
        String grade = input.nextLine();

        Student student = new Student(name, roll, age, grade);
        System.out.println("\nStudent Register");
        student.displayDetails();
        input.close();
    }
}
