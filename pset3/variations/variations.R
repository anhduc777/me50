# Variations - CS50R Problem Set 3

# Function to generate a random character (a-z)
random_character <- function() {
  sample(letters, 1)
}

# Function to print a sequence of 20 random characters
print_sequence <- function() {
  sequence <- character(20)
  for (i in 1:20) {
    sequence[i] <- random_character()
    cat(sequence[i])
    Sys.sleep(0.25)
  }
  cat("\n")
}

# Output 20 sequences
for (i in 1:20) {
  print_sequence()
}
