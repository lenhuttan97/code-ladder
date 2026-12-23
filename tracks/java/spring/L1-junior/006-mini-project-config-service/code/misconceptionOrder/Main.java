package misconceptionOrder;

import java.util.List;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.core.annotation.Order;

interface Source {
    String value();
}

@Order(2)
class Defaults implements Source {
    public String value() {
        return "mặc định";
    }
}

@Order(1)
class Overrides implements Source {
    public String value() {
        return "ghi đè";
    }
}

class Reader {
    Reader(List<Source> sources) {
        System.out.println("danh sách được tiêm: " + sources.stream().map(Source::value).toList());
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Defaults.class, Overrides.class, Reader.class)) {
            System.out.println("đăng ký Defaults trước, Overrides vẫn đứng đầu nhờ @Order");
        }
    }
}
