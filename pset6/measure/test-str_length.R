# Measure Twice - CS50R Problem Set 6: test-str_length.R
# Test the str_length function from the stringr package

library(stringr)
library(testthat)

# Test 1: Basic string length
test_that("str_length returns correct length for basic strings", {
  expect_equal(str_length("abc"), 3)
  expect_equal(str_length(""), 0)
  expect_equal(str_length("hello world"), 11)
})

# Test 2: Special characters
test_that("str_length handles special characters correctly", {
  expect_equal(str_length(" "), 1)
  expect_equal(str_length("!@#$"), 4)
  expect_equal(str_length("\t\n"), 2)
})

# Test 3: Unicode and emoji
test_that("str_length handles Unicode correctly", {
  expect_equal(str_length("café"), 4)
  expect_equal(str_length("🎉"), 1)
})

# Test 4: NA and special values
test_that("str_length handles NA and special values", {
  expect_equal(str_length(NA), NA_integer_)
  expect_equal(str_length(c("abc", NA, "xyz")), c(3, NA, 3))
})

# Test 5: Vector input
test_that("str_length works with vectors", {
  expect_equal(str_length(c("a", "ab", "abc")), c(1, 2, 3))
  expect_equal(str_length(character(0)), integer(0))
})

# Test 6: Numbers coerced to character
test_that("str_length handles numbers", {
  expect_equal(str_length(123), 3)
  expect_equal(str_length(12.34), 5)
})
