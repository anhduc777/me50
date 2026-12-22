# Librarian - CS50R Problem Set 2
# Find books for readers based on their requests

# Read the data files
books <- read.csv("books.csv", stringsAsFactors = FALSE)
authors <- read.csv("authors.csv", stringsAsFactors = FALSE)

# --- The Writer ---
# Find Mia Morgan's sole book
writer_books <- books[books$author == "Mia Morgan", ]
writer_title <- writer_books$title[1]

# --- The Musician ---
# Find a book on music from 1613
musician_books <- books[books$topic == "Music" & books$year == 1613, ]
musician_title <- musician_books$title[1]

# --- The Traveler ---
# Find book by Lysandra Silverleaf or Elena Petrova published in 1775
traveler_authors <- c("Lysandra Silverleaf", "Elena Petrova")
traveler_books <- books[books$author %in% traveler_authors & books$year == 1775, ]
traveler_title <- traveler_books$title[1]

# --- The Painter ---
# Book on art, 200-300 pages, published 1990 or 1992
painter_books <- books[books$topic == "Art" & 
                       books$pages >= 200 & books$pages <= 300 & 
                       (books$year == 1990 | books$year == 1992), ]
painter_title <- painter_books$title[1]

# --- The Scientist ---
# Book with "Quantum Mechanics" in the title
scientist_books <- books[grepl("Quantum Mechanics", books$title), ]
scientist_title <- scientist_books$title[1]

# --- The Teacher ---
# Book on education from 1700s by author from Zenthia
teacher_books <- books[books$topic == "Education" & books$year >= 1700 & books$year <= 1799, ]
# Find author hometown from authors.csv
zenthia_authors <- authors$author[authors$hometown == "Zenthia"]
teacher_books <- teacher_books[teacher_books$author %in% zenthia_authors, ]
teacher_title <- teacher_books$title[1]

# Write answers to answers.txt
answers <- readLines("answers.txt")
answers <- gsub("___________", writer_title, answers)
answers <- gsub("___________", musician_title, answers)
answers <- gsub("___________", traveler_title, answers)
answers <- gsub("___________", painter_title, answers)
answers <- gsub("___________", scientist_title, answers)
answers <- gsub("___________", teacher_title, answers)
writeLines(answers, "answers.txt")

cat("All answers written to answers.txt\n")
