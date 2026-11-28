package lesson_10;
abstract class Objects{
    abstract void showShape();

    public void shape(){
        System.out.println("im abstract boi");
    }
}

class Sphere extends Object {
    void showShape(){
        System.out.println("sphere");
    }
}


class Cuboid extends Object {
    void showShape(){
        System.out.println("scuboid boi");
    }
}

class prism extends Object {
    void showShape(){
        System.out.println("rainbow");
    }
}

class square extends Object {
    void showShape(){
        System.out.println("Square boi");
    }
}

public class main2 {

    public static void main(String[] args) {
        Object obj = new Sphere();
        obj.shape();
        obj.showShape();
    }
}