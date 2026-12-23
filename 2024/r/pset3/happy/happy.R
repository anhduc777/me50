# Happy - CS50R Problem Set 3

# Get the country name from user
country <- readline(prompt = "Enter a country: ")

# List of year files
years <- 2020:2024
for (year in years) {
  filename <- sprintf("%d.csv", year)
  if (file.exists(filename)) {
    data <- read.csv(filename, stringsAsFactors = FALSE)
    row_idx <- which(data$country == country)
    if (length(row_idx) > 0) {
      # Sum all columns except country and Year
      score_cols <- setdiff(names(data), c("country", "Year"))
      score <- round(sum(data[row_idx, score_cols]), 2)
      cat(sprintf("%s: %s for %d\n", country, score, year))
    } else {
      cat(sprintf("%s: data is unavailable for %d\n", country, year))
    }
  }
}
