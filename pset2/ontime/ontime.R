# On Time - CS50R Problem Set 2
# Calculate MBTA route reliability

# Read the data files
bus <- read.csv("bus.csv", stringsAsFactors = FALSE)
rail <- read.csv("rail.csv", stringsAsFactors = FALSE)

# Combine both datasets
all_data <- rbind(bus, rail)

# Prompt user for route
route <- readline(prompt = "Enter a route: ")

# Check if route exists
if (route %in% all_data$route) {
  # Filter data for the selected route
  route_data <- all_data[all_data$route == route, ]
  
  # Calculate peak reliability
  peak_data <- route_data[route_data$peak == "PEAK", ]
  if (nrow(peak_data) > 0) {
    peak_reliability <- round(mean(peak_data$numerator / peak_data$denominator) * 100)
    cat(sprintf("On time %.0f%% of the time during peak hours.\n", peak_reliability))
  }
  
  # Calculate off-peak reliability
  offpeak_data <- route_data[route_data$peak == "OFF_PEAK", ]
  if (nrow(offpeak_data) > 0) {
    offpeak_reliability <- round(mean(offpeak_data$numerator / offpeak_data$denominator) * 100)
    cat(sprintf("On time %.0f%% of the time during off-peak hours.\n", offpeak_reliability))
  }
} else {
  cat("This is not a valid route.\n")
}
