package lesson_11;
import java.util.Scanner; 
public class main2{
    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);
        try {
        System.out.println("enter smth ");
        int x = sc.nextInt();
        int y = sc.nextInt();
        int z = sc.nextInt();
        System.out.println(x + "/" + y + "=" + z);
        }catch (ArithmeticException ex){
            System.out.println("---ctch boi---");
            System.out.println(ex.toString());
        }finally{ 
            System.out.println("finaaaaallllllyyy");
            sc.close();
        }
    }
}