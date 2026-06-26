import os
import shutil
import logging
from datetime import datetime

# Folder names
SOURCE_FOLDER = "sample_files"
DESTINATION_FOLDER = "organized_files"
REPORT_FOLDER = "reports"
LOG_FOLDER = "logs"

# Create folders if they don't exist
os.makedirs(DESTINATION_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)
os.makedirs(LOG_FOLDER, exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=os.path.join(LOG_FOLDER, "automation.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# File categories
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "PDFs": [".pdf"],
    "Data_Files": [".csv", ".xlsx"],
    "Text_Files": [".txt", ".docx"],
    "Presentations": [".ppt", ".pptx"]
}

# Find file category
def get_category(file_name):
    extension = os.path.splitext(file_name)[1].lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


# Generate report
def generate_report(file_count):
    report_path = os.path.join(REPORT_FOLDER, "automation_report.txt")

    with open(report_path, "w") as report:
        report.write("Python Automation Report\n")
        report.write("========================\n")
        report.write(f"Date and Time: {datetime.now()}\n\n")
        report.write("Files Organized:\n\n")

        if file_count:
            for category, count in file_count.items():
                report.write(f"{category}: {count} files\n")
        else:
            report.write("No files found.\n")


# Main function
def organize_files():
    file_count = {}

    try:
        if not os.path.exists(SOURCE_FOLDER):
            print("Source folder not found.")
            return

        files = os.listdir(SOURCE_FOLDER)

        for file in files:
            source_path = os.path.join(SOURCE_FOLDER, file)

            if os.path.isfile(source_path):

                category = get_category(file)

                category_folder = os.path.join(DESTINATION_FOLDER, category)
                os.makedirs(category_folder, exist_ok=True)

                destination_path = os.path.join(category_folder, file)

                shutil.move(source_path, destination_path)

                file_count[category] = file_count.get(category, 0) + 1

                logging.info(f"{file} moved to {category}")

        generate_report(file_count)

        print("===================================")
        print("Files organized successfully!")
        print("Report generated successfully!")
        print("Check organized_files folder.")
        print("===================================")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))


if __name__ == "__main__":
    organize_files()