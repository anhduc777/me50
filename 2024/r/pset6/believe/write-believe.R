# Can You Believe in Machines? - CS50R Problem Set 6
# write-believe.R: Test function that sorts a vector in ascending order

# Function to sort a numeric vector in ascending order
sort_vector <- function(vec) {
  return(sort(vec))
}

# Test cases using testthat
library(testthat)

test_that("sort_vector sorts a simple numeric vector correctly", {
  expect_equal(sort_vector(c(3, 1, 2)), c(1, 2, 3))
  expect_equal(sort_vector(c(5)), c(5))
  expect_equal(sort_vector(c(1, 2, 3, 4, 5)), c(1, 2, 3, 4, 5))
})

test_that("sort_vector handles negative numbers", {
  expect_equal(sort_vector(c(-1, -3, -2)), c(-3, -2, -1))
  expect_equal(sort_vector(c(1, -1, 0)), c(-1, 0, 1))
})

test_that("sort_vector handles decimal numbers", {
  expect_equal(sort_vector(c(1.5, 0.5, 2.5)), c(0.5, 1.5, 2.5))
})

test_that("sort_vector handles empty vector", {
  expect_equal(sort_vector(c()), numeric(0))
})
