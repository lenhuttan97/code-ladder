public class Main {
    public static void main(String[] args) {
        for (String text : new String[] {"20", "hai", "200"}) {
            try {
                System.out.println("Tuổi " + parseAge(text));
            } catch (InvalidAgeException e) {
                System.out.println(e.getMessage());
            }
        }
    }

    static int parseAge(String text) throws InvalidAgeException {
        int age;
        try {
            age = Integer.parseInt(text);
        } catch (NumberFormatException e) {
            throw new InvalidAgeException("Không phải số: " + text);
        }
        if (age < 0 || age > 150) {
            throw new InvalidAgeException("Ngoài khoảng 0-150: " + age);
        }
        return age;
    }
}

class InvalidAgeException extends Exception {
    InvalidAgeException(String message) {
        super(message);
    }
}
