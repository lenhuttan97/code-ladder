import java.util.regex.Pattern;

public class FactoryDemo {
    sealed interface Contact permits Email, Phone {
        /** The only place that decides which class fits a text. */
        static Contact parse(String text) {
            String value = text.strip();
            if (value.contains("@")) {
                return new Email(value.toLowerCase());
            }
            if (Pattern.matches("0\\d{9}", value)) {
                return new Phone(value);
            }
            throw new IllegalArgumentException("not a contact: " + text);
        }

        String link();
    }

    record Email(String address) implements Contact {
        public String link() { return "mailto:" + address; }
    }

    record Phone(String number) implements Contact {
        public String link() { return "tel:" + number; }
    }

    public static void main(String[] args) {
        for (String text : new String[] {" Lan@Example.com", "0901234567", "hello"}) {
            try {
                System.out.println(Contact.parse(text).link());
            } catch (IllegalArgumentException error) {
                System.out.println(error.getMessage());
            }
        }
    }
}
