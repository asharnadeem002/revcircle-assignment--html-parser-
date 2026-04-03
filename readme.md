# Medicare Guideline Parser

## Approach

The idea is pretty straightforward — parse the HTML with BeautifulSoup to get at the structured parts (like the ICD-10 table), and then use regex to pick up everything that's embedded in the paragraph text (CPT codes, ICD ranges, auth requirements). I went with this combo because the document has codes in two very different places: neatly laid out in a table, and scattered through free-text paragraphs. BeautifulSoup handles the DOM traversal, regex handles the pattern matching. Kept it simple, no over-engineering.

## How to Run

Make sure you have Python 3 and install the dependency:

```
pip install beautifulsoup4
```

Then just run it from the project folder:

```
python task.py
```

It reads `data.html` from the same directory and prints the extracted JSON to the console.