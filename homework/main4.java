package homework;

public class main4 {
    public static void main(String[] args) {
        CashRegister reg1 = new CashRegister();
        reg1.recordPurchase(29.50);
        reg1.recordPurchase(9.25);
        System.out.println(reg1.getItemCount());

        CashRegister reg2 = new CashRegister();
        reg2.recordPurchase(15.00);
        reg2.recordPurchase(4.50);
        reg2.recordPurchase(12.00);

        CashRegister[] registers = { reg1, reg2 };
        System.out.println(CashRegister.countTotal(registers));
    }
}

class CashRegister {
    private double purchase;
    private double payment;
    private int itemCount;

    public CashRegister() {
        purchase = 0;
        payment = 0;
        itemCount = 0;
    }

    public void recordPurchase(double amount) {
        purchase += amount;
        itemCount++;
    }

    public void receivePayment(double amount) {
        payment += amount;
    }

    public double giveChange() {
        double change = payment - purchase;
        purchase = 0;
        payment = 0;
        itemCount = 0;
        return change;
    }

    public int getItemCount() {
        return itemCount;
    }

    public static int countTotal(CashRegister[] registers) {
        int totalItems = 0;
        for (CashRegister r : registers) {
            totalItems += r.getItemCount();
        }
        return totalItems;
    }

    public String toString() {
        return "CashRegister[purchase=" + purchase + ", payment=" + payment + ", itemCount=" + itemCount + "]";
    }
}