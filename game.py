import pandas as pd
from ai import get_ai_response

# -----------------------
# Load CSV data safely
# -----------------------
locations = pd.read_csv("data/locations.csv")
locations['id'] = locations['id'].astype(int)
locations['connections'] = locations['connections'].apply(
    lambda x: [int(float(i.strip())) for i in str(x).split(',')] if pd.notna(x) else []
)

items = pd.read_csv("data/items.csv")
items['id'] = items['id'].astype(int)
items['location_id'] = items['location_id'].astype(int)

characters = pd.read_csv("data/characters.csv")
characters['id'] = characters['id'].astype(int)
characters['location_id'] = characters['location_id'].astype(int)

# -----------------------
# Player inventory
# -----------------------
inventory = []

# -----------------------
# Helper functions
# -----------------------
def display_location(location_id):
    loc_df = locations[locations['id'] == location_id]
    if loc_df.empty:
        print(f"Error: Location ID {location_id} not found!")
        return None
    loc = loc_df.iloc[0]
    
    print(f"\n=== {loc['name']} ===")
    print(loc['description'])
    
    # Display items
    items_here = items[items['location_id'] == location_id]
    if not items_here.empty:
        print("\nItems here:")
        for _, row in items_here.iterrows():
            print(f"- {row['name']}: {row['description']}")
    
    # Display characters/NPCs
    npcs_here = characters[characters['location_id'] == location_id]
    if not npcs_here.empty:
        print("\nCharacters here:")
        for _, row in npcs_here.iterrows():
            print(f"- {row['name']}: {row['description']}")
    
    return loc

def pick_up_item(item_name, location_id):
    global inventory
    item_df = items[(items['name'].str.lower() == item_name.lower()) & (items['location_id'] == location_id)]
    if item_df.empty:
        print("No such item here.")
        return
    item = item_df.iloc[0]
    inventory.append(item['name'])
    # Remove item from location
    items.loc[item_df.index, 'location_id'] = 0
    print(f"You picked up {item['name']}.")

def show_inventory():
    if inventory:
        print("\nYour inventory:")
        for i in inventory:
            print(f"- {i}")
    else:
        print("\nYour inventory is empty.")

# -----------------------
# Main game loop
# -----------------------
def start_game():
    print("Welcome to the AI Text Adventure!\n")
    current_location_id = 1  # starting location
    
    while True:
        loc = display_location(current_location_id)
        if loc is None:
            break
        
        print("\nActions: move, pick [item], inventory, quit, or anything else (AI will respond)")
        action = input("> ").strip().lower()
        
        if action == "quit":
            print("Thanks for playing!")
            break
        
        elif action.startswith("pick "):
            item_name = action[5:]
            pick_up_item(item_name, current_location_id)
        
        elif action == "inventory":
            show_inventory()
        
        elif action == "move":
            if loc['connections']:
                print(f"Connected locations: {loc['connections']}")
                try:
                    next_id = int(input("Enter the ID of the location you want to go to: "))
                    if next_id in loc['connections']:
                        current_location_id = next_id
                    else:
                        print("You can't go there from here.")
                except ValueError:
                    print("Invalid input. Enter a number.")
            else:
                print("There are no locations to move to from here.")
        
        else:
            # AI dynamic narrative
            ai_prompt = f"You are a text adventure AI. Player is at {loc['name']} and chooses to '{action}'. Describe what happens next."
            ai_output = get_ai_response(ai_prompt)
            print("\n" + ai_output)

# -----------------------
# Run the game
# -----------------------
if __name__ == "__main__":
    start_game()