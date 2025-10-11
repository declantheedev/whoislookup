# WHOIS Domain Registrar Lookup Tool

This project is a command-line tool for performing WHOIS lookups on domain names. It retrieves registrar information for specified domains and can save search records for future reference.

## Features

- Lookup WHOIS registrar info for one or multiple domains.
- Read domains from a file.
- Save and load previously searched domains.
- Simple command-line interface.

## Requirements

- Python 3.7+
- Required modules: `argparse`
- Project files:
    - `whoislookup.py` (main script)
    - `lookup_func.py` (domain lookup logic)
    - `domain_record.py` (record management)

## Installation

1. Clone or download this repository.
2. Ensure all required Python files are in the same directory.

## Usage

Run the tool from the command line:

```bash
python whoislookup.py [domains] [options]
```

### Arguments

- `domains`: List one or more domain names separated by spaces.

### Options

- `-f, --file <filename>`: Read domains from a file (one domain per line).
- `--all`: Load and display all previously searched domains.

### Examples

#### Lookup a single domain

```bash
python whoislookup.py example.com
```

#### Lookup multiple domains

```bash
python whoislookup.py example.com github.com google.com
```

#### Lookup domains from a file

Create a file `domains.txt` with one domain per line:

```
example.com
github.com
google.com
```

Run:

```bash
python whoislookup.py -f domains.txt
```

#### Show all previously searched domains

```bash
python whoislookup.py --all
```

## How It Works

- The script parses command-line arguments to get domains.
- For each domain, it calls the lookup function to retrieve registrar info.
- Results are printed and saved using the `DomainRecord` class.
- You can load all saved records with the `--all` option.

## File Structure

```
whoislookup/
├── whoislookup.py
├── lookup_func.py
├── domain_record.py
└── README.MD
```

## Notes

- Ensure you have internet access for WHOIS lookups.
- Error messages will be shown for invalid domains or lookup failures.

## License

## Testing the File Option

A sample `domains.txt` file is included in the repository. You can use this file to test the `-f` or `--file` option for domain lookups. It contains several domain names, each on a separate line, allowing you to quickly verify the tool's functionality.
