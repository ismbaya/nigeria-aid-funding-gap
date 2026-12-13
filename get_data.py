"""Download the public HDX files this project uses into ./data/raw/ (run once)."""
from pathlib import Path
import urllib.request

HDX = "https://data.humdata.org/dataset"
FILES = {
    "nga_hpc_needs_2025.csv": f"{HDX}/nigeria-humanitarian-needs/resource/eabf27a5-0e1a-451d-949f-6cd13e759749/download/nga_hpc_needs_api_2025.csv",
    "nga_hpc_needs_2024.csv": f"{HDX}/nigeria-humanitarian-needs/resource/a7a94625-3ef4-4c6b-aaad-10a950a38bb7/download/nga_hpc_needs_api_2024.csv",
    "fts_requirements_funding_nga.csv": f"{HDX}/45e19246-bf64-4798-ad45-404926a701ed/resource/9366b64d-b14f-4be8-8782-841be36fa81a/download/fts_requirements_funding_nga.csv",
    "fts_requirements_funding_cluster_nga.csv": f"{HDX}/45e19246-bf64-4798-ad45-404926a701ed/resource/b2b7340f-8788-47fd-9924-279590cfdc2d/download/fts_requirements_funding_cluster_nga.csv",
    "fts_incoming_funding_nga.csv": f"{HDX}/45e19246-bf64-4798-ad45-404926a701ed/resource/a4b756d0-46ea-4e2b-9744-279bd1945e9d/download/fts_incoming_funding_nga.csv",
}

def main():
    out = Path(__file__).resolve().parent / "data" / "raw"
    out.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        dest = out / name
        if dest.exists():
            print("skip", name); continue
        print("get ", name)
        req = urllib.request.Request(url, headers={"User-Agent": "portfolio-data-projects/1.0"})
        with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
            f.write(r.read())
    print("done")

if __name__ == "__main__":
    main()
