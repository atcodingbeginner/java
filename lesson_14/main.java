package lesson_14;
class Animal {
    private String name; 
    private int age;

    public Animal(String name, int age) {
        this.name = name;
        this.age = age;
    }
    public String getName() { return name; }
    public int getAge() { return age; }
    public void makeSound() {
        System.out.println("de animal makes a sound");
    }


class Dog extends Animal{
    private String breed;
     public Dog(String name, int age, String breed) {
        super(name, age);
        this.breed = breed;
}
    public String getBreed() { return breed;}
    @Override 
    public void makeSound() {
        System.out.println("the dog do de bark bark");
    }
}
class Cat extends Animal{
    private boolean isIndoor;
     public Cat(String name, int age, boolean isIndoor) {
        super(name, age);
        this.isIndoor = isIndoor;
}
    public boolean isIndoor() { return isIndoor;}
    @Override 
    public void makeSound() {
        System.out.println("meow mewo");
    }
}

public class main{
    public static void main(String[] args){
        Dog d = new Dog("bud", 3, "Labrador");
        Cat c = new Cat("kitty ", 2, true);

        System.out.println(d.getName()+ " - " + d.getAge() + " - " + d.getBreed());
        d.makeSound();

        System.out.println(c.getName()+ " - " +c.getAge()+ " - inddorr: " + c.getisIndoor());
        c.makeSound();
    }}
}
