import json
from pathlib import Path


def render(data: dict, template: str) -> str:
    count = data["candidate_count"]
    locations = data["locations"]
    if type(count) is not int or count < 0:
        raise ValueError("candidate_count must be a non-negative integer")
    if not isinstance(locations, list) or len(locations) > count:
        raise ValueError("locations must be a list with at most candidate_count entries")
    coordinates = "Coordinates: not provided"
    if locations:
        first = locations[0]
        coordinates = f"Coordinates: {first['lat']}, {first['lon']}"
    conclusion = (
        "These anomalies suggest previously undocumented land use or settlements..."
        if count else "No candidate sites were identified in this analysis."
    )
    return template.format(
        abstract="This project uses NDVI anomaly detection to identify potential archaeological sites in the Amazon...",
        background="The Amazon basin holds many secrets...",
        methodology=f"We used {', '.join(data['algorithms'])} on NDVI data to extract anomaly regions...",
        key_findings=f"Maximum NDVI: {data['max_ndvi']}, Candidate Sites: {count}",
        interpretation=data["cultural_context"] + "\n\n" + data["fuwa_insight"],
        conclusion=conclusion,
        metadata=coordinates,
        footnote="Generated with ❤️ and Codex.",
    )


def main() -> None:
    data = json.loads(Path("results.json").read_text(encoding="utf-8"))
    report = render(data, Path("template.md").read_text(encoding="utf-8"))
    Path("generated_report.md").write_text(report, encoding="utf-8")
    print("✅ Report generated successfully: generated_report.md")


if __name__ == "__main__":
    main()
