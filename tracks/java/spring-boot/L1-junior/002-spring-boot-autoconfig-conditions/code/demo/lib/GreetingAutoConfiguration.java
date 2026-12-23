package demo.lib;

import org.springframework.boot.autoconfigure.AutoConfiguration;
import org.springframework.boot.autoconfigure.condition.ConditionalOnClass;
import org.springframework.boot.autoconfigure.condition.ConditionalOnMissingBean;
import org.springframework.context.annotation.Bean;

@AutoConfiguration
@ConditionalOnClass(name = "java.time.Clock")
public class GreetingAutoConfiguration {
    @Bean
    @ConditionalOnMissingBean
    Greeter greeter() {
        return new Greeter("Xin chào");
    }
}
