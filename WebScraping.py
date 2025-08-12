import requests #import requests to fetch the HTML page
from bs4 import BeautifulSoup #import BeautifulSoup to parse the HTML content
import csv #import csv to handle CSV file operations
import json #import json to handle JSON file operations
import re #import re for regular expression operations (Used in Task 6)


url = "https://baraasalout.github.io/test.html" # URL of the HTML page to scrape
page = requests.get(url) # Fetch the page content
soup = BeautifulSoup(page.content, "html.parser") # Parse the HTML content using BeautifulSoup

################################################# 1. Extract Text Data Task ########################################################## 

h1_results = soup.find_all("h1") # Find all <h1> tags
h2_results = soup.find_all("h2") # Find all <h2> tags
p_results = soup.find_all("p") # Find all <p> tags
li_results = soup.find_all("li") # Find all <li> tags

rows = [] # Initialize a list to store the extracted data
for tag in h1_results:
    rows.append(['Heading', tag.get_text(strip=True)]) # Extract text from <h1> tags and append to the list
for tag in h2_results:
    rows.append(['Heading', tag.get_text(strip=True)]) # Extract text from <h2> tags and append to the list
for tag in p_results:
    rows.append(['Paragraph', tag.get_text(strip=True)]) # Extract text from <p> tags and append to the list
for tag in li_results:
    rows.append(['List Item', tag.get_text(strip=True)]) # Extract text from <li> tags and append to the list

with open('Extract_Text_Data.csv', 'w', newline='', encoding='utf-8') as f: # Open a CSV file to write the extracted data
    writer = csv.writer(f) # Create a CSV writer object
    writer.writerow(['Type', 'Content']) # Write the header row
    writer.writerows(rows) # Write the extracted rows to the CSV file

print("Extract_Text_Data.csv file is created")
# ================================================================================================================================


################################################# 2. Extract Table Data Task ##########################################################

table = soup.find("table") # Find the first <table> tag in the HTML
#print("Table found:\n", table)
table_rows = table.find_all("tr") # Find all <tr> tags in the table

table_data = [] # Initialize a list to store the table data
for row in table_rows[1:]:  # For loop for all rows but skip the header row
    cols = row.find_all("td") # Find all <td> tags in the row
    product_name = cols[0].get_text(strip=True) # Extract text from the first <td> tag (Product Name)
    price = cols[1].get_text(strip=True) # Extract text from the second <td> tag (Price)
    stock = cols[2].get_text(strip=True) # Extract text from the third <td> tag (Stock Status)
    table_data.append([product_name, price, stock]) # Append the extracted data to the list
#print("Table Data in list:\n", table_data)

with open('Extract_Table_Data.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Product Name', 'Price', 'Stock Status'])
    writer.writerows(table_data)

print("Extract_Table_Data.csv file is created")
# =========================================================================================================================================================


################################################# 3. Extract Product Information (Cards Section) Task ##########################################################

cards = soup.find_all("div", style=lambda v: v and "border" in v) # Find all <div> tags with style containing 'border'
#print("Cards found:\n", cards)
products = [] # Initialize a list to store product information
for card in cards:
    # Title inside first <strong>
    title_tag = card.find("strong") # Find the first <strong> tag inside the card
    title = title_tag.get_text(strip=True) if title_tag else "" # Extract text from the <strong> tag

    # All <p> tags (price is second, stock is third)
    p_tags = card.find_all("p") # Find all <p> tags inside the card
    price = p_tags[1].get_text(strip=True) if len(p_tags) > 1 else "" # Extract text from the second <p> tag (Price)
    stock = p_tags[2].get_text(strip=True) if len(p_tags) > 2 else "" # Extract text from the third <p> tag (Stock Status)

    # Button text
    button = card.find("button") # Find the first <button> tag inside the card
    button_text = button.get_text(strip=True) if button else "" # Extract text from the <button> tag

    products.append({"title": title, "price": price, "stock": stock, "button": button_text}) # Append the extracted product information to the list

with open("Product_Information.json", "w", encoding="utf-8") as f: # Open a JSON file to write the product information
    json.dump(products, f, indent=4, ensure_ascii=False) # Dump the product information list into the JSON file

print("Product_Information.json file is created")

# ==================================================================================================================================


################################################# 4. Extract Form Details Task ##########################################################

form = soup.find("form") # Find the first <form> tag in the HTML
inputs = form.find_all("input") # Find all <input> tags inside the form

form_details = [] # Initialize a list to store form details
for inp in inputs: # Loop through each <input> tag
    field_name = inp.get("name", "") # Get the name attribute of the input tag
    field_type = inp.get("type", "") # Get the type attribute of the input tag
    default_value = inp.get("value", "") # Get the value attribute of the input tag
    form_details.append({ "name": field_name, "type": field_type, "default_value": default_value}) # Append the form details to the list 

with open("Form_Details.json", "w", encoding="utf-8") as f: # Open a JSON file to write the form details
    json.dump(form_details, f, indent=4, ensure_ascii=False) # Dump the form details list into the JSON file

print("Form_Details.json file is created")
# ================================================================================================================================


################################################# 5. Extract Video Link Task ##########################################################

iframe = soup.find("iframe") # Find the first <iframe> tag in the HTML
video_link = iframe.get("src") if iframe else None # Get the src attribute of the iframe tag

with open("Video_Link.json", "w", encoding="utf-8") as f: # Open a JSON file to write the video link  
    json.dump({"video_link": video_link}, f, indent=4, ensure_ascii=False) # Dump the video link into the JSON file

print("Video_Link.json file is created")
# =========================================================================================================================================


################################################# 6. Featured Products Challenge Task ##########################################################

cards = soup.select(".products .product-card")  # Find all product cards with class "product-card" inside the "products" section (matches <div class="product-card" data-id="...">)

featured_list = [] # Initialize a list to store featured products
for card in cards: # Loop through each product card
    # product id from data-id attribute
    product_id = card.get("data-id", "").strip() # Get the data-id attribute of the card, which is the product ID, "" if not found

    # name (p.name)
    name_tag = card.select_one(".name") # Find the first element with class "name" inside the card
    name = name_tag.get_text(strip=True) if name_tag else "" # Extract text from the "name" element, "" if not found

    # price (p.price) - style="display:none" doesn't matter for BeautifulSoup
    price_tag = card.select_one(".price") # Find the first element with class "price" inside the card
    price = price_tag.get_text(strip=True) if price_tag else "" # Extract text from the "price" element, "" if not found

    # colors (p.colors) - remove leading "Available colors:" if present
    colors_tag = card.select_one(".colors") # Find the first element with class "colors" inside the card
    colors_text = colors_tag.get_text(strip=True) if colors_tag else "" # Extract text from the "colors" element, "" if not found
    colors = re.sub(r'(?i)^available colors:\s*', '', colors_text).strip() # Remove "Available colors:" from the text and strip whitespace

    featured_list.append({"id": product_id, "name": name, "price": price, "colors": colors}) # Append the extracted product information to the list

with open("Featured_Products.json", "w", encoding="utf-8") as f: # Open a JSON file to write the featured products
    json.dump(featured_list, f, indent=4, ensure_ascii=False) # Dump the featured products list into the JSON file

print(f"Featured_Products.json file is created")
#print(featured_list)