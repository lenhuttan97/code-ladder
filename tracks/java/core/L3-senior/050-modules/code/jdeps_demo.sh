source ./build.inc
mkdir "$out/classes"
cat > "$out/Report.java" <<'JAVA'
import java.net.http.HttpClient;
import java.util.logging.Logger;

public class Report {
    HttpClient client;
    Logger log;
}
JAVA
javac -d "$out/classes" "$out/Report.java"
jdeps --print-module-deps "$out/classes"
