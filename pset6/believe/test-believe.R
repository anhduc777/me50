# Can You Believe in Machines? - CS50R Problem Set 6: test-believe.R
# Test the sort_vector function

library(testthat)
library(write_believe)

test_that("sort_vector sorts a simple numeric vector correctly", {
  expect_equal(sort_vector(c(3, 1, 2)), c(1, 2, 3))
})

test_that("sort_vector handles negative numbers", {
  expect_equal(sort_vector(c(-1, -3, -2)), c(-3, -2, -1))
})

test_that("sort_vector handles decimal numbers", {
  expect_equal(sort_vector(c(1.5, 0.5, 2.5)), c(0.5, 1.5, 2.5))
})

test_that("sort_vector handles empty vector", {
  expect_equal(sort_vector(c()), numeric(0))
})
