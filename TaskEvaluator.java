import java.util.ArrayList;
import java.util.List;

public class TaskEvaluator {
    public static double calculateAverage(List<Integer> scores) {
        int sum = 0;
        for (int score : scores) {
            sum += score;
        }
        return scores.isEmpty() ? 0.0 : (double) sum / scores.size();
    }

    public static void main(String[] args) {
        List<Integer> taskScores = new ArrayList<>();
        taskScores.add(92);
        taskScores.add(96);
        taskScores.add(89);
        System.out.println("Average Task Quality Score: " + calculateAverage(taskScores));
    }
}
