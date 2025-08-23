**Data-Driven AI Text Adventure**
  - Overview:
      - This is a text-based adventure game powered by AI. The game world (locations, items, and characters) is defined in CSV files, and player actions are dynamically interpreted using OpenAI’s API for immersive storytelling.
  - Features:
      - Dynamic narrative: AI responds to unrecognized actions.
      - Data-driven: Locations, items, and characters loaded from CSV.
      - Inventory system: Pick up items and interact with the world.
      - Safe and robust: Handles CSV parsing, numeric IDs, and connections safely
  - Installation:
      1. Clone the repository
         - git clone "https://github.com/Abubakar50C/DataDriven-Adventure"
         - "cd DataDriven-Adventure"
      2. Set up Python environment "python3 -m venv venv source venv/bin/activate"
      3. Install dependencies
         - pip install pandas openai python-dotenv"
      4. Add OpenAI API key
         - Create a .env file:
         - OPENAI_API_KEY=your_openai_api_key_here
  - How to play:
      - move : move to a connected location
      - pick [item] : pick up an item in your current location
      - inventory : view your collected items
      - quit : exit the game
      - any other input : sent to AI for dynamic narrative
  - License:
      - Feel free to use and modify as you please. ENJOY!
      
