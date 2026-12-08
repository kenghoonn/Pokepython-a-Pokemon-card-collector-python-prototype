import requests
import csv
import os
#defining my base_url, which is thing i use to search for later,
#as well as my portfolio.csv which im creating
BASE_URL = "https://api.tcgdex.net/v2/en"
CSV_FILE = "portfolio.csv"
 # Safely grab marketPrice
 # without crashing code if a card isn't holofoil
def get_price(card):
    tcg = (card.get("pricing") or {}).get("tcgplayer") or {}
    for item in tcg.values():
        if isinstance(item, dict) and item.get("marketPrice"):
            return item["marketPrice"]
    return 0.0



def get_card_variations_rest(name: str, local_id: str | int):
    clean_id = str(local_id).strip()
    unpadded_id = clean_id.lstrip("0") or "0" if clean_id.isdigit() else clean_id  #lstrip("0") strips from left side i.e strip 002 to 2
    padded_id = unpadded_id.zfill(3) if unpadded_id.isdigit() else clean_id
    valid_ids = {clean_id, unpadded_id, padded_id}

    # Finding cards by name
    briefs = requests.get(f"{BASE_URL}/cards", params={"name": name}, timeout=10).json()


    #make an empty list first
    results = []

    #making sure each character matches in the summary
    for c in briefs:
        if c["localId"] not in valid_ids:
            continue
        card = requests.get(f"{BASE_URL}/cards/{c['id']}", timeout=10).json()



        #since i only care about name, set, id and market price, i append this all to the empty list
        results.append({
            "name": card["name"],
            "set": card["set"]["name"],
            "id": card["id"],
            "market_price": get_price(card),  #get_price(card) is defined above

        })

    return results



def save_card(card, filename=CSV_FILE):
    file_exists=os.path.isfile(filename)
    fieldnames=["name","set","id","bought_price","market_price","net"]
    #setting the names of the titles in order

    with open(filename, "a", newline="") as file: #to store pokemon info, i use csv.Dictwriter with "a"
        writer= csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists:  #useful trick to write the header the first time im making file only, so it doesnt repeat
            writer.writeheader()
        writer.writerow(card)
    print(f"Saved {card['name']} ({card['set']}), bought for {card['bought_price']} to {filename}!")




def compare_portfolio(filename=CSV_FILE):


    total_net=0

    with open(filename,"r",newline="") as file:
        for row in csv.DictReader(file): #now, im just comparing prices, no need to edit anything, so i use csv.Dictreader
            card=requests.get(f"{BASE_URL}/cards/{row['id']}",  timeout=10).json()
            bought=float(row["bought_price"])
            live=float(get_price(card))


            net = live - bought

            total_net += net
            print(f"{row['name']}, {row['set']}: paid ${bought:.2f} -> now ${live:.2f} ({net:+.2f})")

        label = "Net gain" if total_net >= 0 else "Net loss"
        print(f"\n{label}: {total_net:+.2f}")





def main():
    option=input("1. Add a card\n2. Compare Portfolio\nChoose (1 OR 2)")

    if option =="2":
        compare_portfolio()
        return  #return here is used exactly like break, but since theres no loop i can juse use return for purpose of breaking



    try:
        name = input("What's your card name? (e.g Blastoise)\n").title().strip()
        raw_num = input("Card number (e.g., 002 or 002/102)\n").strip()
        local_id = raw_num.split("/")[0].strip()

        result = get_card_variations_rest(name, local_id)

        if not result:
            print("No matching cards found.")
            return None

        print(f"\nFound {len(result)} matching cards! Choose the card that fits yours:\n")

        # Goal: Print each card details cleanly instead of dumping the raw list
        for i, item in enumerate(result, start=1):
             price = f"${item['market_price']}" if item["market_price"] else "N/A"
             print(f"{i}. {item['name']}, {item['set']}, {price}")

        user_choice = int(input(f"\n1-{len(result)}\n"))
        if 1 <= user_choice <= len(result):
            card=(result[user_choice - 1])
            card["bought_price"] = float(input("How much did you pay for it? $"))
            net = card["market_price"] - card["bought_price"]
            card["net"] = f"{net:+.2f}"

            save_card(card)
        #i have to -1 here as:im grabbing item out of the result list []
        #because python indexing starts from 0, i need to -1 to their input to be accurate
        else:
            raise ValueError("Please type in given range")

    except ValueError:
        print("Number and card has no valid entry")

if __name__ == "__main__":
    main()
