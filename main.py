import argparse

from loader import DataLoader

from reports import ReportRepository

from exporters import get_exporter, get_supported_formats


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--students", required=True)
    parser.add_argument("--rooms", required=True)
    parser.add_argument("--format", required=True,  choices=get_supported_formats())

    args = parser.parse_args()
    loader = DataLoader()
    loader.load(args.students, args.rooms)

    report_repository = ReportRepository()

    results = {
        "room_student_counts": report_repository.get_room_student_counts(),
        "rooms_with_lowest_average_age": report_repository.get_rooms_with_lowest_average_age(),
        "rooms_with_largest_age_difference": report_repository.get_rooms_with_largest_age_difference(),
        "rooms_with_mixed_sex_students": report_repository.get_rooms_with_mixed_sex_students()
    }

    exporter = get_exporter(args.format)
    exporter.export(results)

if __name__ == "__main__":
    main()