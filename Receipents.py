# Receipents.py
import csv

def get_target_list(csv_file="receipents.csv"):
    contacts = []
    try:
        # 'utf-8-sig' handles the hidden Excel character that usually causes KeyErrors
        with open(csv_file, mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            
            # This line fixes the 'KeyError': it strips spaces and lowers case for all headers
            reader.fieldnames = [field.strip().lower() for field in reader.fieldnames]
            
            for row in reader:
                # Only add rows that aren't empty
                if any(row.values()):
                    contacts.append(row)
    except FileNotFoundError:
        print(f"Error: {csv_file} not found!")
        return []

    if not contacts:
        print("CSV is empty or formatting is incorrect.")
        return []

    print(f"\nContacts found in database: {len(contacts)}")
    print("1. Send to ALL")
    print("2. Send to SPECIFIC names (separated by comma)")
    
    choice = input("Select (1/2): ").strip()

    if choice == '1':
        return contacts
    
    elif choice == '2':
        # You can now enter: V, Vi
        raw_input = input("Enter names separated by commas: ").strip()
        
        # Create a list of names to search for, all lowercase and cleaned
        search_names = [name.strip().lower() for name in raw_input.split(',')]
        
        filtered = []
        for c in contacts:
            # We use .get() to avoid crashing if 'name' is missing
            contact_name = c.get('name', '').strip().lower()
            
            # Check for an exact match within your comma-separated list
            if contact_name in search_names:
                filtered.append(c)
        
        if not filtered:
            print(f"No matching names found for: {', '.join(search_names)}")
            return []
        
        print(f"Targeting {len(filtered)} recipients: {', '.join([c['name'] for c in filtered])}")
        return filtered

    return []