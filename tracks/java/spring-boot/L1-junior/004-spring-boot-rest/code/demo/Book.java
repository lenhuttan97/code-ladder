package demo;

import java.time.LocalDate;

record Book(long id, String title, String author, LocalDate added) {}
