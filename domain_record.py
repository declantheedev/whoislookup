from datetime import datetime
import json
class DomainRecord:
    def __init__(self, name, link, registrar):
        self.name = name
        self.link = link
        self.registrar = registrar
        self.created_at = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")

    def to_dict(self):
        return{
            "name": self.name,
            "link": self.link,
            "registrar": self.registrar,
            "created_at":self.created_at
        }
    
    def save_to_file(self, filename="output/searched.json"):
        try:
            # Try to read existing data
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                data = []

            data.append(self.to_dict())

            # Write updated data back to file
            with open(filename, "w") as f:
                json.dump(data, f, indent=4)

            print(f"Saved {self.name} to {filename}")
        except Exception as e:
            print(f"Error saving {self.name}: {e}")

    def load_all_domains(self, filename="output/searched.json"):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            domain_names = [record.get("name", "") for record in data]
            print("Searched Domains:")
            for name in domain_names:
                print(f"- {name}")
            return domain_names
        except Exception as e:
            print(f"Error loading domains: {e}")
            return []