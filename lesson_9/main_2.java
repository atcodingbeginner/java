class Parent{
    public void sayHello(){
        System.out.println("hellllllllllooooooooo");
    }
}
class Child extends Parent{
    public void sayHello(){
        System.out.println("Hello from Child");
    }
}

class Main {
    public static void main(String[] args) {
        Parent p = new Child();
        p.sayHello();
    }
}