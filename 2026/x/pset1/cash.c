# PSet 1: Cash - anhduc777
# Calculate minimum coins to make change

#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // Get positive amount from user
    float cents;
    do
    {
        printf("Change owed: ");
        cents = get_float();
    }
    while (cents < 0);

    // Convert to cents
    int cents_int = round(cents * 100);

    // Count coins
    int coins = 0;
    coins += cents_int / 25;
    cents_int %= 25;
    coins += cents_int / 10;
    cents_int %= 10;
    coins += cents_int / 5;
    cents_int %= 5;
    coins += cents_int / 1;

    printf("%i\n", coins);
}
