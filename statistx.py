def total_books(books):
    return len(books)


def available_books(books):

    count = 0
    for book in books:
        if book["available"]:
            count += 1

    return count


def borrowed_books(books):

    count_2 = 0
    for book in books:
        if not book["available"]:
            count_2 += 1

    return count_2


def author_with_most_book(books):

    author_count = {}

    for book in books:
        author = book["author"]

        if author in author_count:
            author_count[author] += 1

        else:
            author_count[author] = 1

    largest_author = ""
    largest_count = 0

    for author in author_count:
        if author_count[author] > largest_count:
            largest_count = author_count[author]
            largest_author = author

    return largest_author, largest_count


def longest_book_title(books):

    longest_title_len = 0
    longest_title_str = ""

    for book in books:
        current_title = str(book["title"])

        if len(current_title) > longest_title_len:
            longest_title_len = len(current_title)
            longest_title_str = book["title"]

        return longest_title_str


def library_statistics(books):

    print("\nTotal books:", total_books(books))
    print("\nAvailable books:", available_books(books))
    print("\nBorrowed books:", borrowed_books(books))
    print("\nLongest book:", longest_book_title(books))
    author, count = author_with_most_book(books)
    print("\nTop author:", author)
