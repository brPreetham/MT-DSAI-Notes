from collections import defaultdict

#### Raw record ####
raw_book_log = """Artificial Intelligence: A Modern Approach, Stuart Russell, 2021
Python and eep Learning, Aaron Courville, 2016
Python for Data Analysis, Wes McKinney, 2022
Hands-On Machine Learning, Aurélien Géron, 2022
Human Compatible: Artificial Intelligence and the Problem of Control, Stuart Russell, 2019
Logic-Based Artificial Intelligence, Stuart Russell, 2000
Do the Right Thing: Studies in Limited Rationality, Stuart Russell, 1997
Computational Intelligence: A Logical Approach, Stuart Russell, 1998
Pattern Recognition and Machine Learning, Christopher M. Bishop, 2006
Introduction to Algorithms, Clifford Stein, 2022
Database System Concepts, Henry F. Korth, 2019
Clean Code, Robert C. Martin, 2008
Design Patterns, Ralph Johnson, 1994
Computer Networking: A Top-Down Approach, James F. Kurose, 2021
Clean Code, Robert C. Martin, 2008
"""

## Backend ##
catalog = []


def buildCatalogCard(bookEntry):
    book = bookEntry.split(",")
    return {
        "Title": book[0].strip(),
        "Author": book[1].strip(),
        "Year": book[2].strip(),
    }


def buildCatalog(raw_log):
    return [buildCatalogCard(bookEntry) for bookEntry in raw_log.splitlines()]


# 1. Given the title of a book, display corresponding author and publishing year. Display appropriate message if the author is not available.
def listAuthorYear(title):
    return {
        (book["Author"], book["Year"])
        for book in catalog
        if title.lower() == book["Title"].lower()
    }


# 2.List all the books published in a given year (2021 )
def listTitlesOfYear(year):
    return {(book["Title"], book["Author"]) for book in catalog if year == book["Year"]}


# 3. List all the books by a specific author entered by the User
def listTitlesByAuthor(author):
    return {
        (book["Title"], book["Year"])
        for book in catalog
        if author.lower() == book["Author"].lower()
    }


# 4. Display all Author names in CAPITAL case along with the year in which the books are published
def listCatalogByAuthor():
    catalogByAuthors = defaultdict(set)
    for book in catalog:
        catalogByAuthors[book["Author"]].add(book["Year"])
    return catalogByAuthors


# 5. Extract only unique years in which the books are published
def listPublishingYears():
    return {book["Year"] for book in catalog}


# 6. For each author, share the count of books in each year along with the names of books
def listAuthorsCountPerYearAndTitles():
    ## Return type - [{Author : {year:[title]}}]
    authorsYearsTitles = defaultdict(lambda: defaultdict(list))
    for book in catalog:
        authorsYearsTitles[book["Author"]][book["Year"]].append(book["Title"])
    return authorsYearsTitles


## Frontend ##
#### Menu and related functions ####
menu = [
    "==== Menu ====",
    "1. List author and year of publishing of any Book",
    "2. List the books published in any year",
    "3. List all books published by any Author",
    "4. List AUTHORS and years in which their books are published",
    "5. List all years in which books were published",
    "6. List all Authors, their Book count per year, Title",
    "7. Exit Menu",
]


def getMenuLength():
    return len(menu) - 1


def displayMenu():
    for item in menu:
        print(item)


def readMenuChoice():
    menuChoice = input("Enter your choice : ")
    while True:
        if not menuChoice.isdigit():
            menuChoice = input("Enter Numerals only, Enter your choice : ")
        elif not 1 <= int(menuChoice) <= getMenuLength():
            menuChoice = input("Enter Numerals from Choice, Enter your choice : ")
        else:
            break
    return int(menuChoice)


def wrapMenu1():
    title = input("Enter Title of book : ").strip()
    listAuthYear = listAuthorYear(title)
    print()
    if listAuthYear:
        print(f"{title} :")
        for author, year in listAuthYear:
            print(f"  {author}, {year}")
    else:
        print(f"{title} - Book Not found in the Catalog!!!")


def wrapMenu2():
    year = input("Enter Year of publication : ").strip()
    titlesAndAuthors = listTitlesOfYear(year)
    print()
    if titlesAndAuthors:
        print(f"Publishing year {year}:")
        for title, author in titlesAndAuthors:
            print(f"  {title}, {author}")
    else:
        print(f"{year} - Book published in the year Not found in the catalog")


def wrapMenu3():
    author = input("Enter Name of the Author : ").strip()
    titlesAndYears = listTitlesByAuthor(author)
    print()
    if titlesAndYears:
        print(f"{author}:")
        for title, year in titlesAndYears:
            print(f"  {title}, {year}")
    else:
        print(f"{author} - Book by this author Not found in the catalog")


def wrapMenu4():
    catalogByAuthors = listCatalogByAuthor()
    print()
    if catalogByAuthors:
        print("List of authors and years of their publication\n")
        for author, yearlist in catalogByAuthors.items():
            print(f"\n{author.upper()}")
            for year in yearlist:
                print(f"  {year}")
    else:
        print("Error - Catalog is empty!!!")


def wrapMenu5():
    yearsPublished = list(listPublishingYears())
    yearsPublished.sort()
    print()
    if yearsPublished:
        print("Years in which books were published\n")
        for year in yearsPublished:
            print(f"  {year}")
    else:
        print("Error -Catalog is empty!!!")


def wrapMenu6():
    authorsYearsTitles = listAuthorsCountPerYearAndTitles()
    print()
    if authorsYearsTitles:
        print("Authors, Count of Books in each year, Names of Books\n")
        for author, publications in authorsYearsTitles.items():
            print(f"Author: {author}")
            for year, titles in publications.items():
                print(f"  {year}, {len(titles)} Title")
                for title in titles:
                    print(f"    {title}")
            print()
    else:
        print("Error -Catalog is empty!!!")


### List of menu handling function 1 for each menu item as defined above
menuHandler = [wrapMenu1, wrapMenu2, wrapMenu3, wrapMenu4, wrapMenu5, wrapMenu6]


def executeChoice(choice):
    if 1 <= choice <= 6:
        menuHandler[choice - 1]()
    else:
        pass
    print()
    input("Press Enter to continue..")
    print("\033[H\033[J", end="")


###### Main loop ######
catalog = buildCatalog(raw_book_log)
userChoice = 1
while 1 <= userChoice < getMenuLength():
    print()
    displayMenu()
    print()
    userChoice = readMenuChoice()
    executeChoice(userChoice)
