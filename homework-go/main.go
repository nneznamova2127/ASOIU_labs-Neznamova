package main

import (
	"fmt"
	"os"
)

func main() {
	if len(os.Args) != 2 {
		fmt.Fprintln(os.Stderr, "Использование: schedulecheck <расписание.csv>")
		os.Exit(2)
	}

	if err := run(os.Args[1]); err != nil {
		fmt.Fprintln(os.Stderr, "Ошибка:", err)
		os.Exit(1)
	}
}

// run связывает консоль с разбором и анализом CSV.
// Разбор возвращает ошибку, поэтому частичный отчёт не выводится.
func run(path string) error {
	file, err := os.Open(path)
	if err != nil {
		return fmt.Errorf("открытие расписания: %w", err)
	}
	defer file.Close()

	lessons, err := readSchedule(file)
	if err != nil {
		return err
	}
	_, err = fmt.Fprint(os.Stdout, formatReport(lessons))
	return err
}
