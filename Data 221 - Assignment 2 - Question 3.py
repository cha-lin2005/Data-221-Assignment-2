import string

file_name = "sample-file.txt"

with open(file_name, "r") as file_connections:
    entire_text_file_content_as_string = file_connections.read()

# split!
tokens_split_from_text_file_content = entire_text_file_content_as_string.split()

# code from question one converting to lowercase
tokens_converted_to_lowercase = []

for token in tokens_split_from_text_file_content:
    tokens_converted_to_lowercase.append(token.lower())

# code from question 1
punctuation_characters_to_remove_from_tokens = string.punctuation

tokens_with_punctuation_removed_from_beginning_and_end = []

for token in tokens_converted_to_lowercase:
    tokens_with_punctuation_removed_from_beginning_and_end.append(
        token.strip(punctuation_characters_to_remove_from_tokens))

#  code from question 1
tokens_containing_two_or_more_alphabetic_characters = []

for token in tokens_with_punctuation_removed_from_beginning_and_end:
    alphabetic_character_count_in_token = 0

    for character in token:
        if character.isalpha():
            alphabetic_character_count_in_token += 1

    if alphabetic_character_count_in_token >= 2:
        tokens_containing_two_or_more_alphabetic_characters.append(token)

# bigrams using list for storing
bigrams_constructed_from_consecutive_cleaned_words = []

for token_index in range(len(tokens_containing_two_or_more_alphabetic_characters) - 1):
    bigrams_constructed_from_consecutive_cleaned_words.append(
        tokens_containing_two_or_more_alphabetic_characters[token_index]
        + " "
        + tokens_containing_two_or_more_alphabetic_characters[token_index + 1])

# counter for frequency
dictionary_mapping_bigrams_to_their_frequency_counts = {}

for bigram in bigrams_constructed_from_consecutive_cleaned_words:
    if bigram in dictionary_mapping_bigrams_to_their_frequency_counts:
        dictionary_mapping_bigrams_to_their_frequency_counts[bigram] += 1
    else:
        dictionary_mapping_bigrams_to_their_frequency_counts[bigram] = 1

# print the most frequent bigrams
bigram_frequency_items_sorted_in_descending_order = sorted(
    dictionary_mapping_bigrams_to_their_frequency_counts.items(),
    key=lambda item: item[1],
    reverse=True)

print("These are the top 5 Bigrams:")
for bigram, count in bigram_frequency_items_sorted_in_descending_order[:5]:
    print(f"{bigram} -> {count}")