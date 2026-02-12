def find_lines_containing(filename, keyword):
    results_of_matching_frequencies = []

    # open file correctly
    with open(filename, 'r') as source_file:

        for line_number, line_text in enumerate(source_file, start=1):

            # use keyword + case-insensitive search
            if keyword.lower() in line_text.lower():

                # append
                results_of_matching_frequencies.append(
                    (line_number, line_text.strip())
                )

    return results_of_matching_frequencies


# test
search_results = find_lines_containing('sample-file.txt', 'lorem')

print("The amount of matching lines found:", len(search_results))

for matching in search_results[:3]:
    line_number, text = matching
    print(f"Line {line_number}: {text}")
