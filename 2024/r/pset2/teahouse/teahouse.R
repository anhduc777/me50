# Tea House - CS50R Problem Set 2

# Part 1: Tea recommendation system
flavor <- readline(prompt = "Do you prefer Light or Bold flavor? ")
caffeine <- readline(prompt = "Do you prefer caffeine (Yes/No)? ")

# Validate inputs
if (flavor %in% c("Light", "Bold") && caffeine %in% c("Yes", "No")) {
  if (flavor == "Light" && caffeine == "Yes") {
    cat("Recommendation: green tea\n")
  } else if (flavor == "Bold" && caffeine == "Yes") {
    cat("Recommendation: black tea\n")
  } else if (flavor == "Light" && caffeine == "No") {
    cat("Recommendation: chamomile tea\n")
  } else if (flavor == "Bold" && caffeine == "No") {
    cat("Recommendation: rooibos tea\n")
  }
} else {
  if (!(flavor %in% c("Light", "Bold"))) {
    cat("Please enter either 'Light' or 'Bold' for flavor.\n")
  }
  if (!(caffeine %in% c("Yes", "No"))) {
    cat("Please enter either 'Yes' or 'No' for caffeine.\n")
  }
}

# Part 2: Coffee recommendation system
coffee_type <- readline(prompt = "Do you prefer hot or iced coffee? ")
strength <- readline(prompt = "Do you prefer strong or mild coffee? ")

if (coffee_type %in% c("hot", "iced") && strength %in% c("strong", "mild")) {
  if (coffee_type == "hot" && strength == "strong") {
    cat("Recommendation: Ethiopian Yirgacheffe espresso\n")
  } else if (coffee_type == "hot" && strength == "mild") {
    cat("Recommendation: Colombian Supremo latte\n")
  } else if (coffee_type == "iced" && strength == "strong") {
    cat("Recommendation: Cold brew double shot\n")
  } else if (coffee_type == "iced" && strength == "mild") {
    cat("Recommendation: Iced mocha\n")
  }
} else {
  if (!(coffee_type %in% c("hot", "iced"))) {
    cat("Please enter either 'hot' or 'iced' for coffee type.\n")
  }
  if (!(strength %in% c("strong", "mild"))) {
    cat("Please enter either 'strong' or 'mild' for strength.\n")
  }
}
