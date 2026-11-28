package lesson_11;

interface MyInterface{
    public void method1();
    public void method2();
}

class main implements MyInterface{
    public void method1(){
        System.out.println("Intemplation of no 1 ");
}
    public void method2(){
        System.out.println("implementation of method2");
}

public static void main(String args[]){
MyInterface obj = new main();
obj.method1();
obj.method2();
}
}