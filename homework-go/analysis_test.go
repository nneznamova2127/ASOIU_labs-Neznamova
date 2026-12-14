package main

import (
	"slices"
	"strings"
	"testing"
)

const csvHeader = "day;start;end;group;room;subject\n"

func TestReadScheduleAcceptsBOMAndQuotedField(t *testing.T) {
	input := "\uFEFF" + csvHeader + "Пн;09:00;10:30;А;301;\"Алгоритмы; практика\""
	items, err := readSchedule(strings.NewReader(input))
	if err != nil {
		t.Fatal(err)
	}
	want := lesson{2, "Пн", 540, 630, "А", "301", "Алгоритмы; практика"}
	if len(items) != 1 || items[0] != want {
		t.Fatalf("получено %+v, ожидалось %+v", items, want)
	}
}

func TestReadScheduleRejectsInvalidRows(t *testing.T) {
	cases := map[string]string{
		"день":   "Пнд;09:00;10:30;А;301;Практика",
		"часы":   "Пн;09:00;25:30;А;301;Практика",
		"конец":  "Пн;09:00;09:00;А;301;Практика",
		"группа": "Пн;09:00;10:30;;301;Практика",
	}
	for name, row := range cases {
		t.Run(name, func(t *testing.T) {
			_, err := readSchedule(strings.NewReader(csvHeader + row))
			if err == nil || !strings.Contains(err.Error(), "строка 2") {
				t.Fatalf("ожидалась ошибка в строке 2, получено %v", err)
			}
		})
	}
}

func TestFindConflicts(t *testing.T) {
	first := lesson{2, "Пн", 540, 630, "А", "301", "Практика"}
	cases := []struct {
		name   string
		second lesson
		want   []string
	}{
		{
			"аудитория",
			lesson{3, "Пн", 600, 660, "Б", "301", "Семинар"},
			[]string{"аудитория 301"},
		},
		{
			"группа",
			lesson{3, "Пн", 600, 660, "А", "402", "Семинар"},
			[]string{"группа А"},
		},
		{
			"оба",
			lesson{3, "Пн", 615, 625, "А", "301", "Семинар"},
			[]string{"группа А", "аудитория 301"},
		},
		{"стык", lesson{3, "Пн", 630, 660, "А", "301", "Семинар"}, nil},
		{"другой день", lesson{3, "Вт", 540, 630, "А", "301", "Семинар"}, nil},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			got := findConflicts([]lesson{first, tc.second})
			if tc.want == nil {
				if len(got) != 0 {
					t.Fatalf("неожиданный конфликт: %+v", got)
				}
				return
			}
			if len(got) != 1 || !slices.Equal(got[0].resources, tc.want) {
				t.Fatalf("получено %+v, ожидались ресурсы %v", got, tc.want)
			}
		})
	}
}

func TestGroupMinutes(t *testing.T) {
	items := []lesson{
		{day: "Пн", start: 540, end: 630, group: "А"},
		{day: "Пн", start: 600, end: 660, group: "А"},
		{day: "Вт", start: 540, end: 585, group: "Б"},
	}
	got := groupMinutes(items)
	if len(got) != 2 || got["А"] != 150 || got["Б"] != 45 {
		t.Fatalf("ошибка в суммах по группам: %v", got)
	}
}
