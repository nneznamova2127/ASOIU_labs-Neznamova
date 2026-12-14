package main

import (
	"fmt"
	"maps"
	"slices"
	"strings"
)

type conflict struct {
	first, second lesson
	resources     []string
}

// groupMinutes суммирует длительности всех внесённых занятий.
// Если занятия конфликтуют, оба входят в плановую нагрузку.
func groupMinutes(lessons []lesson) map[string]int {
	totals := make(map[string]int)
	for _, item := range lessons {
		totals[item.group] += item.end - item.start
	}
	return totals
}

// findConflicts сравнивает каждую пару один раз в порядке строк CSV.
// Границы интервала полуоткрытые, поэтому стык занятий не конфликтует.
func findConflicts(lessons []lesson) []conflict {
	var conflicts []conflict
	for i, first := range lessons {
		for _, second := range lessons[i+1:] {
			if first.day != second.day ||
				first.start >= second.end || second.start >= first.end {
				continue
			}
			var resources []string
			if first.group == second.group {
				resources = append(resources, "группа "+first.group)
			}
			if first.room == second.room {
				resources = append(resources, "аудитория "+first.room)
			}
			if len(resources) > 0 {
				conflicts = append(conflicts, conflict{first, second, resources})
			}
		}
	}
	return conflicts
}

// formatReport собирает вывод отдельно от файловых и консольных операций.
// Ключи карты сортируются для стабильного порядка строк с нагрузкой.
func formatReport(lessons []lesson) string {
	var output strings.Builder
	fmt.Fprintf(&output, "Занятий в расписании: %d\n\n", len(lessons))
	fmt.Fprintln(&output, "Плановая нагрузка за неделю")
	totals := groupMinutes(lessons)
	for _, group := range slices.Sorted(maps.Keys(totals)) {
		minutes := totals[group]
		fmt.Fprintf(&output, "  %s: %d ч %02d мин\n", group, minutes/60, minutes%60)
	}

	conflicts := findConflicts(lessons)
	fmt.Fprintf(&output, "\nКонфликтующих пар: %d\n", len(conflicts))
	for _, item := range conflicts {
		first, second := item.first, item.second
		fmt.Fprintf(&output, "  %s, строки %d и %d: %s\n",
			first.day, first.row, second.row, strings.Join(item.resources, ", "))
		fmt.Fprintf(&output, "    %s / %s\n", first.subject, second.subject)
	}
	return output.String()
}
