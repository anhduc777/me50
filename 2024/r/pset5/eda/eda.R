# Exploratory Data Analysis - CS50R Problem Set 5
# Visualize and explore a dataset of my choice

library(tidyverse)

# Load built-in mtcars dataset
data("mtcars")

# Create a visualization of mpg vs hp, colored by number of cylinders
p <- ggplot(mtcars, aes(x = hp, y = mpg, color = as.factor(cyl))) +
  geom_point(size = 3) +
  geom_smooth(method = "lm", se = TRUE) +
  labs(
    title = "Car Mileage vs Horsepower",
    subtitle = "by Number of Cylinders",
    x = "Horsepower",
    y = "Miles per Gallon",
    color = "Cylinders"
  ) +
  theme_minimal() +
  theme(
    plot.title = element_text(hjust = 0.5, face = "bold"),
    plot.subtitle = element_text(hjust = 0.5)
  )

# Print the plot
print(p)

# Save the visualization
ggsave("visualization.png", p, width = 10, height = 6)
