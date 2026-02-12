import requests
from bs4 import BeautifulSoup

wikipedia_url = "https://en.wikipedia.org/wiki/Data_science"

request_headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

response_page = requests.get(wikipedia_url, headers=request_headers)

page_content = BeautifulSoup(response_page.text, "html.parser")

page_title = page_content.find("title").get_text()
print("The page title is: ", page_title)

main_from_article = page_content.find("div", {"id":"mw-content-text"})

parser_output = main_from_article.find("div", {"class":"mw-parser-output"})

heading_section = parser_output.find_all("h2")

exclude_keywords = ["References", "External links", "See also", "Notes"]
list_of_clean_headings = []

for heading in heading_section:
    text_heading = heading.get_text().replace("[edit]", "").strip()

    valid_heading = not any(word in text_heading for word in exclude_keywords)

    if text_heading and valid_heading:
        list_of_clean_headings.append(text_heading)

with open('headings.txt', 'w', encoding='utf-8') as file_output:
    for heading in list_of_clean_headings:
        file_output.write(heading + "\n")

print("Headings saved to headings.txt")
