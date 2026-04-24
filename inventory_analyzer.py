import csv


def safe_parse_int(value):
    """Safely parse a value to integer, returning 0 for invalid/messy data."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return 0


def main():
    with open('inventory_data.csv', 'r') as f:
        reader = csv.DictReader(f)
        
        print("Items needing reorder:")
        print("-" * 40)
        
        for row in reader:
            stock_level = safe_parse_int(row['stock_level'])
            reorder_threshold = safe_parse_int(row['reorder_threshold'])
            
            if stock_level < reorder_threshold:
                print(f"Product ID: {row['product_id']}")
                print(f"Category: {row['category']}")
                print(f"Stock Level: {stock_level}")
                print("-" * 40)


if __name__ == '__main__':
    main()