// Run with: java -Dserver.port=0
package youDo3;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.condition.ConditionEvaluationReport;

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, args)) {
            var all = ConditionEvaluationReport.get(context.getBeanFactory()).getConditionAndOutcomesBySource();
            long matched = all.values().stream().filter(o -> o.isFullMatch()).count();
            System.out.println("có điều kiện khớp: " + (matched > 0));
            System.out.println("có điều kiện không khớp: " + (matched < all.size()));
        }
    }
}
