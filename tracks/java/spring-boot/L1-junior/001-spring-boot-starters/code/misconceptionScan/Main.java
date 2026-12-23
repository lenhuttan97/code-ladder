// Run with: java -Dserver.port=0
package misconceptionScan;

import misconceptionScan.app.Application;
import org.springframework.boot.SpringApplication;

public class Main {
    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, args)) {
            System.out.println("có bean hiddenService: " + context.containsBean("hiddenService"));
        }
    }
}
