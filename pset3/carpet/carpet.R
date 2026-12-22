# PDX Carpet - CS50R Problem Set 3

# Function to calculate average yearly growth rate
calculate_growth_rate <- function(years, visitors) {
  growth_rate <- (visitors[length(visitors)] - visitors[1]) / (years[length(years)] - years[1])
  return(growth_rate)
}

# Function to predict visitors in a given year
predict_visitors <- function(years, visitors, target_year) {
  growth_rate <- calculate_growth_rate(years, visitors)
  latest_year <- max(years)
  latest_visitors <- visitors[years == latest_year]
  predicted <- latest_visitors + growth_rate * (target_year - latest_year)
  return(round(predicted, 2))
}

# Read the data
data <- read.csv("visitors.csv", stringsAsFactors = FALSE)

# Extract years and visitors vectors
years <- data$Year
visitors <- data$Visitors

# Prompt user for target year
target_year <- as.integer(readline(prompt = "Enter a year: "))

# Predict and print
predicted <- predict_visitors(years, visitors, target_year)
cat(sprintf("%s million visitors.\n", predicted))
