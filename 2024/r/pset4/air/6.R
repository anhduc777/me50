# Northwest Air - CS50R Problem Set 4: 6.R
# Total emissions for each pollutant across Oregon, sorted highest to lowest

library(tidyverse)

load("air.RData")

air <- air %>%
  group_by(pollutant) %>%
  summarize(emissions = sum(emissions, na.rm = TRUE)) %>%
  arrange(desc(emissions))

save(air, file = "6.RData")
