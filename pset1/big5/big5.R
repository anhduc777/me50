# Big 5 Personality Test Analysis - CS50R Problem Set 1
# Analyze personality tests in tests.tsv

# Read the TSV file
tests <- read.table("tests.tsv", header = TRUE, sep = "\t", stringsAsFactors = FALSE)

# Load codebook for gender mapping
codebook <- readLines("codebook.txt")

# Convert gender column from numeric to text
# Based on codebook: 1=Male, 2=Female, 3=Non-binary/other
tests$gender <- ifelse(tests$gender == 1, "Male",
                ifelse(tests$gender == 2, "Female", "Non-binary"))

# Compute Big 5 trait scores using rowSums
# Each trait uses 3 questions, max score = 15
tests$extroversion <- round(rowSums(tests[, c("E1", "E2", "E3")]) / 15, 2)
tests$neuroticism <- round(rowSums(tests[, c("N1", "N2", "N3")]) / 15, 2)
tests$agreeableness <- round(rowSums(tests[, c("A1", "A2", "A3")]) / 15, 2)
tests$conscientiousness <- round(rowSums(tests[, c("C1", "C2", "C3")]) / 15, 2)
tests$openness <- round(rowSums(tests[, c("O1", "O2", "O3")]) / 15, 2)

# Write to CSV
write.csv(tests, "analysis.csv", row.names = FALSE)
