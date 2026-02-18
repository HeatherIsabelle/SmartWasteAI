import json

class WasteEngine:
    def __init__(self, data_path="global_rules.json"):
        self.data_path = data_path
        
        # CATEGORY MAP: Matches AI labels to materials
        # Includes your team's specific labels (with typos like 'batterires')
        self.category_map = {
            "plastic_bottle": "plastic",
            "plastic_bag": "plastic",
            "plastic": "plastic",
            "metal": "metal",
            "batterires": "hazardous",     
            "light_bulbs": "hazardous",    
            "facial_masks": "sanitary",
            "wood_scraps": "construction",
            "wooden_box": "construction",
            "old_furniture": "construction",
            "natural_fiber_basket": "textile",
            "old_towel": "textile",
            "old_shirt": "textile",
            "old_jean": "textile",
            "old_shoe": "textile",
            "old_slipper": "textile",
            "yogurt_cup": "plastic",
            "newspaper": "paper",
            "cardboard_box": "paper",
            "soda_can": "metal",
            "wine_bottle": "glass",
            "battery": "hazardous",
            "lightbulb": "hazardous"
        }

    def _load_data(self):
        try:
            with open(self.data_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {"rules": []}

    def _get_special_note(self, material):
        # Realistic pro-tips for when no local rule exists
        notes = {
            "plastic": "Pro-tip: A quick rinse helps machines identify this plastic! 🚰",
            "hazardous": "⚠️ DANGER: Contains chemicals. Please take to a collection point.",
            "textile": "Keep it dry! Wearable items can be donated. 👕",
            "sanitary": "Non-recyclable. Seal tightly in a bag before disposal.",
            "paper": "Keep it dry. Food-stained paper goes in general waste. 🍕",
            "construction": "Heavy material. Take to a specialized construction waste center.",
            "glass": "Handle with care. Rinse and place in glass recycling if available."
        }
        return notes.get(material, "Follow local disposal guidelines.")

    def get_disposal_info(self, city, item):
        data = self._load_data()
        search_city = str(city).strip().lower()
        # Cleaning input to match dictionary keys (lowercase + underscores)
        search_item = str(item).strip().lower().replace(" ", "_")
        
        item_material = self.category_map.get(search_item, "unknown")
        
        # TIER 1: EXACT LOCAL MATCH (City + Item)
        # Priority search in global_rules.json
        for rule in data["rules"]:
            if rule["state"].lower() == search_city and rule["waste"].lower() == search_item:
                return {
                    "action": rule["bin"].replace("_", " ").upper(),
                    "note": f"Material: {rule['material']}. " + ("🚰 Quick rinse recommended!" if rule['clean'] else "✅ Ready to dispose."),
                    "location": f"{rule['state'].title()} Local"
                }

        # TIER 2: LOCAL CATEGORY MATCH (City + generic_material)
        # Used if specific item isn't in JSON but the material is known for that city
        category_search = f"generic_{item_material}"
        for rule in data["rules"]:
            if rule["state"].lower() == search_city and rule["waste"].lower() == category_search:
                return {
                    "action": rule["bin"].replace("_", " ").upper(),
                    "note": self._get_special_note(item_material),
                    "location": f"{rule['state'].title()} ({item_material.upper()} Match)"
                }

        # TIER 3: GLOBAL CATEGORY MATCH (New/Fake Cities like 'Findland')
        # This is what was missing! It shows the Special Note regardless of city
        if item_material != "unknown":
            return {
                "action": f"{item_material.upper()} DISPOSAL",
                "note": self._get_special_note(item_material),
                "location": "Global Standard"
            }

        # TIER 4: FINAL FALLBACK
        # Shown only if both location and item are unrecognized
        return {
            "action": "GENERAL WASTE",
            "note": "No specific local or category rule found. Dispose safely.",
            "location": "Final Fallback"
        }

engine = WasteEngine()