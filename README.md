# Web Scraping Challenges

This repository contains **6 Python web scraping tasks** to practice HTML parsing, data extraction, and automation using `BeautifulSoup`.

---

## 1. Extract All Headings (h1, h2, h3)
**Goal:** Parse an HTML file and print all text from `<h1>`, `<h2>`, and `<h3>` tags.

**Example Output:**
```
Heading 1 Text
Subheading 1 Text
Subheading 2 Text
```

---

## 2. Extract Paragraphs and List Items
**Goal:** Get all text from `<p>` and `<li>` tags.

**Example Output:**
```
Paragraph text here
List item 1
List item 2
```

---

## 3. Extract Hyperlinks
**Goal:** Get all links (`href`) from `<a>` tags, along with the link text.

**Example Output:**
```python
[
    {"text": "Google", "url": "https://google.com"},
    {"text": "OpenAI", "url": "https://openai.com"}
]
```

---

## 4. Extract Image Sources and Alt Text
**Goal:** Get `src` and `alt` attributes from `<img>` tags.

**Example Output:**
```python
[
    {"src": "image1.jpg", "alt": "Description 1"},
    {"src": "image2.png", "alt": "Description 2"}
]
```

---

## 5. Table Data Extraction
**Goal:** Extract rows from an HTML table and store them as a list of dictionaries.

**Example Output:**
```python
[
    {"Name": "John", "Age": "30", "City": "New York"},
    {"Name": "Jane", "Age": "25", "City": "London"}
]
```

---

## 6. Featured Products Scraping Challenge
**HTML Structure Example:**
```html
<h2>Featured Products</h2>
<div class="products">
    <div class="product-card" data-id="101">
        <p class="name">Wireless Headphones</p>
        <p class="price" style="display: none;">$49.99</p>
        <p class="colors">Available colors: Black, White, Blue</p>
    </div>
</div>
```

**Goal:**  
Extract:
- Product ID: from `data-id` attribute
- Product Name: from `<p class="name">`
- Hidden Price: from `<p class="price" style="display: none;">`
- Available Colors: from `<p class="colors">` (remove the prefix "Available colors: ")

**Expected Output:**
```python
[
    {'id': '101', 'name': 'Wireless Headphones', 'price': '$49.99', 'colors': 'Black, White, Blue'},
    {'id': '102', 'name': 'Smart Speaker', 'price': '$89.99', 'colors': 'Grey, Black'},
    {'id': '103', 'name': 'Smart Watch', 'price': '$149.99', 'colors': 'Black, Silver, Gold'}
]
```

---

## ▶️ Usage
Open **Command Prompt as Administrator**  
(Required if your environment restricts file creation in the current directory)

1. Install dependencies:
```bash
pip install beautifulsoup4 requests
```

2. Run a challenge script:
```bash
python task6_scraper.py
```

---

## 📂 Files
- task1:`Extract_Text_Data.csv`
- task2:`Extract_Table_Data.csv`
- task3:`Product_Information.json`
- task4:`Form_Details.json`
- task5:`Video_Link.json`
- task6:`Featured_Products.json`
- `README.md`
- Website Files:`TestWebsite.zip`
- Source Code:`WebScraping.py`
---

## 💡 Tips
- Always inspect the HTML source to confirm tag names and attributes.
- Use `.get_text(strip=True)` to clean extracted text.
- For hidden elements, you can still scrape them if they exist in the HTML.
