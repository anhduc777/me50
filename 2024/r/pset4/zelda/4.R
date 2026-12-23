# Zeruda no Densetsu - CS50R Problem Set 4: 4.R
# Original releases for all titles on which Shigeru Miyamoto was a producer

library(tidyverse)

load("zelda.RData")

zelda <- zelda %>%
  filter(str_detect(producers, "Shigeru Miyamoto")) %>%
  group_by(title) %>%
  filter(year == min(year)) %>%
  ungroup() %>%
  arrange(year, title, system)

save(zelda, file = "4.RData")
