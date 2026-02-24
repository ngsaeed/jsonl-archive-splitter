# JSONL Archive Splitter

A production-ready Python CLI tool for splitting large JSONL archive
files based on a Jalali (Persian) boundary date and configurable maximum
file size.

------------------------------------------------------------------------

## ✨ Features

-   Split JSONL files based on `publish_ts`
-   Supports Jalali (Shamsi) boundary dates
-   Automatic file rotation by maximum size
-   Line-by-line processing (memory efficient)
-   Modular architecture (CLI / Core / Utils separation)
-   Logging-based execution (no noisy prints)
-   Ready for packaging and future PyPI publishing

------------------------------------------------------------------------

## 📦 Installation

using source code (GitHub repository):

``` bash
git clone https://github.com/ngsaeed/jsonl-archive-splitter.git
cd jsonl-archive-splitter
```

using pip:

``` bash
pip install jsonl-archive-splitter
```

`requirements.txt`:

    jdatetime

------------------------------------------------------------------------

## 🚀 Usage

Run from the project root directory:

``` bash
jsonl-archive-splitter
```

Or use arguments to best fit your requirements:
``` bash
jsonl-archive-splitter --src-dir D:\\jsonl-archive-splitter\\src --before-dir D:\\jsonl-archive-splitter\\output\\part1 --after-dir D:\\jsonl-archive-splitter\\output\\part2 --boundary-date 1404-07-30 --start 1 --end 10 --max-size 400
```

------------------------------------------------------------------------

## 🧾 CLI Arguments

  Argument            Description
  ------------------- ---------------------------------------------------
  `--src-dir`         Directory containing input JSONL files  
  `--before-dir`      Output directory for messages up to boundary date  
  `--after-dir`       Output directory for messages after boundary date  
  `--boundary-date`   Jalali date in format YYYY-MM-DD  
  `--start`           Start file index  
  `--end`             End file index  
  `--max-size`        Max size per output file in MB (default: 400)  
  `--src-prefix`      Source files prefix (default: archive_messages_)  
  `--out-prefix`      Output files prefix (default: archive_messages_)  
  `--src-postfix`     Output files format or postfix (default: .jsonl)

------------------------------------------------------------------------

## 🧠 How It Works

1.  Converts Jalali boundary date to Gregorian.
2.  Computes timestamp for 23:59:59 of boundary date.
3.  Iterates over JSONL files sequentially.
4.  Routes messages based on `publish_ts`.
5.  Rotates output files automatically when size limit is reached.

------------------------------------------------------------------------

## 🔮 Possible Future Improvements

-   Add unit tests
-   Add tqdm progress bar
-   Add dry-run mode

------------------------------------------------------------------------

## 📄 License

MIT License

------------------------------------------------------------------------

## 👤 Author

Saeed Naghibi -- Front-End Software Engineer \ Algorithm Specialist  
GitHub: https://github.com/ngsaeed  
LinkedIn: https://www.linkedin.com/in/ngsaeed/  
