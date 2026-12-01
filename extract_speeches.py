#!/usr/bin/env python3
"""\
Python script that extracts Barack Obama speeches from the XML-files archived
at https://hdl.handle.net/10050/00-0000-0000-0003-C53B-4
and saves them as individual txt-files.

Usage:

python obama.py PATH/TO/the_barack_obama_corpus_2010.xml

This will create the folder `PATH/TO/the_barack_obama_corpus_2010`,
then save each speech as an individual txt-file inside.

XML data format (source example: https://hdl.handle.net/10050/00-0000-0000-0003-CEE5-F):

<?xml version='1.0' encoding='utf-8'?>
<Speeches>
  <Speech Id="add_pub_25_12_10_rep">
    <Title>Weekly Address: The President and First Lady Extend Christmas Greeting and Urge Americans to Support the Troops and Their Families</Title>
    <Date>2010-12-25</Date>
    <Type>address</Type>
    <Audience>general</Audience>
    <Topics>
      <Topic>representation</Topic>
    </Topics>
    <Location>United States</Location>
    <Source>https://obamawhitehouse.archives.gov/the-press-office/</Source>
    <Content>...</Content>
  </Speech>
  <Speech>
    ...
  </Speech>
  <Speech>
    ...
  </Speech>
</Speeches>
"""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def local_name(tag: str) -> str:
    """Return an XML tag without its optional namespace prefix."""
    return tag.rsplit("}", 1)[-1]


def element_text(element: ET.Element) -> str:
    """Collect an element's text, including text nested in child elements."""
    return "".join(element.itertext()).strip()


def extract(xml_path: Path) -> int:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    output_dir = xml_path.parent / xml_path.stem
    output_dir.mkdir(parents=True, exist_ok=True)
    count = 0

    for speech in root.iter():
        if local_name(speech.tag) != "Speech":
            continue

        speech_id = speech.get("Id")
        if not speech_id:
            raise ValueError("A <Speech> element is missing its Id attribute")
        if Path(speech_id).name != speech_id or speech_id in {".", ".."}:
            raise ValueError(f"Unsafe Speech Id for a filename: {speech_id!r}")

        metadata: list[str] = []
        content: str | None = None
        for child in speech:
            name = local_name(child.tag)
            if name == "Topics":
                value = ", ".join(
                    element_text(topic)
                    for topic in child
                    if local_name(topic.tag) == "Topic" and element_text(topic)
                )
            else:
                value = element_text(child)
            if name == "Content":
                content = value
            else:
                metadata.append(f"{name}: {value}")

        if content is None:
            content = ""

        output_path = output_dir / f"{speech_id}.txt"
        output_path.write_text("\n".join(metadata) + "\n\n" + content + "\n", encoding="utf-8")
        count += 1

    return count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xml_file", type=Path, help="path to the corpus XML file")
    args = parser.parse_args()

    try:
        count = extract(args.xml_file)
    except (OSError, ET.ParseError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Extracted {count} speeches to {args.xml_file.parent / args.xml_file.stem}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
