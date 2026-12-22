# PSet 1: Credit - anhduc777
# Validate credit card number using Luhn algorithm

#include <cs50.h>
#include <stdio.h>

int main(void)
{
    long number = get_long("Number: ");
    long temp = number;
    
    int digit_sum = 0;
    int alt_sum = 0;
    bool alternate = false;
    
    while (temp > 0)
    {
        int digit = temp % 10;
        if (alternate)
        {
            digit *= 2;
            if (digit > 9)
                digit = digit / 10 + digit % 10;
            alt_sum += digit;
        }
        else
        {
            digit_sum += digit;
        }
        alternate = !alternate;
        temp /= 10;
    }
    
    int total = digit_sum + alt_sum;
    
    if (total % 10 != 0)
    {
        printf("INVALID\n");
    }
    else
    {
        // Get first 2 digits for card type detection
        long first_two = number;
        while (first_two >= 100)
            first_two /= 10;
        
        // Count digits
        long count_num = number;
        int count = 0;
        while (count_num > 0) { count_num /= 10; count++; }
        
        if (count == 15 && (first_two == 34 || first_two == 37))
            printf("AMEX\n");
        else if (count == 16 && (first_two >= 51 && first_two <= 55))
            printf("MASTERCARD\n");
        else if ((count == 13 || count == 16) && first_two / 10 == 4)
            printf("VISA\n");
        else
            printf("INVALID\n");
    }
}
