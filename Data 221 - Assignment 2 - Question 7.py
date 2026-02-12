import requests
from bs4 import BeautifulSoup

wikipedia_url = "https://en.wikipedia.org/wiki/Data_science"

# this is for the website to be treated like a browser
request_headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

response_page = requests.get(wikipedia_url, headers=request_headers)

#parsing html from page
page_content = BeautifulSoup(response_page.text, "html.parser")

page_title = page_content.find("title").get_text()
print("The page title is: ", page_title)

main_paragraph_from_article = page_content.find("div", {"id":"mw-content-text"})

parser_output = main_paragraph_from_article.find("div", {"class":"mw-parser-output"})

paragraph_taglist = parser_output.find_all("p")

for paragraph in paragraph_taglist:
    text_in_paragraph = paragraph.get_text().strip()
    if len(text_in_paragraph) >= 50:
            print("\nThe first paragraph:")
            print(text_in_paragraph)
            break
