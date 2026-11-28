interface Introducible {
    void introduce();
}

class Person implements Introducible {
    private String name;

    Person(String name) {
        this.name = name;
    }

    String getName() {
        return name;
    }

    @Override
    public void introduce() {
        System.out.println("Hi, my name is " + name + ".");
    }

    void introduce(String hobby) {
        System.out.println("Hi, my name is " + name + " and I enjoy " + hobby + ".");
    }
}

class Student extends Person {
    Student(String name) {
        super(name);
    }

    @Override
    public void introduce() {
        System.out.println("Hi, my name is " + getName() + " and I am a student.");
    }
}

public class main9 {
    public static void main(String[] args) {
        Person person = new Person("Aarav");
        person.introduce();
        person.introduce("coding");

        Person student = new Student("Mira");
        student.introduce();
    }
}
