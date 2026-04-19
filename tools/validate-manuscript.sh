#!/usr/bin/env bash
# validate-manuscript.sh
# Validates manuscript structure and provides word count statistics.
# Usage: bash tools/validate-manuscript.sh

set -euo pipefail

MANUSCRIPT_DIR="manuscript"
FIGURES_DIR="figures"
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo "=========================================="
echo " Manuscript Validation Report"
echo " Coder with Vibes: Not a Vibe Coder"
echo "=========================================="
echo ""

# Check directory structure
echo "--- Directory Structure ---"
expected_dirs=(
    "$MANUSCRIPT_DIR/front-matter"
    "$MANUSCRIPT_DIR/part-01-foundations"
    "$MANUSCRIPT_DIR/part-02-ai-meets-engineering"
    "$MANUSCRIPT_DIR/part-03-workflows"
    "$MANUSCRIPT_DIR/part-04-beyond-code"
    "$MANUSCRIPT_DIR/appendices"
    "$MANUSCRIPT_DIR/complete-manuscript"
    "$FIGURES_DIR/shared/diagrams"
    "$FIGURES_DIR/shared/templates"
    "references/academic-papers"
    "references/standards-frameworks"
    "references/books-manuals"
    "references/notes"
    "tools"
)

for dir in "${expected_dirs[@]}"; do
    if [ -d "$dir" ]; then
        echo -e "${GREEN}[OK]${NC} $dir"
    else
        echo -e "${RED}[MISSING]${NC} $dir"
    fi
done

echo ""

# Check chapter files
echo "--- Chapter Files ---"
total_words=0
chapter_count=0

for part_dir in "$MANUSCRIPT_DIR"/part-*; do
    if [ -d "$part_dir" ]; then
        part_name=$(basename "$part_dir")
        echo ""
        echo "  $part_name:"
        for chapter_file in "$part_dir"/chapter-*.md; do
            if [ -f "$chapter_file" ]; then
                filename=$(basename "$chapter_file")
                words=$(wc -w < "$chapter_file" 2>/dev/null || echo 0)
                total_words=$((total_words + words))
                chapter_count=$((chapter_count + 1))

                if [ "$words" -lt 100 ]; then
                    status="${YELLOW}[TEMPLATE]${NC}"
                elif [ "$words" -lt 3000 ]; then
                    status="${YELLOW}[DRAFT]${NC}"
                else
                    status="${GREEN}[IN PROGRESS]${NC}"
                fi

                printf "    %s %-50s %6d words\n" "$status" "$filename" "$words"
            fi
        done
    fi
done

echo ""

# Check front matter
echo "--- Front Matter ---"
for fm_file in "$MANUSCRIPT_DIR"/front-matter/*.md; do
    if [ -f "$fm_file" ]; then
        filename=$(basename "$fm_file")
        words=$(wc -w < "$fm_file" 2>/dev/null || echo 0)
        total_words=$((total_words + words))
        printf "  %-40s %6d words\n" "$filename" "$words"
    fi
done

echo ""

# Check appendices
echo "--- Appendices ---"
for app_file in "$MANUSCRIPT_DIR"/appendices/*.md; do
    if [ -f "$app_file" ]; then
        filename=$(basename "$app_file")
        words=$(wc -w < "$app_file" 2>/dev/null || echo 0)
        total_words=$((total_words + words))
        printf "  %-40s %6d words\n" "$filename" "$words"
    fi
done

echo ""

# Check figure directories
echo "--- Figure Directories ---"
fig_count=0
for i in $(seq -w 1 20); do
    fig_dir="$FIGURES_DIR/chapter-$i"
    if [ -d "$fig_dir" ]; then
        count=$(find "$fig_dir" -type f \( -name "*.png" -o -name "*.svg" -o -name "*.drawio" \) 2>/dev/null | wc -l)
        fig_count=$((fig_count + count))
        if [ "$count" -gt 0 ]; then
            echo -e "  ${GREEN}[HAS FILES]${NC} $fig_dir ($count files)"
        else
            echo -e "  ${YELLOW}[EMPTY]${NC} $fig_dir"
        fi
    else
        echo -e "  ${RED}[MISSING]${NC} $fig_dir"
    fi
done

echo ""

# Summary
echo "=========================================="
echo " Summary"
echo "=========================================="
echo "  Chapters found:    $chapter_count / 20"
echo "  Total word count:  $total_words / 100,000"
echo "  Figures created:   $fig_count / ~50"
echo "  Progress:          $(( (total_words * 100) / 100000 ))%"
echo "=========================================="
