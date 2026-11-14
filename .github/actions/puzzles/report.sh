#!/usr/bin/env bash
set -euo pipefail
cd "${GITHUB_WORKSPACE:-.}"
shopt -s nullglob
command=${1:?command required}; xml=${2:?JUnit XML required}; selected=${3-}
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
# Put each test case on its own line so awk can read pytest's compact XML.
sed 's/<testcase /\
<testcase /g; s#</testcase>#</testcase>\
#g; s#/>#/>\
#g' "$xml" | awk '
  /^<testcase / { line=$0; while (line !~ /<\/testcase>/ && line !~ /\/>/ && getline nextline) line=line nextline;
    classname=line; sub(/^.*classname="/, "", classname); sub(/".*/, "", classname);
    name=line; sub(/^.* name="/, "", name); sub(/".*/, "", name);
    time=line; sub(/^.* time="/, "", time); sub(/".*/, "", time);
    if (classname ~ /(^|\.)sol_[0-9][0-9][0-9][0-9]\.test_day[0-9][0-9]$/ && name ~ /^test_part[12](\[.*\])?$/) {
      sub(/^.*sol_/, "", classname); sub(/\.test_day/, "/", classname);
      part=substr(name,10,1); failed=(line ~ /<(failure|error|skipped)([ \/>])/);
      print classname "/" part, time+0, failed;
    }
  }' > "$tmp/results"
errors=0
if grep -Eq '<(failure|error|skipped)([ />])' "$xml"; then echo 'Error: tests failed, were skipped, or were marked xfail.' >&2; errors=1; fi
if [[ $# -lt 3 ]]; then
  selected=''; for file in src/sol_[0-9][0-9][0-9][0-9]/day[0-9][0-9].py; do year=${file#src/sol_}; year=${year%%/*}; day=${file##*day}; selected+=" $year/${day%.py}"; done
fi
for key in $selected; do
  [[ -f src/sol_${key%/*}/day${key#*/}.py ]] || continue
  for part in 1 2; do
    if ! awk -v key="$key/$part" '$1==key {found=1; if ($3) exit 1} END {if (!found) exit 1}' "$tmp/results"; then echo "Error: $key: test_part$part must be collected and pass" >&2; errors=1; fi
  done
done
(( errors == 0 )) || exit 1
if [[ $command == verify ]]; then echo 'Puzzle test coverage passed.'; exit 0; fi
[[ $command == report ]] || { echo 'Expected verify or report' >&2; exit 1; }
update() {
  local file=$1 body=$2 before="$tmp/before" after="$tmp/after"
  [[ -f $file ]] || : > "$file"
  local starts ends; starts=$(grep -c '<!-- aoc-progress:start -->' "$file" || :); ends=$(grep -c '<!-- aoc-progress:end -->' "$file" || :)
  if [[ $starts == 0 && $ends == 0 ]]; then cat "$file" > "$before"; : > "$after"; [[ ! -s $before ]] || printf '\n' >> "$before"
  elif [[ $starts == 1 && $ends == 1 ]]; then
    if ! awk '/<!-- aoc-progress:start -->/{s=NR} /<!-- aoc-progress:end -->/{e=NR} END{exit !(s<e)}' "$file"; then echo "Error: invalid progress markers in $file" >&2; exit 1; fi
    sed '/<!-- aoc-progress:start -->/,$d' "$file" > "$before"; sed '1,/<!-- aoc-progress:end -->/d' "$file" > "$after"
  else echo "Error: invalid progress markers in $file" >&2; exit 1; fi
  { cat "$before"; echo '<!-- aoc-progress:start -->'; cat "$body"; echo '<!-- aoc-progress:end -->'; cat "$after"; } > "$tmp/output"
  cp "$tmp/output" "$file"; echo "Updated $file"
}
cat > "$tmp/overview" <<'HEADER'
## Year progress

Stars indicate passing example tests; personal answers stay local.

| Year | Status |
| --- | ---: |
HEADER
allstars=0; allpossible=0; years=0
# Seed the established years even before any solutions exist. Later years are
# added when their solution directory appears, using the 12-day event format.
year_list=({2015..2025})
for dir in src/sol_[0-9][0-9][0-9][0-9]; do
  year=${dir#src/sol_}
  if (( year > 2025 )); then year_list+=("$year"); fi
done
for year in "${year_list[@]}"; do
  dir="src/sol_$year"
  mkdir -p "$dir"
  limit=25; (( year >= 2025 )) && limit=12
  stars=0; years=$((years+1))
  printf '# Advent of Code %s\n\nStars indicate passing example tests.\n\n| Day | Title | Part 1 | Part 2 | Total |\n| --- | --- | :---: | :---: | :---: |\n' "$year" > "$tmp/year"
  for ((n=1;n<=limit;n++)); do
    printf -v dd '%02d' "$n"; file=$dir/day$dd.py; name='—'; link="[$dd](https://adventofcode.com/$year/day/$n)"; statuses=('—' '—'); passed=0
    if [[ -f $file ]]; then
      metadata=$(sed -n '/solution[[:space:]]*=[[:space:]]*Puzzle[[:space:]]*(/,/)/p' "$file" | tr '\n' ' ')
      double_title='title[[:space:]]*=[[:space:]]*"([^"]*)"'
      single_title="title[[:space:]]*=[[:space:]]*'([^']*)'"
      if [[ $metadata =~ $double_title ]] || [[ $metadata =~ $single_title ]]; then name=${BASH_REMATCH[1]}; else name='Untitled puzzle'; fi
      name=${name//|/\\|}
      name="[$name](day$dd.py)"
      for part in 1 2; do
        count=$(awk -v key="$year/$dd/$part" '$1==key {n++} END {print n+0}' "$tmp/results")
        if (( count )); then stars=$((stars+1)); passed=$((passed+1)); statuses[part-1]='⭐'; fi
      done
    fi
    total='—'
    if (( passed )); then total="$passed/2 ⭐"; fi
    printf '| %s | %s | %s | %s | %s |\n' "$link" "$name" "${statuses[0]}" "${statuses[1]}" "$total" >> "$tmp/year"
  done
  possible=$((2*limit)); printf "| **Total** | | | | **%s/%s ⭐** |\n\nA star records passing tests, not an Advent of Code account award. The final day has no part-two puzzle; its test checks for \`None\`.\n" "$stars" "$possible" >> "$tmp/year"
  cp "$tmp/year" "$dir/README.md"
  echo "Updated $dir/README.md"
  printf '| [%s](%s/) | %s/%s ⭐ |\n' "$year" "$dir" "$stars" "$possible" >> "$tmp/overview"
  allstars=$((allstars+stars)); allpossible=$((allpossible+possible))
done
if (( years )); then printf '| **Total** | **%s/%s ⭐** |\n' "$allstars" "$allpossible" >> "$tmp/overview"; else echo '| No years in this checkout yet | — |' >> "$tmp/overview"; fi
update README.md "$tmp/overview"
