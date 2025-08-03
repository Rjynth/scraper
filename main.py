import argparse
import sys
from scraper import fetch_tenders
from database import save_to_csv, save_to_sqlite


def main():
    parser = argparse.ArgumentParser(description='Mini Tender Scraper')
    parser.add_argument('--max', type=int, default=100, help='Max number of tenders')
    parser.add_argument('--output', type=str, required=True, help='Output file (.csv or .db)')
    args = parser.parse_args()

    tenders = fetch_tenders(args.max)
    if not tenders:
        print('No tenders found.', file=sys.stderr)
        sys.exit(1)

    if args.output.endswith('.csv'):
        save_to_csv(tenders, args.output)
        print(f'Saved to CSV: {args.output}')
    elif args.output.endswith(('.db', '.sqlite')):
        save_to_sqlite(tenders, args.output)
        print(f'Saved to SQLite DB: {args.output}')
    else:
        print('Unsupported output format. Use .csv or .db', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()