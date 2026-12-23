# Northwest Air - CS50R Problem Set 4: 4.R
# Filter to a single county AND sort by emissions highest to lowest

library(tidyverse)

load("air.RData")

air <- air %>%
  filter(county == "Multnomah") %>%
  arrange(desc(emissions))

save(air, file = "4.RData")
