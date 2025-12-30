# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
from exporter.core import export_collection

def main():
    parser = argparse.ArgumentParser(description="Export MongoDB collection to JSON.")
    parser.add_argument("--db", required=True, help="Database name")
    parser.add_argument("--collection", required=True, help="Collection name")
    parser.add_argument("--out", required=True, help="Output JSON filename")
    parser.add_argument("--host", default="localhost", help="MongoDB Host")
    parser.add_argument("--port", type=int, default=27017, help="MongoDB Port")

    args = parser.parse_args()

    export_collection(args.db, args.collection, args.out, args.host, args.port)

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
