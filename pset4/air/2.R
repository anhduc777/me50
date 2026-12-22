# Northwest Air - CS50R Problem Set 4: 2.R
# Sort air tibble by emissions, highest to lowest

library(tidyverse)

load("air.RData")

air <- air %>%
  arrange(desc(emissions))

save(air, file = "2.RData")
