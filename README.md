## Adobe India Hackathon - Round 1A Solution

This repository contains the solution for **Round 1A** of the Adobe India Hackathon. The objective is to extract meaningful hierarchical structure and outline information from academic or formal PDFs using a lightweight and scalable approach.

---

## Problem Statement

Given a collection of PDFs, identify and extract the structural **outline (headings/subheadings)** of each document, emulating the semantic hierarchy that a human reader would intuitively identify.

---

## Solution Overview

The solution is designed to process a batch of PDFs and generate structured JSON output representing the document outlines. Here's a breakdown:

## Tools & Libraries Used

- **Python 3.9**
- **PyPDF2**: For parsing PDF metadata like titles and basic structure.
- **pdfplumber**: For accurate extraction of text along with detailed font properties.
- **os, json, re**: For file handling and regex-based text filtering.

## Methodology

1. **PDF Loading**: Each document is read using `pdfplumber`, extracting text, fonts, and positional data.
2. **Heading Detection**:
   - **Font Size Variation**: Larger font sizes indicate higher-level headings.
   - **Font Family Changes**: Bold/italic changes often signify headings.
   - **Text Case**: Title Case and ALL CAPS are considered potential headings.
   - **Whitespace and Positioning**: Used to group related elements hierarchically.
3. **Metadata Collection**:
   - PDF metadata (title, author) extracted using `PyPDF2`.
4. **Output Structure**:
   Each output JSON includes the extracted hierarchical structure.

---

## Directory Structure
Challenge_1a/
├── Dockerfile
├── README.md
├── requirements.txt
├── process_pdfs.py
└── sample_dataset/
├── pdfs/
│ ├── E0CCG5S239.pdf
│ ├── STEMPathwaysFlyer.pdf
│ └── ...
└── outputs/
├── E0CCG5S239.json
├── STEMPathwaysFlyer.json
└── ...

