package main

import (
	"encoding/csv"
	"errors"
	"fmt"
	"io"
	"slices"
	"strings"
	"time"
)

// lesson хранит время в минутах от полуночи. Номер строки указывает
// на исходную запись, даже если CSV содержит пустые строки.
type lesson struct {
	row        int
	day        string
	start, end int
	group      string
	room       string
	subject    string
}

// readSchedule принимает io.Reader. В программе это файл, а в тестах
// источник можно создать прямо из строки с CSV.
func readSchedule(input io.Reader) ([]lesson, error) {
	reader := csv.NewReader(input)
	reader.Comma = ';'
	header := []string{"day", "start", "end", "group", "room", "subject"}
	reader.FieldsPerRecord = len(header)

	record, err := reader.Read()
	if err != nil {
		return nil, fmt.Errorf("чтение заголовка CSV: %w", err)
	}
	record[0] = strings.TrimPrefix(record[0], "\uFEFF")
	if !slices.Equal(record, header) {
		return nil, fmt.Errorf("ожидался заголовок %s", strings.Join(header, ";"))
	}

	var lessons []lesson
	for {
		record, err := reader.Read()
		if errors.Is(err, io.EOF) {
			return lessons, nil
		}
		if err != nil {
			return nil, fmt.Errorf("чтение CSV: %w", err)
		}
		row, _ := reader.FieldPos(0)
		item, err := parseLesson(record, row)
		if err != nil {
			return nil, fmt.Errorf("строка %d: %w", row, err)
		}
		lessons = append(lessons, item)
	}
}

// parseLesson проверяет поля до того, как запись попадёт в расчёты.
func parseLesson(record []string, row int) (lesson, error) {
	for i := range record {
		record[i] = strings.TrimSpace(record[i])
	}
	switch record[0] {
	case "Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс":
	default:
		return lesson{}, fmt.Errorf("неверный день недели %q", record[0])
	}

	start, startErr := time.Parse("15:04", record[1])
	end, endErr := time.Parse("15:04", record[2])
	if startErr != nil || endErr != nil || len(record[1]) != 5 || len(record[2]) != 5 {
		return lesson{}, errors.New("укажите время в формате ЧЧ:ММ")
	}
	if !end.After(start) {
		return lesson{}, errors.New("время конца должно быть позже времени начала")
	}
	if record[3] == "" || record[4] == "" || record[5] == "" {
		return lesson{}, errors.New("укажите группу, аудиторию и дисциплину")
	}
	return lesson{
		row: row, day: record[0],
		start: start.Hour()*60 + start.Minute(),
		end:   end.Hour()*60 + end.Minute(),
		group: record[3], room: record[4], subject: record[5],
	}, nil
}
