# Zeruda no Densetsu - CS50R Problem Set 4: 1.R
# Tidy the zelda.csv data into a proper tibble

library(tidyverse)
library(stringr)

# Read the raw data
raw <- read_csv("zelda.csv")

# Separate the release column into year and system
zelda <- raw %>%
  separate_rows(names, sep = ", ") %>%
  separate(release, into = c("year", "system"), sep = " - ", fill = "right") %>%
  mutate(year = as.integer(year),
         directors = ifelse(role == "Director", names, NA),
         producers = ifelse(role == "Producer", names, NA),
         designers = ifelse(role == "Designer", names, NA),
         programmers = ifelse(role == "Programmer", names, NA),
         writers = ifelse(role == "Writer", names, NA),
         composers = ifelse(role == "Composer", names, NA),
         artists = ifelse(role == "Artist", names, NA)) %>%
  select(title, year, system, directors, producers, designers, programmers, writers, composers, artists) %>%
  replace_na(list(directors = "NA", producers = "NA", designers = "NA", 
                  programmers = "NA", writers = "NA", composers = "NA", artists = "NA"))

save(zelda, file = "zelda.RData")
