# Northwest Air - CS50R Problem Set 4: 3.R
# Filter to a single county

library(tidyverse)

load("air.RData")

# Filter to Multnomah county
air <- air %>%
  filter(county == "Multnomah")

save(air, file = "3.RData")
