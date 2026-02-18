import requests

MODEL_LINKS = [
    "https://teachablemachine.withgoogle.com/models/D55tw7Zhj/",
    "https://teachablemachine.withgoogle.com/models/6q3uozF2L/",
    "https://teachablemachine.withgoogle.com/models/AeUnVM1XG/",
    "https://teachablemachine.withgoogle.com/models/2ENRLiiYH/",
    "https://teachablemachine.withgoogle.com/models/WKB2rNjtp/"
]

def get_all_labels():
    print("🔍 Fetching labels from team models...\n")
    all_found_labels = []
    
    for i, link in enumerate(MODEL_LINKS, 1):
        metadata_url = link + "metadata.json"
        try:
            response = requests.get(metadata_url)
            data = response.json()
            labels = [label for label in data.get("labels", []) if label != "Background"]
            all_found_labels.extend(labels)
            print(f"✅ Model {i}: Found {len(labels)} items: {', '.join(labels)}")
        except Exception as e:
            print(f"❌ Model {i}: Could not connect. Check the link!")

    print("\n--- COPY THIS INTO YOUR logic.py ---")
    print("self.category_map = {")
    for label in sorted(list(set(all_found_labels))):
        # This formats it for your Python dictionary automatically
        clean_label = label.lower().replace(" ", "_")
        print(f"    '{clean_label}': 'unknown',  # TODO: Assign category")
    print("}")

if __name__ == "__main__":
    get_all_labels()