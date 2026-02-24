import json
import os
import logging
from datetime import datetime

import jdatetime


class FileWriter:
    def __init__(self, base_dir: str, out_prefix: str, max_file_size: int):
        self.base_dir = base_dir
        self.out_prefix = out_prefix
        self.max_file_size = max_file_size

        self.current_file = None
        self.current_size = 0
        self.file_counter = 1

    def _new_file_path(self):
        return os.path.join(
            self.base_dir,
            f"{self.out_prefix}_{self.file_counter:04d}.jsonl"
        )

    def _open_new(self):
        if self.current_file:
            self.current_file.close()

        path = self._new_file_path()
        self.current_file = open(path, "w", encoding="utf-8")
        self.current_size = 0
        self.file_counter += 1

        logging.info(f"Created new file: {path}")

    def write(self, line: str):
        encoded_size = len(line.encode("utf-8")) + 1

        if self.current_file is None or \
           (self.current_size + encoded_size) > self.max_file_size:
            self._open_new()

        self.current_file.write(line + "\n")
        self.current_size += encoded_size

    def close(self):
        if self.current_file:
            self.current_file.close()

def process_files(args):
    os.makedirs(args.before_dir, exist_ok=True)
    os.makedirs(args.after_dir, exist_ok=True)

    year, month, day = map(int, args.boundary_date.split("-"))

    jalali_date = jdatetime.date(year, month, day)
    boundary_date_gregorian = jalali_date.togregorian()

    # # محاسبه timestamp برای پایان روز 30 مهر (ساعت 23:59:59)
    boundary_datetime = datetime(boundary_date_gregorian.year,
                                 boundary_date_gregorian.month,
                                 boundary_date_gregorian.day,
                                 23, 59, 59)
    boundary_timestamp = int(boundary_datetime.timestamp())

    max_file_size = args.max_size * 1024 * 1024
    before_writer = FileWriter(
        args.before_dir,
        args.out_prefix,
        max_file_size
    )

    after_writer = FileWriter(
        args.after_dir,
        args.out_prefix,
        max_file_size
    )

    total = 0
    before_count = 0
    after_count = 0

    for index in range(args.start, args.end + 1):
        file_path = os.path.join(
            args.src_dir,
            f"{args.src_prefix}{index}{args.src_postfix}"
        )

        if not os.path.exists(file_path):
            logging.warning(f"File not found: {file_path}")
            continue

        logging.info(f"Processing {file_path}")

        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                total += 1

                try:
                    data = json.loads(line)
                    ts = data.get("publish_ts")

                    if ts is None:
                        continue

                    if ts <= boundary_timestamp:
                        before_writer.write(line)
                        before_count += 1
                    else:
                        after_writer.write(line)
                        after_count += 1

                except json.JSONDecodeError:
                    logging.error("Invalid JSON line encountered.")

    before_writer.close()
    after_writer.close()

    logging.info("Processing completed.")
    logging.info(f"Total lines: {total}")
    logging.info(f"Before boundary: {before_count}")
    logging.info(f"After boundary: {after_count}")