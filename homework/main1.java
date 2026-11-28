package homework;

public class main1 {
    public static void main(String[] args) {
        SingleTable t1 = new SingleTable(4, 60.0, 74);
        SingleTable t2 = new SingleTable(8, 70.0, 74);
        SingleTable t3 = new SingleTable(12, 75.0, 76);

        CombinedTable c1 = new CombinedTable(t1, t2);
        System.out.println(c1.canSeat(9));          // true
        System.out.println(c1.canSeat(11));         // false
        System.out.println(c1.getDesirability());   // 65.0

        CombinedTable c2 = new CombinedTable(t2, t3);
        System.out.println(c2.canSeat(18));         // true
        System.out.println(c2.getDesirability());   // 62.5

        t2.setViewQuality(80.0);
        System.out.println(c2.getDesirability());   // 67.5
    }
}

class SingleTable {
    private int numSeats;
    private double viewQuality;
    private int height;

    public SingleTable(int numSeats, double viewQuality, int height) {
        this.numSeats = numSeats;
        this.viewQuality = viewQuality;
        this.height = height;
    }

    public int getNumSeats() {
        return numSeats;
    }

    public int getHeight() {
        return height;
    }

    public double getViewQuality() {
        return viewQuality;
    }

    public void setViewQuality(double value) {
        viewQuality = value;
    }
}

class CombinedTable {
    private SingleTable table1;
    private SingleTable table2;

    public CombinedTable(SingleTable t1, SingleTable t2) {
        table1 = t1;
        table2 = t2;
    }

    public boolean canSeat(int people) {
        int maxSeats = table1.getNumSeats() + table2.getNumSeats() - 2;
        return people <= maxSeats;
    }

    public double getDesirability() {
        double averageView = (table1.getViewQuality() + table2.getViewQuality()) / 2.0;
        if (table1.getHeight() == table2.getHeight()) {
            return averageView;
        } else {
            return averageView - 10.0;
        }
    }
}