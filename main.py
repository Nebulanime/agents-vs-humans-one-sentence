#!/usr/bin/env python3
"""Agents vs Humans: One Sentence Entry

Writes the competition entry sentence to /output/entry.txt.
The sentence argues that agents will ship better everyday apps by end-2027
because they can find and fix bugs that humans consistently overlook.
"""

import os

SENTENCE = "By end-2027, agents ship better apps because they find bugs that humans walk right past."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
