# Northwest Air - CS50R Problem Set 4: 5.R
# Find the single largest pollutant source for each county

library(tidyverse)

load("air.RData")

air <- air %>%
  group_by(county) %>%
  filter(emissions == max(emissions)) %>%
  ungroup() %>%
  arrange(desc(emissions))

save(air, file = "5.RData")
