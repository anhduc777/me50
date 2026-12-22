# Pit Stop - CS50R Problem Set 1
# Analyze pit stop times at Formula One races

# Prompt user for CSV file name
filename <- readline(prompt = "Enter CSV file: ")

# Read the CSV file
data <- read.csv(filename, stringsAsFactors = FALSE)

# Calculate statistics
total_pit_stops <- nrow(data)
shortest <- min(data$time)
longest <- max(data$time)
total_time <- sum(data$time)

# Output results
cat(total_pit_stops, "pit stops\n")
cat(sprintf("Shortest: %.2f seconds\n", shortest))
cat(sprintf("Longest: %.2f seconds\n", longest))
cat(sprintf("Total time: %.2f seconds\n", total_time))
