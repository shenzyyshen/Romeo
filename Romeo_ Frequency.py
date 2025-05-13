from romeo_and_juliet import PLAY


def get_words(text):
    return text.split()


def new_words(words_list):
    new_list = []
    pun = [".", ",", "?", "!"]

    for word in words_list:
        if word[-1] in pun:
            word = word[:-1]
            new_list.append(word)
    return new_list


def words_frequency(words):
    freq = {}
    for word in words:
        word = word.lower()
        freq[word] = freq.get(word, 0) + 1
    return freq


def top_n_words(freq, n):
    for _ in range(n):
        most_common_word = None
        highest_count = -1

        for word, count in freq.items():
            if count > highest_count:
                most_common_word = word
                highest_count = count

        print(f"{most_common_word}: {highest_count}")
        freq.pop(most_common_word)


def main():
    words = new_words(get_words(PLAY))

    freq_dict = words_frequency(words)

    top_n_words(freq_dict, 50)


if __name__ == "__main__":
    main()
