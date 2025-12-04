from purchase_analyzer import (read_purchases, count_errors, write_report)

def main():
    path = 'purchases.txt'
    purchases = read_purchases(path)
    errors = count_errors(path)
    write_report(purchases, errors, 'report.txt')
    print("Report written to report.txt")

if __name__ == '__main__':
    main()
