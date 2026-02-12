sample_text_file_object = open(
    "C:/Users/chael/PyCharmMiscProject/Data 211/Data 221 - Assignment 2/sample-file.txt",
    mode="r"
)
entire_text_file_content_as_string = sample_text_file_object.read()

# splitting token
tokens_split_from_text_file_content = (entire_text_file_content_as_string.split())

# converter
tokens_converted_to_lowercase = []

for token in tokens_split_from_text_file_content:
    lowercase_version_of_token = token.lower()
    tokens_converted_to_lowercase.append(lowercase_version_of_token)

# getting rid of non-alphabetic characters
punctuation_characters_to_remove_from_tokens = (".,!?;:\"'()[]{}<>-/\\")

tokens_with_punctuation_removed_from_beginning_and_end = []

for token in tokens_converted_to_lowercase:
    token_with_punctuation_removed = token.strip(
        punctuation_characters_to_remove_from_tokens
    )

    tokens_with_punctuation_removed_from_beginning_and_end.append(
        token_with_punctuation_removed
    )

#token alphabet
tokens_containing_two_or_more_alphabetic_characters = []

for token in tokens_with_punctuation_removed_from_beginning_and_end:

    alphabetic_character_count_in_token = 0

    for character in token:
        if character.isalpha():
            alphabetic_character_count_in_token += 1

    if alphabetic_character_count_in_token >= 2:
        tokens_containing_two_or_more_alphabetic_characters.append(token)

# counting word frequencies
dictionary_mapping_words_to_their_frequency_counts = {}

for token in tokens_containing_two_or_more_alphabetic_characters:
    if token in dictionary_mapping_words_to_their_frequency_counts:
        dictionary_mapping_words_to_their_frequency_counts[token] += 1
    else:
        dictionary_mapping_words_to_their_frequency_counts[token] = 1


# sorting word frequencies
word_frequency_items_sorted_in_descending_order = sorted(
    dictionary_mapping_words_to_their_frequency_counts.items(),
    key=lambda item: item[1], reverse=True)

# print top 10 most frequent words
for word, count in word_frequency_items_sorted_in_descending_order[:10]:
    print(f"{word} -> {count}")

# close the file
sample_text_file_object.close()