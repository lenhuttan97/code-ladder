package demo;

import java.util.List;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.context.properties.bind.DefaultValue;

@ConfigurationProperties("library")
record LibraryProperties(@DefaultValue("3") int loanLimit, @DefaultValue List<String> seed) {}
