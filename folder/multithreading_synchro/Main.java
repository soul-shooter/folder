package multithreading_synchro;
class Counter {
    int count = 0;
    synchronized void increment() {
        count++;
        System.out.println("Count: " + count);
    }
}

class Worker extends Thread {
    Counter c;
    Worker(Counter c) {
        this.c = c;
    }
    public void run() {
        c.increment();
    }
}

public class Main {
    public static void main(String[] args) {
        Counter c = new Counter();
        Worker t1 = new Worker(c);
        Worker t2 = new Worker(c);
        t1.start();
        t2.start();
    }
}
