# Zeruda no Densetsu - CS50R Problem Set 4: 2.R
# Summarize number of Zelda releases per year

library(tidyverse)

load("zelda.RData")

zelda <- zelda %>%
  group_by(year) %>%
  summarize(releases = n(), .groups = "drop") %>%
  arrange(desc(releases))

save(zelda, file = "2.RData")
