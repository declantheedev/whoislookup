import argparse
from lookup_func import lookup_domain
from domain_record import DomainRecord
def main():
    parser = argparse.ArgumentParser(description="WHOIS domain registrar lookup tool")
    parser.add_argument(
        "domains", 
        nargs="*",
        help="List of domains seperated by spaces"
    )
    parser.add_argument(
        "-f", "--file",
        help="Read domains from a file (one domain per line)"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Load all previously searched domains from file"
    )
    args = parser.parse_args()

    domains = []

    if args.file:
        with open(args.file, "r") as f:
            domains.extend([line.strip() for line in f if line.strip()])

    if args.domains:
        domains.extend(args.domains)
        
    if args.all:
        record = DomainRecord(name="", link="", registrar="")
        record.load_all_domains()
        return

    if not domains:
        print("No domains provided.")
        return
    
    print("Domains to check:", domains)

    for domain in domains:
        print(f"\nLooking up {domain}...")
        try:
            info = lookup_domain(domain)
            registrar = info.get("registrar", "Unknown")
            print("Registrar:", registrar)
            record = DomainRecord(
                name=domain,
                link=f"https://{domain}",
                registrar=registrar
            )
            record.save_to_file()
        except Exception as e:
            print(f"Error looking up {domain}: {e}")

if __name__ == "__main__":
    main()

