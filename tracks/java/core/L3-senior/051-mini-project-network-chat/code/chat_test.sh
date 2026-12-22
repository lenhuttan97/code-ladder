source ./build.inc
java -XX:-UsePerfData -cp "$classes" chat.ChatTest
