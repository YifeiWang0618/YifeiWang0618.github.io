"""Convert the website's CV data into a RenderCV-compatible input file."""

from pathlib import Path

import yaml

source = yaml.safe_load(Path("_data/cv.yml").read_text())["cv"]
sections = {}
for title, entries in source["sections"].items():
    converted = []
    for entry in entries:
        if title == "Awards":
            converted.append(
                {"name": entry["title"], "date": str(entry["date"]), "summary": entry.get("awarder", "")}
            )
        elif title == "Skills":
            converted.append({"label": entry["name"], "details": ", ".join(entry["keywords"])})
        elif title == "Languages":
            converted.append({"label": entry["name"], "details": entry["summary"]})
        elif title == "Academic Interests":
            converted.append({"label": entry["name"], "details": ", ".join(entry["keywords"])})
        else:
            converted.append(
                {key: value for key, value in entry.items() if key not in {"url", "studyType"}}
            )
    sections[title] = converted

cv = {
    "name": source["name"],
    "email": source["email"].split(" ｜ ")[0],
    "website": source["website"],
    "sections": sections,
}
Path("_data/rendercv_input.yml").write_text(
    yaml.safe_dump({"cv": cv}, allow_unicode=True, sort_keys=False)
)
