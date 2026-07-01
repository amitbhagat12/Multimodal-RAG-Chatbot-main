import json
from pathlib import Path


# Input JSON file
JSON_FILE = Path("data/processed/merged_chunks.json")

# Output TXT file
OUTPUT_FILE = Path("data/processed/all_raw_chunks.txt")


def main():

    # Check file exists
    if not JSON_FILE.exists():
        print(f"ERROR: File not found -> {JSON_FILE}")
        return

    # Load chunks
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    total_chunks = len(chunks)

    print("\n" + "=" * 120)
    print("RAW CHUNKS EXTRACTION")
    print("=" * 120)
    print(f"Total Chunks Found: {total_chunks}")
    print("=" * 120)

    # Create output file
    with open(OUTPUT_FILE, "w", encoding="utf-8") as out:

        for i, chunk in enumerate(chunks, start=1):

            chunk_id = chunk.get("id", "N/A")
            text = chunk.get("text", "")

            metadata = chunk.get("metadata", {})
            source_file = metadata.get("source_file", "N/A")
            year = metadata.get("year", "N/A")
            page_number = metadata.get("page_number", "N/A")
            section = metadata.get("section", "")
            chunk_type = metadata.get("chunk_type", "N/A")

            header = (
                f"\n{'=' * 120}\n"
                f"CHUNK {i}/{total_chunks}\n"
                f"ID          : {chunk_id}\n"
                f"SOURCE FILE : {source_file}\n"
                f"YEAR        : {year}\n"
                f"PAGE        : {page_number}\n"
                f"SECTION     : {section}\n"
                f"TYPE        : {chunk_type}\n"
                f"CHARACTERS  : {len(text)}\n"
                f"WORDS       : {len(text.split())}\n"
                f"{'=' * 120}\n"
            )

            # Print to terminal
            print(header)
            print(text)

            # Save to TXT
            out.write(header)
            out.write(text)
            out.write("\n\n")

    print("\n" + "=" * 120)
    print("EXTRACTION COMPLETED")
    print("=" * 120)
    print(f"Total Chunks Processed : {total_chunks}")
    print(f"Output File            : {OUTPUT_FILE}")
    print("=" * 120)


if __name__ == "__main__":
    main()