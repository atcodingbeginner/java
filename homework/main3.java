package homework;

public class main3 {
    public static void main(String[] args) {
        Game g1 = new Game();
        System.out.println(g1.getScore());
        System.out.println(g1.playManyTimes(4));
    }
}

class Level {
    private boolean goalReached;
    private int points;

    public Level(boolean goalReached, int points) {
        this.goalReached = goalReached;
        this.points = points;
    }

    public boolean goalReached() {
        return goalReached;
    }

    public int getPoints() {
        return points;
    }
}

class Game {
    private Level levelOne;
    private Level levelTwo;
    private Level levelThree;
    private boolean bonus;

    public Game() {
        levelOne = new Level(true, 200);
        levelTwo = new Level(true, 100);
        levelThree = new Level(false, 500);
        bonus = true;
    }

    public boolean isBonus() {
        return bonus;
    }

    public void play() {
        int pts1 = (int) (Math.random() * 3 + 1) * 100;
        int pts2 = (int) (Math.random() * 3 + 1) * 100;
        int pts3 = (int) (Math.random() * 3 + 1) * 100;
        boolean r1 = Math.random() < 0.8;
        boolean r2 = r1 && Math.random() < 0.6;
        boolean r3 = r2 && Math.random() < 0.4;
        levelOne = new Level(r1, pts1);
        levelTwo = new Level(r2, pts2);
        levelThree = new Level(r3, pts3);
        bonus = Math.random() < 0.3;
    }

    public int getScore() {
        int score = 0;
        if (levelOne.goalReached()) {
            score += levelOne.getPoints();
            if (levelTwo.goalReached()) {
                score += levelTwo.getPoints();
                if (levelThree.goalReached()) {
                    score += levelThree.getPoints();
                }
            }
        }
        if (isBonus()) {
            score *= 3;
        }
        return score;
    }

    public int playManyTimes(int num) {
        int maxScore = 0;
        for (int i = 0; i < num; i++) {
            play();
            int currentScore = getScore();
            if (currentScore > maxScore) {
                maxScore = currentScore;
            }
        }
        return maxScore;
    }
}