// Run with: java -Dserver.port=0
package demo;

import demo.app.Application;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.condition.ConditionEvaluationReport;
import org.springframework.context.ConfigurableApplicationContext;

public class Main {
    static void show(ConfigurableApplicationContext context, String autoConfiguration) {
        var report = ConditionEvaluationReport.get(context.getBeanFactory());
        report.getConditionAndOutcomesBySource().forEach((source, outcomes) -> {
            if (source.endsWith("." + autoConfiguration)) {
                System.out.println(autoConfiguration + ": khớp = " + outcomes.isFullMatch());
                outcomes.forEach(o -> {
                    if (!o.getOutcome().isMatch()) {
                        System.out.println("  không khớp: " + o.getOutcome().getMessage());
                    }
                });
            }
        });
    }

    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, args)) {
            show(context, "DispatcherServletAutoConfiguration");
            show(context, "GreetingAutoConfiguration");
            show(context, "SmsAutoConfiguration");
        }
    }
}
