package lesson_10;

class Hillstations{
void location(){
    System.out.println("Location is:");
}
void famousfor(){
    System.out.println("Famous for");
}
}

class Manali extends Hillstations {
    void location(){
        System.out.println("Location isssss:");

    }
    void famousfor(){
    System.out.println("Famous for i dunno somthing");
}
}
class Mussoorie extends Hillstations {
    void location(){
        System.out.println("Location isssss:Uttarkhand");

    }
    void famousfor(){
    System.out.println("Famous for skiing");
}
}
class Gulmarg extends Hillstations {
    void location(){
        System.out.println("Location isssss:the moon");

    }
    void famousfor(){
    System.out.println("Famous for elon musk");
}
}
public class main{
    public static void main(String[] args) {
        Hillstations A = new Hillstations();
        Hillstations M = new Manali();
        Hillstations Mu = new Mussoorie();
        Hillstations G = new Gulmarg();
        
        A.location();
        A.famousfor();

        M.location();
        M.famousfor();

        Mu.location();
        Mu.famousfor();

        G.location();
        G.famousfor();
    }
}