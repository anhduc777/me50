# Northwest Air - CS50R Problem Set 4: 1.R
# Read air.csv into a tibble called 'air' with proper column names

library(tidyverse)

# Read CSV with renamed columns
air <- read_csv("air.csv", col_names = c(
  "state", "county", "pollutant", "emissions",
  "level_1", "level_2", "level_3", "level_4"
))

# Save as RData
save(air, file = "air.RData")
