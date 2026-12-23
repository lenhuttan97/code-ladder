package weDo;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Profile;

interface Storage {
    String kind();
}

@Profile("prod")
class CloudStorage implements Storage {
    public String kind() {
        return "cloud";
    }
}

@Profile("!prod")
class LocalStorage implements Storage {
    public String kind() {
        return "local";
    }
}

public class Main {
    public static void main(String[] args) {
        for (String profile : new String[] {"prod", "test"}) {
            var context = new AnnotationConfigApplicationContext();
            context.getEnvironment().setActiveProfiles(profile);
            context.register(CloudStorage.class, LocalStorage.class);
            context.refresh();
            System.out.println(profile + " -> " + context.getBean(Storage.class).kind());
            context.close();
        }
    }
}
