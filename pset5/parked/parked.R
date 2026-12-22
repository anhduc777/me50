# Parked Out By The Lake - CS50R Problem Set 5
# Visualize word frequency in song lyrics

library(tidyverse)
library(stringr)

# Read the lyrics file
lyrics <- read_file("lyrics/lyrics.txt")

# Clean the text: convert to lowercase, remove punctuation
lyrics <- str_to_lower(lyrics)
lyrics <- str_replace_all(lyrics, "[^a-z\\s]", " ")

# Split into individual words
words <- str_split(lyrics, "\\s+")[[1]]

# Remove empty words
words <- words[nchar(words) > 0]

# Convert to data frame and count frequencies
word_count <- data.frame(
  word = words,
  count = 1
) %>%
  group_by(word) %>%
  summarize(count = sum(count), .groups = "drop") %>%
  filter(count > 1) %>%
  arrange(desc(count))

# Visualize the top 20 words
ggplot(word_count %>% head(20), aes(x = reorder(word, count), y = count)) +
  geom_bar(stat = "identity", fill = "steelblue") +
  labs(
    title = "Word Frequency in Lyrics",
    x = "Word",
    y = "Count"
  ) +
  theme_minimal() +
  theme(
    axis.text.x = element_text(angle = 45, hjust = 1),
    plot.title = element_text(hjust = 0.5)
  )

# Save the visualization
ggsave("lyrics.png", width = 10, height = 6)
