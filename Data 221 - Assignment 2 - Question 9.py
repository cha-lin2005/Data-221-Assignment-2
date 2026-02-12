import requests
import pandas as pd
from bs4 import BeautifulSoup

machine_learning_wikipedia_url = "https://en.wikipedia.org/wiki/Machine_learning"

# copied from previous questions
request_headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

page_response = requests.get(machine_learning_wikipedia_url, headers=request_headers)
parsed_wiki = BeautifulSoup(page_response.text, features='html.parser')

article_content = parsed_wiki.find(id="mw-content-text")

tables_in_main_content = article_content.find_all('table')

table_needed = None

for table in tables_in_main_content:
    table_rows = table.find_all("tr")
    if len(table_rows) >=3:
        table_needed = table
        break

if table_needed:
    rows_extracted = []
    tag_headers = table_needed.find_all('th')

    rows_body = table_needed.find_all("tr")
    for row in rows_body:
        columns = row.find_all(['td', 'th'])
        row_contents = [cell.get_text().strip() for cell in columns]
        if row_contents:
            rows_extracted.append(row_contents)

maximum_column_count = max(len(row)
                           for row in rows_extracted)

if tag_headers and len(rows_extracted[0]) == maximum_column_count:
    headers_table = rows_extracted.pop()
else:
    headers_table = [f"col[i+1" for i in range (maximum_column_count)]

machine_learning_dataframe = pd.DataFrame(rows_extracted)

if len(machine_learning_dataframe.columns) < maximum_column_count:
    for i in range(len(machine_learning_dataframe.columns), maximum_column_count):
        machine_learning_dataframe[i] = " "

machine_learning_dataframe.columns = headers_table
machine_learning_dataframe.fillna(" ", inplace=True)
machine_learning_dataframe.to_csv("wiki_table.csv", index=False)