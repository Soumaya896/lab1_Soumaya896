#!/bin/bash

TARGET_FILE="grades.csv"
LOG_FILE="organizer.log"
ARCHIVE_DIR="archive"

# 1. Check if the target file exists
if [ ! -f "$TARGET_FILE" ]; then
    echo "Error: $TARGET_FILE does not exist in the current directory."
    exit 1
fi

# 2. Check if archive directory exists; if not, create it
if [ ! -d "$ARCHIVE_DIR" ]; then
    echo "Creating archive directory..."
    mkdir "$ARCHIVE_DIR"
fi

# 3. Generate Timestamp
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
ARCHIVED_FILENAME="grades_${TIMESTAMP}.csv"

# 4. The Archival Process (Rename and Move)
mv "$TARGET_FILE" "${ARCHIVE_DIR}/${ARCHIVED_FILENAME}"

# 5. Workspace Reset (Create a fresh, empty grades.csv)
touch "$TARGET_FILE"

# 6. Logging
echo "${TIMESTAMP} | Original: ${TARGET_FILE} | Archived as: ${ARCHIVED_FILENAME}" >> "$LOG_FILE"

echo "Success: $TARGET_FILE has been archived as $ARCHIVED_FILENAME."
