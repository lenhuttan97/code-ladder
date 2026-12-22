import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.Map;
import jdk.jfr.Recording;
import jdk.jfr.consumer.RecordedEvent;
import jdk.jfr.consumer.RecordedFrame;
import jdk.jfr.consumer.RecordingFile;

public class ReadRecording {
    static Map<String, Integer> samplesByMethod(Path file) throws Exception {
        Map<String, Integer> samples = new HashMap<>();
        for (RecordedEvent event : RecordingFile.readAllEvents(file)) {
            if (event.getEventType().getName().equals("jdk.ExecutionSample") && event.getStackTrace() != null) {
                RecordedFrame top = event.getStackTrace().getFrames().getFirst();
                samples.merge(top.getMethod().getName(), 1, Integer::sum);
            }
        }
        return samples;
    }

    public static void main(String[] args) throws Exception {
        Path file = Files.createTempFile("report", ".jfr");
        try (Recording recording = new Recording()) {
            recording.enable("jdk.ExecutionSample").withPeriod(java.time.Duration.ofMillis(10));
            recording.start();
            SlowReport.main(new String[] {"20"});
            recording.stop();
            recording.dump(file);
        }
        Map<String, Integer> samples = samplesByMethod(file);
        Files.delete(file);
        String hottest = samples.entrySet().stream().max(Map.Entry.comparingByValue()).orElseThrow().getKey();
        System.out.println("enough samples: " + (samples.values().stream().mapToInt(n -> n).sum() > 20));
        System.out.println("hottest method: " + hottest);
    }
}
