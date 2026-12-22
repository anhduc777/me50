# PSet 1: Mario (Less Comfortable) - anhduc777
# Print a half-pyramid of given height

#include <stdio.h>

int main(void)
{
    // Get height from user, must be 1-8
    int height;
    do
    {
        printf("Height: ");
        height = get_int();
    }
    while (height < 1 || height > 8);

    // Print half pyramid
    for (int i = 0; i < height; i++)
    {
        // Print spaces
        for (int j = 0; j < height - i - 1; j++)
        {
            printf(" ");
        }
        // Print hashes
        for (int k = 0; k <= i; k++)
        {
            printf("#");
        }
        printf("\n");
    }
}
