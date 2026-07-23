import json
from pathlib import Path
from pydantic import BaseModel
from utility.lineageUtil import getWelcome
from utility.commonUtil import generate_etl_filename

# 1. Define a sample data structure
class UserProfile(BaseModel):
    username: str
    email: str
    is_active: bool

print(generate_etl_filename())
# 2. Create an instance with data
data = UserProfile(username="johndoe", email="john@example.com", is_active=True)

# 3. Specify a target path (even if the 'settings' folder does not exist yet)
output_path = "output/user_config.json"

# 4. Your code snippet executing the save process
out = Path(output_path)
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(data.model_dump(), indent=2), encoding="utf-8")

print(f"Successfully saved file to: {out.resolve()}")