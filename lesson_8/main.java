package lesson_8;
class Student{
    int id;
    String name;
    float stipend;

    Student(){}
    Student(int id,String name){
        this.id = id;
        this.name = name;
    }
    Student(int id,String name, float stipend){
        this.id = id;
        this.name = name;
        this.stipend = stipend;
    }
    void displayDetail(){
        System.out.println(this.id + " | " + this.name + " | " + this.stipend);       
    }
}
class Main{
    public static void main(String[] args) {
        Student st1 = new Student();
        Student st2 = new Student(45,"Aashish");
        Student st3 = new Student(234,"cody",10000);

        st1.displayDetail();
        st2.displayDetail();
        st3.displayDetail();
    }
}