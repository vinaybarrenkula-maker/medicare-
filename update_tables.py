import os
import re

dir_path = r"c:\HOSPITAL"

for filename in os.listdir(dir_path):
    if filename.endswith(".md") and filename != "README.md" and filename != "task.md" and filename != "walkthrough.md" and filename != "implementation_plan.md":
        filepath = os.path.join(dir_path, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        def replace_header(match):
            date = match.group(1).strip()
            team_id = match.group(2).strip() if match.group(2) else ""
            proj_name = "**BOOK A DOCTOR**"
            
            table = f"| Date | {date} |\n| :--- | :--- |\n| Team ID | {team_id} |\n| Project Name | {proj_name} |"
            
            if match.group(4) is not None:
                marks = match.group(4).strip()
                table += f"\n| Maximum Marks | {marks} |"
            
            return table + "\n"

        pattern = r"\*\*Date:\*\*\s*([^\n]*)\n\*\*Team ID:\*\*\s*([^\n]*)\n\*\*Project Name:\*\*\s*([^\n]*)\n(?:\*\*Maximum Marks:\*\*\s*([^\n]*)\n)?"
        
        new_content = re.sub(pattern, replace_header, content, count=1)
        
        if new_content != content:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(new_content)
            print(f"Updated {filename}")
        else:
            print(f"No match found in {filename}")
