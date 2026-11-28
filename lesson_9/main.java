package lesson_9;
class Student {
    private String name;
    
    public String getName(){
        return name;
    }

    public void setName(String name) {
        this.name = name;
    
    }
}
    public class main {
        public static void main(String[] args) {
            Student s = new Student();
            s.setName("AAshish @Student");
            System.out.println(s.getName());
        }
    }
