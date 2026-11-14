#!/usr/bin/env bash
set -euo pipefail
cd "${GITHUB_WORKSPACE:-.}"
shopt -s nullglob
command=${1:?command required}
if [[ $command == plan ]]; then
  base=${2:-}; kind=solution; days=''; files=''; changed_sources=''
  if [[ ! $base =~ ^[0-9a-f]{40}$ ]] || ! git cat-file -e "$base^{commit}" 2>/dev/null; then kind=framework
  else
    while IFS= read -r file; do
      if [[ $file =~ ^src/sol_([0-9]{4})/day([0-9]{2})\.py$ ]]; then year=${BASH_REMATCH[1]}; day=${BASH_REMATCH[2]}; changed_sources+=" $year/$day"
      elif [[ $file =~ ^test/sol_([0-9]{4})/test_day([0-9]{2})\.py$ ]] || [[ $file =~ ^examples/([0-9]{4})/day([0-9]{2})\.txt$ ]]; then year=${BASH_REMATCH[1]}; day=${BASH_REMATCH[2]}
      else kind=framework; break; fi
      days+=" $year/$day"
      if [[ $file == *.py && -f $file ]]; then files+=" $file"; fi
    done < <(git diff --name-only --no-renames "$base" HEAD)
  fi
  if [[ $kind == solution ]]; then
    affected=$changed_sources
    while :; do
      previous=$affected
      for source in src/sol_[0-9][0-9][0-9][0-9]/day[0-9][0-9].py; do
        year=${source#src/sol_}; year=${year%%/*}; number=${source##*day}; number=${number%.py}; key=$year/$number
        [[ " $affected " == *" $key "* ]] && continue
        for dependency in $affected; do
          depyear=${dependency%/*}; depday=${dependency#*/}
          if grep -Eq "^[[:space:]]*(from|import)[[:space:]]+src\\.sol_${depyear}\\.day${depday}([[:space:].]|$)|^[[:space:]]*from[[:space:]]+src\\.sol_${depyear}[[:space:]]+import.*\\bday${depday}\\b" "$source" || { [[ $year == "$depyear" ]] && grep -Eq "^[[:space:]]*from[[:space:]]+\\.day${depday}[[:space:]]+import" "$source"; }; then affected+=" $key"; break; fi
        done
      done
      [[ $previous == "$affected" ]] && break
    done
    days=$(printf '%s\n%s\n' "$days" "$affected" | tr ' ' '\n' | sort -u | xargs); files=$(printf '%s\n' "$files" | tr ' ' '\n' | sort -u | xargs)
  else days=''; files=''; fi
  printf 'PR checks: %s; affected days: %s\n' "$kind" "${days:-none}"
  if [[ -n ${GITHUB_OUTPUT:-} ]]; then printf 'kind=%s\ndays=%s\nfiles=%s\n' "$kind" "$days" "$files" >> "$GITHUB_OUTPUT"; fi
elif [[ $command == check ]]; then
  errors=0; days=${2-}
  if [[ $# == 1 ]]; then
    for dir in src/sol_* test/sol_* examples/*; do
      [[ -d $dir ]] || continue; year=${dir##*/}; year=${year#sol_}
      if [[ ! $year =~ ^[0-9]{4}$ ]]; then echo "Error: $dir: invalid year directory" >&2; errors=1; continue; fi
      for file in "$dir"/day* "$dir"/test_day*; do
        [[ -f $file ]] || continue; name=${file##*/}
        if [[ $dir == test/* ]]; then pattern='^test_day([0-9]{2})\.py$'; elif [[ $dir == src/* ]]; then pattern='^day([0-9]{2})\.py$'; else pattern='^day([0-9]{2})\.txt$'; fi
        if [[ ! $name =~ $pattern ]]; then echo "Error: $file: invalid puzzle filename" >&2; errors=1; continue; fi
        days+=" $year/${BASH_REMATCH[1]}"
      done
    done
  fi
  days=$(printf '%s\n' "$days" | tr ' ' '\n' | sort -u | xargs)
  for key in $days; do
    year=${key%/*}; day=${key#*/}; num=$((10#$day))
    if (( num < 1 || num > 25 )); then echo "Error: $key: invalid day" >&2; errors=1; continue; fi
    source=src/sol_$year/day$day.py; testfile=test/sol_$year/test_day$day.py; example=examples/$year/day$day.txt
    [[ ! -e $source && ! -e $testfile && ! -e $example ]] && continue
    for file in "$source" "$testfile" "$example"; do
      if [[ ! -f $file ]]; then echo "Error: $key: missing $file" >&2; errors=1
      elif ! grep -q '[^[:space:]]' "$file"; then echo "Error: $file: file must not be empty" >&2; errors=1; fi
    done
    if [[ -f $testfile ]] && grep -Eq '(pytest\.)?mark\.(skip|skipif|xfail)\b' "$testfile"; then echo "Error: $testfile: skipped or expected-failure tests are not allowed" >&2; errors=1; fi
    [[ -f $source ]] || continue
    if ! grep -Eq '^from[[:space:]]+src\.solution[[:space:]]+import.*\bSolution\b' "$source" || ! grep -Eq '^class[[:space:]]+Puzzle[[:space:]]*\([[:space:]]*Solution\[' "$source"; then echo "Error: $source: must define Puzzle(Solution[...])" >&2; errors=1; fi
    for method in parse part1 part2; do
      if ! grep -Eq "^    def ${method}[[:space:]]*\\(" "$source"; then echo "Error: $source: missing $method" >&2; errors=1
      elif awk -v method="$method" '$0 ~ "^    def " method "[ (]" {inside=1; next} inside && /^    (def |@)|^[^[:space:]]/ {inside=0} inside && /raise[[:space:]]+NotImplementedError/ {exit 1}' "$source"; then :; else echo "Error: $source: $method is not implemented" >&2; errors=1; fi
    done
    metadata=$(sed -n '/solution[[:space:]]*=[[:space:]]*Puzzle[[:space:]]*(/,/)/p' "$source" | tr '\n' ' ')
    title_pattern="title[[:space:]]*=[[:space:]]*['\"][^'\"]+['\"]"
    if [[ ! $metadata =~ year[[:space:]]*=[[:space:]]*$year([^0-9]|$) || ! $metadata =~ day[[:space:]]*=[[:space:]]*0*$num([^0-9]|$) || ! $metadata =~ $title_pattern || $metadata == *'Untitled puzzle'* ]]; then echo "Error: $source: invalid puzzle metadata" >&2; errors=1; fi
  done
  (( errors == 0 )) || exit 1
  echo 'Puzzle conventions passed.'
else echo 'Expected plan or check' >&2; exit 1; fi
