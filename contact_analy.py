from collections import Counter
from contact_book import contact

def analys():
    if not contact:
        print("no contact is present in contact book")
    else:
        length = len(contact)
        print(f" total number of contact is  : {length}")
        d  = []
        for name,details in contact.items():
            email = details.get("email")
            domain = email.split("@")[1]
            d.append(domain)
        c = Counter(d)
        print(f"the most common domain is  : {c.most_common(2)}")