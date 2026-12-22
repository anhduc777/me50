# Zeruda no Densetsu - CS50R Problem Set 4: 5.R
# First releases for titles with more than 1 producer

library(tidyverse)

load("zelda.RData")

zelda <- zelda %>%
  filter(str_count(producers, ",") >= 1) %>%
  group_by(title) %>%
  filter(year == min(year)) %>%
  ungroup() %>%
  arrange(year, title, system)

save(zelda, file = "5.RData")
